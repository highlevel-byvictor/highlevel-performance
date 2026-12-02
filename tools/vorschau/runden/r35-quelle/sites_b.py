"""Akquise DM 02.12.2026 · Teil B: Permanent-Cosmetic Claudia van Urk Dam (Detmold), Ellisan Beauty (Essen)."""
from common import *
SITES = {}

# ───────────── 4. Permanent-Cosmetic, Detmold ─────────────
def b_pc(s):
    return (hd(s, True) + hero_split(s, dict(
        imgs=['h1.jpg', 'h2.jpg', 'h3.jpg'], pos={'h1.jpg': '55% 45%', 'h2.jpg': '50% 50%', 'h3.jpg': '50% 40%'}, big='2007',
        ubar=[('Seit 2007', 'Studio in Detmold'), ('PhiBrows', 'Artist'), ('Online', 'Termin buchen')],
        ey='Permanent-Cosmetic · Claudia van Urk Dam · Detmold',
        h1='Let´s create <em>something beautiful.</em>',
        sub='Powderbrows, Aquarell Lips, Microblading und YUMI™ Lashes: natürlich, individuell und mit viel Erfahrung. Ich beginne erst, wenn wir beide von der Vorzeichnung 100-prozentig überzeugt sind.'))
        + scroller('behandlungen', 'Meine Behandlungen', 'Natürlich schön, <em>jeden Morgen.</em>', 'Soft-Shading ist die sanfteste Pigmentierung, die es derzeit gibt. Das Ergebnis ist je nach Wunsch sehr natürlich oder ausdrucksstark.', [
            ('Powderbrows | Combibrows', 'b1.jpg', 'Pudrige Schattierung mit Ombré-Verlauf oder die Kombination aus Härchenzeichnung und Puder.', '50% 50%'),
            ('Aquarell Lips', 'b2.jpg', 'Kontur und Farbe fließend ineinander, mit wasserlöslichen Pigmenten für ein natürliches Ergebnis.', '50% 50%'),
            ('Microblading | PhiBrows', 'b3.jpg', 'Härchenzeichnung von Hand in die oberste Hautschicht, die Alternative zum klassischen Permanent Make-up.', '50% 50%'),
            ('YUMI™ Lashes | Browlift', 'b4.jpg', 'Wimpernlaminierung mit Keratin für mehr Schwung, Volumen und Dichte. Hält bis zu 2 bis 3 Monate.', '50% 45%'),
            ('Microneedling', 'b5.jpg', 'Minimal-invasiv und hautverjüngend, bei einer Vielzahl von Hautproblemen.', '50% 40%')])
        + gallery('ergebnisse', 'Ergebnisse', 'Brauen und Lippen <em>aus meinem Studio.</em>', [
            ('e1.jpg', 'a', '50% 50%'), ('e2.jpg', 'b', '50% 50%'), ('e3.jpg', 'c', '50% 50%'), ('e4.jpg', 'd', '50% 50%')], 'alt')
        + story('ueber', 'Über mich', 'Claudia-Christine <em>van Urk Dam.</em>', [
            'Im Oktober 2007 eröffnete ich mein Studio in Detmold. Seitdem ist meine Arbeit meine Leidenschaft.',
            'Um dir den bestmöglichen Service zu bieten, bilde ich mich regelmäßig weiter und arbeite stetig an meiner Perfektion als Permanent Make-up und PhiBrows Artist. Vor jeder ersten Behandlung gibt es ein ausführliches Beratungsgespräch.'],
            'claudia.jpg', 'Claudia-Christine van Urk Dam', tl=[('Okt. 2007', 'Eröffnung in Detmold'), ('Soft-Shading', 'Powderbrows, Aquarell Lips'), ('Nachbehandlung', 'nach 4 bis 6 Wochen')], cls='dk')
        + stimmen('stimmen', 'Danke für euer Vertrauen', 'Was meine Kundinnen <em>sagen.</em>', [
            ('Ich war eine der ersten Kundinnen, die mit der Kunst des Microblading mit vollen Augenbrauen gesegnet wurde, und freue mich jeden Morgen beim Blick in den Spiegel.', 'Nina Gieseke'),
            ('Hier fühlt man sich einfach rundum wohl. Es wird mit einem unglaublichen Blick fürs Detail und Perfektion gearbeitet.', 'Beke Bergmann')],
            'Stimmen von der bisherigen Website permanent-cosmetic.de.', 'alt')
        + contact(s) + footer(s))

