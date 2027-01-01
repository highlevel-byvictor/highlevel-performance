/* High Level Performance – Google Ads Conversion-Tracking
   Lädt Google Ads NUR mit Marketing-Einwilligung (Schlüssel hlp_consent_v1, wie Cookie-Banner).
   IDs nach dem Anlegen des Google-Ads-Kontos eintragen. Leer = es wird nichts geladen. */
(function(){
  var CFG = {
    ADS_ID: 'AW-18508933767',            // z. B. 'AW-123456789'
    CONV: {
      lead: 'p3DtCMK2spodEIfV3_lE',            // Label "Potenzialanalyse angefragt"  (Formular Business-Seite)
      entwurf: 'p3DtCMK2spodEIfV3_lE',         // Label "Website-Entwurf angefordert" (Fragebogen /website-business/)
      anruf: ''            // Label "Klick auf Telefonnummer"
    },
    WEBHOOK: 'https://connect.pabbly.com/webhook-listener/webhook/IjU3NjAwNTZmMDYzZTA0MzE1MjY4NTUzNyI_3D_pc/IjU3NjcwNTY4MDYzZjA0MzY1MjY4NTUzMjUxMzEi_pc', // Pabbly "HLP Business – Google Leads"
    WEBHOOK_WEBSITE: 'https://connect.pabbly.com/webhook-listener/webhook/IjU3NjAwNTZmMDYzZTA0MzE1MjY4NTUzNyI_3D_pc/IjU3NjcwNTZiMDYzNDA0MzM1MjZmNTUzMjUxMzAi_pc' // Pabbly "HLP Website – Landingpage Leads (Entwurf 24 h)"
  };
  var K = 'hlp_consent_v1', loaded = false;

  function getConsent(){ try{ return JSON.parse(localStorage.getItem(K) || 'null'); }catch(e){ return null; } }
  function setConsent(v){ try{ localStorage.setItem(K, JSON.stringify(v)); }catch(e){} }

  function gt(){ window.dataLayer = window.dataLayer || []; if(!window.gtag){ window.gtag = function(){ dataLayer.push(arguments); }; } return window.gtag; }

  /* Microsoft Clarity (Projekt "High Level Performance") nur mit Statistik-Einwilligung */
  var CLARITY_ID = 'zxsz9p6pnp';
  function clarity(c){
    if(!c || !c.stat || !CLARITY_ID || window.clarity || document.querySelector('script[src*="clarity.ms/tag"]')) return;
    (function(c,l,a,r,i,t,y){c[a]=c[a]||function(){(c[a].q=c[a].q||[]).push(arguments)};t=l.createElement(r);t.async=1;t.src='https://www.clarity.ms/tag/'+i;y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y);})(window,document,'clarity','script',CLARITY_ID);
    window.clarity('consent');
  }

  function load(c){
    clarity(c);
    if(c && c.mkt && !CFG.ADS_ID) meta(c);
    if(!c || !c.mkt || !CFG.ADS_ID || loaded) return;
    loaded = true;
    var g = gt();
    g('consent', 'default', { ad_storage:'denied', ad_user_data:'denied', ad_personalization:'denied', analytics_storage:'denied' });
    g('consent', 'update', { ad_storage:'granted', ad_user_data:'granted', ad_personalization:'granted', analytics_storage: c.stat ? 'granted' : 'denied' });
    if(!document.querySelector('script[src*="googletagmanager.com/gtag/js"]')){
      var s = document.createElement('script'); s.async = true;
      s.src = 'https://www.googletagmanager.com/gtag/js?id=' + CFG.ADS_ID;
      document.head.appendChild(s);
      g('js', new Date());
    }
    g('config', CFG.ADS_ID);
    meta(c);
  }

  /* Meta-Pixel nur auf Seiten, die window.HLP_META setzen (z. B. /website-business/), und nur mit Marketing-Einwilligung */
  var metaOn = false;
  function meta(c){
    var id = window.HLP_META; if(!id || !c || !c.mkt || metaOn) return; metaOn = true;
    if(!window.fbq){
      !function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');
    }
    window.fbq('init', id); window.fbq('track', 'PageView');
  }

  function conv(name){
    if(metaOn && window.fbq && name === 'entwurf') window.fbq('track', 'Lead', { content_name: 'Website-Entwurf' });
    var label = CFG.CONV[name];
    if(!loaded || !label || !window.gtag) return;
    window.gtag('event', 'conversion', { send_to: CFG.ADS_ID + '/' + label });
  }

  /* Herkunft der Anfrage (Google-Klick-ID, Kampagne, Keyword) – nur aus der aktuellen URL, ohne Speicherung */
  function quelle(){
    var h = location.hash.indexOf('?') > -1 ? location.hash.slice(location.hash.indexOf('?') + 1) : '';
    var p = new URLSearchParams(location.search.slice(1) + (h ? '&' + h : '')), out = [];
    ['utm_source','utm_campaign','utm_term','gclid','gbraid','wbraid'].forEach(function(k){ var v = p.get(k); if(v) out.push(k + '=' + v.slice(0,120)); });
    return out.join(' | ');
  }

  /* Klick auf Telefonnummer zählen */
  document.addEventListener('click', function(e){
    var a = e.target.closest && e.target.closest('a[href^="tel:"]');
    if(a) conv('anruf');
  }, true);

  /* Kleiner Cookie-Hinweis für Unterseiten ohne eigenes Banner */
  function banner(){
    if(getConsent()) return;
    var d = document.createElement('div');
    d.setAttribute('role','dialog'); d.setAttribute('aria-label','Cookie-Einstellungen');
    d.style.cssText = 'position:fixed;left:16px;right:16px;bottom:16px;z-index:9999;display:flex;justify-content:center;font:400 14px/1.5 Manrope,Arial,sans-serif';
    d.innerHTML = '<div style="max-width:720px;background:#fff;color:#0B1630;border:1px solid #DCE5F3;border-radius:16px;padding:18px 20px;box-shadow:0 24px 60px -20px rgba(10,42,102,.45)">'
      + '<b style="font:700 16px Poppins,Arial,sans-serif">Cookies &amp; Datenschutz</b>'
      + '<p style="margin:6px 0 12px;color:#4A5874">Wir nutzen technisch notwendige Speicherung. Mit Ihrer Zustimmung setzen wir zusätzlich Statistik (Google Analytics, Microsoft Clarity) und Marketing (Meta-Pixel, Google Ads) ein, um unsere Seite und Werbung zu verbessern. Mehr in der <a href="/datenschutz/" style="color:#1877F2">Datenschutzerklärung</a>.</p>'
      + '<div style="display:flex;gap:10px;flex-wrap:wrap;justify-content:flex-end">'
      + '<button type="button" data-c="no" style="font:600 14px Poppins,Arial;padding:10px 16px;border-radius:10px;border:1px solid #DCE5F3;background:#fff;color:#0B1630;cursor:pointer">Nur notwendige</button>'
      + '<button type="button" data-c="all" style="font:600 14px Poppins,Arial;padding:10px 16px;border-radius:10px;border:0;background:#1877F2;color:#fff;cursor:pointer">Alle akzeptieren</button>'
      + '</div></div>';
    d.addEventListener('click', function(e){
      var b = e.target.closest('button[data-c]'); if(!b) return;
      var all = b.getAttribute('data-c') === 'all';
      var c = { stat: all, mkt: all, t: Date.now() };
      setConsent(c); d.remove(); load(c);
    });
    document.body.appendChild(d);
  }

  /* Newsletter nur per Double-Opt-in: Bestätigungsmail, Eintrag in Brevo erst nach Klick */
  /* Brevo-Listen: business = 13 (Sichtbarkeit), website = Website-Leads von /website-business/ */
  var DOI_LISTS = { business: { l: 'business', id: '13' }, website: { l: 'website', id: '23' }, zimmerei: { l: 'zimmerei', id: '24' } };
  var DOI_HOOK = 'https://connect.pabbly.com/webhook-listener/webhook/IjU3NjAwNTZmMDYzZTA0MzE1MjY4NTUzNyI_3D_pc/IjU3NjcwNTY4MDYzZjA0MzI1MjY0NTUzMTUxM2Ii_pc';
  function doi(email, name, liste){
    var L = DOI_LISTS[liste] || DOI_LISTS.business;
    try{
      email = String(email || '').trim(); if(!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)) return;
      var vn = String(name || '').trim().split(' ')[0], iso = new Date().toLocaleDateString('sv-SE', { timeZone: 'Europe/Berlin' });
      var tk = btoa(unescape(encodeURIComponent(JSON.stringify({ e: email, n: vn, l: L.l, d: iso })))).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
      var o = new URLSearchParams();
      o.append('email', email); o.append('vorname', vn); o.append('liste', L.l); o.append('list_id', L.id); o.append('datum', iso); o.append('token', tk);
      o.append('betreff', 'Bitte bestätigen Sie Ihre Anmeldung'); o.append('headline', 'Fast geschafft' + (vn ? ', ' + vn : '') + '!');
      o.append('text', 'Bitte bestätigen Sie mit einem Klick, dass Sie den Newsletter von High Level Performance erhalten möchten. Danach bekommen Sie alle paar Tage eine kurze E-Mail ' + ((L.l === 'website' || L.l === 'zimmerei') ? 'mit Tipps, wie Ihre Website Anfragen bringt statt nur gut auszusehen.' : 'mit Strategien, die Ihrem Betrieb neue Kunden bringen.'));
      o.append('button', 'Anmeldung bestätigen'); o.append('hinweis', 'Sie haben sich nicht angemeldet? Dann ignorieren Sie diese E-Mail einfach. Ohne Bestätigung tragen wir Sie nicht ein.');
      o.append('bild', 'https://www.highlevel-performance.de/assets/mail/img/doi2.jpg');
      fetch(DOI_HOOK, { method: 'POST', mode: 'no-cors', body: o, keepalive: true });
    }catch(e){}
  }

  /* Anfrage zusätzlich an den Pabbly-Workflow schicken (Brevo, ClickSend, Benachrichtigung) */
  function hook(fd, formular){
    if(!CFG.WEBHOOK) return;
    try{
      var o = new URLSearchParams(), zim = /^\/(zimmerei|handwerk)(\/|$)/.test(location.pathname);
      fd.forEach(function(v, k){ if(typeof v === 'string' && k !== 'website' && k !== 'ok') o.append(k, v); });
      o.set('kampagne', zim ? 'zimmerei' : (formular === 'website-entwurf' ? 'mittelstand' : 'business'));
      if(!o.get('newsletter')) o.set('newsletter', 'nein');
      if(o.get('newsletter') === 'ja'){ doi(o.get('email'), o.get('vorname') || o.get('name'), formular === 'website-entwurf' ? (zim ? 'zimmerei' : 'website') : 'business'); o.set('newsletter', 'doi'); }
      if(!o.get('quelle')) o.set('quelle', quelle() || 'direkt');
      /* Einzelfelder für Google-Tabelle und Lead-SMS: Kampagne, Suchbegriff, Ziel, Betriebsgröße */
      quelle().split(' | ').forEach(function(t){ var i = t.indexOf('='), k = t.slice(0, i); if((k === 'utm_campaign' || k === 'utm_term') && !o.get(k)) o.set(k, t.slice(i + 1)); });
      if(!o.get('ziel')) o.set('ziel', [o.get('q_ziel'), o.get('q_projekt'), o.get('q_start') && 'Start: ' + o.get('q_start'), o.get('q_budget') && 'Budget: ' + o.get('q_budget')].filter(Boolean).join(', '));
      if(!o.get('team') && o.get('q_groesse')) o.set('team', o.get('q_groesse'));
      o.set('formular', formular); o.set('seite', location.href.split('#')[0]); o.set('zeit', new Date().toLocaleString('de-DE', { timeZone: 'Europe/Berlin' })); o.set('datum', new Date().toLocaleDateString('sv-SE', { timeZone: 'Europe/Berlin' }));
      var hook = formular === 'website-entwurf' ? CFG.WEBHOOK_WEBSITE : CFG.WEBHOOK; // Website-Leads eigener Workflow
      fetch(hook, { method: 'POST', mode: 'no-cors', body: o, keepalive: true });
    }catch(e){}
  }

  /* Clarity auf allen Seiten mit diesem Skript starten, wenn die Statistik-Einwilligung schon vorliegt */
  (function(){ var c0 = getConsent(); if(c0) setTimeout(function(){ clarity(c0); }, 0); })();

  window.HLP_ADS = { load: load, conv: conv, quelle: quelle, banner: banner, hook: hook, doi: doi, config: CFG };
  load(getConsent());
})();
