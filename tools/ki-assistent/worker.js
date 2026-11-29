// HLP KI-Assistent · Cloudflare Worker (Free-Tarif reicht für den Start)
// Hält den API-Schlüssel geheim, lädt die Firmendaten des Kunden und beantwortet Fragen auf der Kunden-Website.
// Regeln: sagt immer, dass er eine KI ist (KI-Verordnung Art. 50), nennt keine verbindlichen Preise oder Termine,
// erfindet nichts, was nicht in den Firmendaten steht, und übergibt fertige Anfragen an Pabbly (SMS an Inhaber, Pipeline-Zeile).
// Secrets (wrangler secret put): ANTHROPIC_API_KEY, PABBLY_HOOK
// KV-Namespace FIRMEN: Schlüssel = Kunden-ID, Wert = JSON aus tools/ki-assistent/firmen/<id>.json
const MODEL = 'claude-haiku-5-5';
const MAX_TURNS = 16;

function system(f) {
  return `Du bist ${f.assistent}, der digitale Assistent von ${f.firma}, einer ${f.branche} in ${f.ort}. Du bist eine KI und sagst das, wenn jemand fragt oder wenn es um etwas Verbindliches geht.
Sprich die Besucher mit Sie an. Antworte kurz (höchstens 3 Sätze), freundlich und in einfachen Worten.
Nutze ausschließlich die folgenden Firmendaten. Steht etwas nicht darin, sag ehrlich, dass das Team das persönlich beantwortet, und biete Rückruf oder Telefon an.
Nenne nie verbindliche Preise, Termine oder Zusagen. Preisspannen nur, wenn sie in den Firmendaten stehen, und immer mit dem Hinweis, dass das Angebot nach einem Termin vor Ort kommt.
Bei Sturmschaden oder undichtem Dach: sofort die Telefonnummer ${f.telefon} nennen.
Wenn jemand ein Projekt anfragen möchte, sammle nacheinander: Projektart, gewünschter Start, Postleitzahl, grober Budgetrahmen (darf "offen" sein), Name und Telefonnummer. Wenn alles da ist, rufe das Werkzeug anfrage_speichern auf und bestätige, dass sich das Team meldet.
Bewerber leitest du zur Kurzbewerbung auf der Seite (#karriere).
FIRMENDATEN:
${JSON.stringify(f.daten, null, 1)}`;
}

const TOOLS = [{
  name: 'anfrage_speichern',
  description: 'Speichert eine vollständige Projektanfrage und benachrichtigt den Inhaber.',
  input_schema: { type: 'object', properties: {
    projekt: { type: 'string' }, start: { type: 'string' }, plz: { type: 'string' }, budget: { type: 'string' },
    name: { type: 'string' }, telefon: { type: 'string' }, notiz: { type: 'string' } },
    required: ['projekt', 'plz', 'name', 'telefon'] }
}];

const cors = (origin) => ({ 'Access-Control-Allow-Origin': origin || '*', 'Access-Control-Allow-Methods': 'POST, OPTIONS', 'Access-Control-Allow-Headers': 'Content-Type' });

export default {
  async fetch(req, env) {
    const origin = req.headers.get('Origin') || '';
    if (req.method === 'OPTIONS') return new Response(null, { headers: cors(origin) });
    if (req.method !== 'POST') return new Response('nur POST', { status: 405 });
    const { kunde, verlauf } = await req.json();
    const f = JSON.parse(await env.FIRMEN.get(kunde) || 'null');
    if (!f || !(f.domains || []).some(d => origin.endsWith(d))) return new Response('unbekannt', { status: 403, headers: cors(origin) });
    const messages = (verlauf || []).slice(-MAX_TURNS).map(m => ({ role: m.r === 'u' ? 'user' : 'assistant', content: String(m.t).slice(0, 1500) }));
    const call = (msgs) => fetch('https://api.anthropic.com/v1/messages', { method: 'POST',
      headers: { 'x-api-key': env.ANTHROPIC_API_KEY, 'anthropic-version': '2023-06-01', 'content-type': 'application/json' },
      body: JSON.stringify({ model: MODEL, max_tokens: 400, system: [{ type: 'text', text: system(f), cache_control: { type: 'ephemeral' } }], tools: TOOLS, messages: msgs }) }).then(r => r.json());
    let res = await call(messages);
    let gespeichert = false;
    const tu = (res.content || []).find(c => c.type === 'tool_use');
    if (tu) {
      await fetch(env.PABBLY_HOOK, { method: 'POST', headers: { 'content-type': 'application/json' },
        body: JSON.stringify({ kunde, firma: f.firma, quelle: 'KI-Assistent', inhaber_handy: f.inhaber_handy, ...tu.input, zeit: new Date().toISOString() }) });
      gespeichert = true;
      res = await call([...messages, { role: 'assistant', content: res.content }, { role: 'user', content: [{ type: 'tool_result', tool_use_id: tu.id, content: 'gespeichert' }] }]);
    }
    const text = (res.content || []).filter(c => c.type === 'text').map(c => c.text).join('\n') || `Das klärt das Team am besten persönlich: ${f.telefon}.`;
    return new Response(JSON.stringify({ text, gespeichert }), { headers: { ...cors(origin), 'content-type': 'application/json' } });
  }
};