S = SITES['pc'] = site(
    slug='permanent-cosmetic-detmold', firma='Permanent-Cosmetic Claudia van Urk Dam', web='permanent-cosmetic.de', fonts='r35pc', du=True,
    title='Permanent-Cosmetic Detmold – Claudia van Urk Dam', desc='Permanent Make-up in Detmold seit 2007: Powderbrows, Aquarell Lips, Microblading und PhiBrows, YUMI Lashes und Microneedling bei Claudia van Urk Dam.',
    tel='0160 1200150', tel_i='+491601200150', mail='info@permanent-cosmetic.de', adresse='Freiligrathstraße 2, 32756 Detmold',
    cta='Termin anfragen', nav=[('Behandlungen', 'behandlungen'), ('Ergebnisse', 'ergebnisse'), ('Über mich', 'ueber'), ('Stimmen', 'stimmen'), ('Kontakt', 'kontakt')],
    hours=[('Mo – Fr', 'nur mit Termin'), ('Online', 'Terminbuchung')],
    form_opts=['Powderbrows / Combibrows', 'Aquarell Lips', 'Microblading / PhiBrows', 'YUMI Lashes / Browlift', 'Microneedling', 'Beratungstermin'],
    form_h3='Termin anfragen', form_p='Sag mir kurz, was dich interessiert. Ich melde mich bei dir.', form_btn='Rückruf anfordern',
    kt_ey='Ich freue mich auf dich', kt_h2='Entspannung, Wohlbefinden <em>und Auszeit.</em>', kt_p='Mein Angebot findet ausschließlich mit Terminvergabe statt. Ich arbeite montags bis freitags.',
    social=[('Instagram', 'https://www.instagram.com/permanentcosmetic/')],
    vars=V.format(ink='#1a1817', mute='#625c57', p='#1a1817', pi='#fff', dk='#141211', s2='#f5f0ea', fh='"Cormorant",Georgia,serif', fb='"Jost",system-ui,sans-serif', lh=58, ft='#141211'),
    css='''.h2{font-weight:500;line-height:1.04;font-size:clamp(36px,4vw,60px)}.h2 em{font-style:italic;color:#a88a6c}.dk .h2 em{color:#d9c2a5}.alt{background:#f5f0ea}
.st.dk{background:#141211;color:#fff}.st.dk .lead{color:rgba(255,255,255,.84)}.gl .grid{grid-template-columns:repeat(4,1fr)}.gl .grid figure{grid-column:auto!important;grid-row:auto!important;aspect-ratio:1/1}
@media(max-width:820px){.gl .grid{grid-template-columns:1fr 1fr}}.st.dk .tl b{color:#d9c2a5}''' + QCSS + RUND)
S['css2'] = '.hz{--hz-bg:#141211;--hz-ink:#fff;--hz-mute:rgba(255,255,255,.84);--hz-stroke:rgba(217,194,165,.35);--hz-line:rgba(255,255,255,.2)}.hz h1{font-weight:500;font-size:clamp(42px,5vw,80px)}.hz h1 em{color:#d9c2a5;font-style:italic}.hz .ey{color:#d9c2a5}.hz .btn-a{background:#d9c2a5;color:#141211}.hz .btn-o{color:#fff;border-color:rgba(255,255,255,.6)}'
S['bot'] = BOTDU('Clara', 'deine Studio-Lotsin', 'Permanent-Cosmetic', S, [
    ['Wie bekomme ich einen Termin?', 'Nur mit Termin, montags bis freitags. Online oder unter 0160 1200150.'],
    ['Was sind Powderbrows?', 'Eine pudrig wirkende Schattierung mit leichtem Ombré-Verlauf. Die Nachbehandlung nach 4 bis 6 Wochen gehört dazu.'],
    ['Wie lange halten YUMI Lashes?', 'Der Effekt hält bis zu 2 bis 3 Monate, ohne zusätzliche Korrektur.']],
    ['#behandlungen', '#ergebnisse', '#ueber', '#kontakt'])
S['logo'] = 'logo.png'; S['logo_ft'] = 'logo_w.png'
S['img'] = {'logo.png': ('pc/img/i000.jpg', 500, 'trimalpha'), 'logo_w.png': ('pc/img/i022.png', 500),
    'h1.jpg': ('pc/img/i001.jpg', 1800), 'h2.jpg': ('pc/img/i002.jpg', 1800), 'h3.jpg': ('pc/img/i004.jpg', 1800),
    'b1.jpg': ('pc/img/i019.jpg', 1000), 'b2.jpg': ('pc/img/i021.jpg', 1000), 'b3.jpg': ('pc/img/i051.jpg', 1000), 'b4.jpg': ('pc/img/i052.jpg', 1000), 'b5.jpg': ('pc/img/i005.jpg', 1000),
    'e1.jpg': ('pc/img/i017.jpg', 900), 'e2.jpg': ('pc/img/i024.jpg', 900), 'e3.jpg': ('pc/img/i035.jpg', 900), 'e4.jpg': ('pc/img/i037.jpg', 900),
    'claudia.jpg': ('pc/img/i007.jpg', 1100)}
S['body'] = b_pc

# ───────────── 5. Ellisan Beauty, Essen ─────────────
def b_el(s):
    return (hd(s, False) + hero_split(s, dict(
        imgs=['h1.jpg', 'h2.jpg', 'h3.jpg'], pos={'h1.jpg': '50% 40%', 'h2.jpg': '50% 40%', 'h3.jpg': '50% 40%'}, big='EB',
        ubar=[('Mo – Fr', '09:00 – 18:00 Uhr'), ('Sa', '09:00 – 13:00 Uhr'), ('Essen', 'Meybuschhof 2')],
        ey='Ellisan Beauty · Ihr Kosmetikstudio in Essen',
        h1='Von Kopf bis Fuß <em>verwöhnt.</em>',
        sub='Permanent Make-up, Wimpernverlängerung, Gesichtsbehandlungen, Microneedling, Nägel und Fußpflege bei Kosmetikerin Sandra Zube. Die perfekte Mischung aus Entspannung und Pflege.'))
        + panels('leistungen', 'Meine Leistungen', 'Natürliche Schönheit, <em>die bleibt.</em>', 'Individuell abgestimmt auf Ihre Wünsche, mit hochwertigen Produkten.', [
            ('Permanent Make-up', 'l1.jpg', 'Augenbrauen voller und definierter, Lippen mit mehr Ausdruck, ein dezenter Lidstrich. Ohne tägliches Nachschminken.', '50% 40%'),
            ('Wimpernverlängerung', 'l2.jpg', 'Natürlich für den Alltag oder glamourös für besondere Anlässe, mit hochwertigen Materialien.', '50% 45%'),
            ('Wimpernlifting', 'l3.jpg', 'Mehr Schwung, Länge und Volumen für Ihre eigenen Wimpern. Hält bis zu 6 Wochen.', '50% 45%'),
            ('Gesichtsbehandlung', 'l4.jpg', 'Tiefenreinigend, feuchtigkeitsspendend oder Anti-Aging, für einen gesunden Glow.', '50% 40%'),
            ('Microneedling', 'l5.jpg', 'Regt die Kollagenproduktion an, für einen strafferen, ebenmäßigen Teint.', '50% 40%')])
        + story('ueber', 'Über mich', 'Schönheit und Entspannung <em>an einem Ort.</em>', [
            'Als erfahrene Kosmetikerin ist es meine Leidenschaft, Ihre natürliche Schönheit zum Strahlen zu bringen und Ihnen gleichzeitig eine erholsame Auszeit vom Alltag zu bieten.',
            'In meinem gemütlichen und professionellen Studio verwöhne ich Sie mit Behandlungen, die speziell auf Ihre Bedürfnisse abgestimmt sind. Kosmetik ist für mich weit mehr als nur äußerliche Pflege.'],
            'sandra.jpg', 'Sandra Zube, Inhaberin von Ellisan Beauty', tl=[('Inhaberin', 'Sandra Zube'), ('Von Kopf bis Fuß', 'Gesicht, Wimpern, Nägel'), ('Termine', 'telefonisch')], cls='dk')
        + preise('preise', 'Preise', 'Klare Preise, <em>ehrliche Beratung.</em>', 'Ein Auszug aus meiner Preisliste.', [
            ('Permanent Make-up', [('Powder Brows', 'inklusive Nachbehandlung', '450 €'), ('Lidstrich oben/unten', 'inklusive Nachbehandlung', '400 €'), ('Lidstrich oben', 'inklusive Nachbehandlung', '250 €'), ('Lippenkontur', 'inklusive Nachbehandlung', '350 €')]),
            ('Wimpern & Gesicht', [('Wimpernverlängerung 1:1', 'Neuanlage', '99 €'), ('Anti-Aging-Behandlung', 'Enzympeeling, Lifting-Elixier, Hydration-Maske, Massage', '120 €'),
                                   ('Beach Day Spezial', 'Bernsteinpeeling, Ampulle, Gesichts-, Dekolleté- und Armmassage, Spezialmaske', '149 €'), ('Mikrodermabrasion', '', '119 €')])],
            'Preise laut Preisliste auf ellisanbeauty.de. Bei Absage weniger als 24 Stunden vorher oder Nichterscheinen wird eine Ausfallgebühr berechnet.', 'alt')
        + promo('nails', 'nails.jpg', 'Hände & Füße', 'Perfekte Pflege <em>für Hände und Füße.</em>',
                'Maniküre und Pediküre, trendige Nageldesigns und entspannende Behandlungen für Ihre Füße, ergänzt durch Fußbäder und nährende Masken.',
                ['Maniküre und Nageldesign', 'Pediküre mit Fußbad', 'Waxing'], 'Termin vereinbaren')
        + contact(s) + footer(s))

S = SITES['el'] = site(
    slug='ellisan-beauty-essen', firma='Ellisan Beauty', web='ellisanbeauty.de', fonts='r35el',
    title='Ellisan Beauty – Kosmetikstudio in Essen', desc='Ellisan Beauty in Essen: Permanent Make-up, Wimpernverlängerung und -lifting, Gesichtsbehandlungen, Microneedling, Nägel und Fußpflege bei Sandra Zube.',
    tel='0174 6938231', tel_i='+491746938231', mail='info@ellisanbeauty.de', adresse='Meybuschhof 2, 45327 Essen',
    cta='Termin vereinbaren', nav=[('Leistungen', 'leistungen'), ('Über mich', 'ueber'), ('Preise', 'preise'), ('Nägel', 'nails'), ('Kontakt', 'kontakt')],
    hours=[('Mo – Fr', '09:00 – 18:00'), ('Sa', '09:00 – 13:00')],
    form_opts=['Permanent Make-up', 'Wimpernverlängerung', 'Wimpernlifting', 'Gesichtsbehandlung', 'Microneedling', 'Nägel / Fußpflege', 'Sonstiges'],
    form_h3='Termin vereinbaren', form_p='Stressfrei und schnell: Sagen Sie mir kurz, was Sie interessiert, ich rufe Sie zurück.', form_btn='Rückruf anfordern',
    kt_ey='So finden Sie mich', kt_h2='Gönnen Sie sich <em>eine Auszeit.</em>', kt_p='Mein Studio finden Sie am Meybuschhof 2 in Essen. Termine nach Vereinbarung.',
    social=[('Instagram', 'https://www.instagram.com/ellisan_beauty/')],
    vars=V.format(ink='#191614', mute='#5f5852', p='#A9844F', pi='#fff', dk='#0f0d0c', s2='#f7efe9', fh='"Bodoni Moda",Georgia,serif', fb='"Mulish",system-ui,sans-serif', lh=72, ft='#0f0d0c') + DKHD.format(c='#0f0d0c'),
    css='''.h2{font-weight:500;line-height:1.06}.h2 em{font-style:italic;color:#A9844F}.dk .h2 em{color:#d8b77f}.alt{background:#f7efe9}.hd .nav a{color:#fff}
.st.dk{background:#0f0d0c;color:#fff}.st.dk .lead{color:rgba(255,255,255,.84)}.promo .tag{background:#A9844F;color:#fff}''' + PCSS + RUND)
S['css2'] = '.hz{--hz-bg:#0f0d0c;--hz-ink:#fff;--hz-mute:rgba(255,255,255,.84);--hz-stroke:rgba(169,132,79,.4);--hz-line:rgba(255,255,255,.2)}.hz h1{font-weight:500;font-size:clamp(40px,4.6vw,74px)}.hz h1 em{color:#d8b77f;font-style:italic}.hz .ey{color:#d8b77f}.hz .btn-o{color:#fff;border-color:rgba(255,255,255,.6)}'
S['bot'] = BOT('Ella', 'Ihre Beauty-Lotsin', 'Ellisan Beauty', S, [
    ['Öffnungszeiten', 'Mo–Fr 9–18 Uhr, Sa 9–13 Uhr, Termine nach Vereinbarung. Telefon: 0174 6938231.'],
    ['Was kosten Powder Brows?', '450 € inklusive Nachbehandlung (laut Preisliste).'],
    ['Wie lange hält ein Wimpernlifting?', 'Bis zu 6 Wochen, ganz ohne Extensions oder Mascara.']],
    ['#leistungen', '#ueber', '#preise', '#kontakt'])
S['logo'] = 'logo.png'
S['img'] = {'logo.png': (R + 'el/logo_pad.png', 0), 'h1.jpg': ('el/img/i010.png', 1800), 'h2.jpg': ('el/img/i015.jpg', 1600), 'h3.jpg': ('el/img/i026.jpg', 1600),
    'l1.jpg': ('el/img/i004.png', 1200), 'l2.jpg': ('el/img/i005.png', 1200), 'l3.jpg': ('el/img/i006.png', 1200), 'l4.jpg': ('el/img/i007.png', 1200), 'l5.jpg': ('el/img/i008.png', 1200),
    'sandra.jpg': ('el/img/i011.jpg', 1100), 'nails.jpg': ('el/img/i009.jpg', 1200)}
S['body'] = b_el
