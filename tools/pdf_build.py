"""Builds the 2-page visual portfolio PDF in ca/es/en from repo assets."""
import html
from playwright.sync_api import sync_playwright

import os
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..')) + '/'
ANTON = R + 'tools/fonts/Anton-Regular.ttf'
INTER = R + 'tools/fonts/'

VIDS = [("VLOG | Un día como PRENSA para la NFL en WEMBLEY", "vlog"),
        ("VLOG | Los JJOO desde dentro. ¡Un SUEÑO!", "vlog"),
        ("La previa de la SuperBowl, desde San Francisco", "guia"),
        ("El CONCURS de CASTELLS des de dins", "vlog"),
        ("¿El mejor BENIDORM FEST de la HISTORIA?", "rep"),
        ("Una de castells y ajedrez | HailMary des del Condado", "pod")]

T = {
 'ca': dict(
  acts=[("Primer acte","L'arribada del futbol americà a Catalunya i l'època daurada dels 90."),("Segon acte","La desaparició del 2003 i la cara oculta de l'esport minoritari."),("Tercer acte","El retorn amb nova propietat i la temporada fallida del 2024.")],
  role="Periodista · Producció de TV, ràdio i premsa", h1="Esport, cultura i política",
  lead="Periodista que explica l'actualitat esportiva, cultural i política, especialitzat en producció de televisió, ràdio i premsa.",
  stats=[("2020", "El Condado en marxa"), ("NFL", "i Benidorm Fest, mitjà acreditat"), ("2", "emissores: Catalunya Ràdio i Ràdio 4"), ("3", "idiomes: català, castellà i anglès")],
  cond="Mitjà digital i podcast propi: vlogs des de dins, previes, anàlisi i el podcast HailMary, a YouTube, Instagram, TikTok, X i Spotify.",
  cat=dict(vlog="Vlog", pod="Podcast", guia="Previa", rep="Anàlisi"), more="Últim any: més de 90.000 reproduccions en reels i 20.000 a YouTube · Benidorm Fest 2026: més de 34.000 en reels",
  st="En desenvolupament · Cerca de productora", by="Un documental de Marc Alonso",
  dlog="La història dels Barcelona Dragons: del títol de la World Bowl del 1997 a la desaparició del 2003, el retorn el 2020 i una última temporada caòtica fora de l'ELF. Un relat sobre la fragilitat de l'èxit i l'esport minoritari a Catalunya, explicat des de dins.",
  tz="Teaser", radio="Ràdio",
  rad=[("Catalunya Ràdio", "Productor d'informatius: butlletins i Catalunya Migdia · 2026"), ("Ràdio 4 · RNE", "Redacció, locució i producció per als informatius de cap de setmana · 2025")],
  pieces="Peces", aud=[("Inauguració del parc de les Glòries", "Notícia"), ("Augmenten les consultes sobre suïcidi", "Notícia"), ("Avisos automàtics d'accidents", "Reportatge"), ("Arrenca la jornada electoral a Alemanya", "Crònica"), ("Olly guanya el Festival de Sanremo", "Crònica"), ("Un test per detectar l'Alzheimer de manera precoç", "Notícia")],
  edu="Formació", eduL=[("Diploma d'Especialització en Producció de TV, Ràdio i Premsa", "UAB · 2026"), ("Grau en Periodisme", "UAB · 2025"), ("Grau en Educació Primària, menció d'Educació Física", "UB · 2020")],
  com="Comunicació", comL=[("Community Manager · Barcelona Dragons", "2024"), ("Creador de contingut · El Condado", "Des del 2020")],
  tools="Eines", talk="Parlem?", listen="Vídeos, àudios i episodis a la web"),
 'es': dict(
  acts=[("Primer acto","La llegada del fútbol americano a Cataluña y la época dorada de los 90."),("Segundo acto","La desaparición de 2003 y la cara oculta del deporte minoritario."),("Tercer acto","El regreso con nueva propiedad y la temporada fallida de 2024.")],
  role="Periodista · Producción de TV, radio y prensa", h1="Deporte, cultura y política",
  lead="Periodista que cuenta la actualidad deportiva, cultural y política, especializado en producción de televisión, radio y prensa.",
  stats=[("2020", "El Condado en marcha"), ("NFL", "y Benidorm Fest, medio acreditado"), ("2", "emisoras: Catalunya Ràdio y Ràdio 4"), ("3", "idiomas: catalán, castellano e inglés")],
  cond="Medio digital y podcast propio: vlogs desde dentro, previas, análisis y el podcast HailMary, en YouTube, Instagram, TikTok, X y Spotify.",
  cat=dict(vlog="Vlog", pod="Podcast", guia="Previa", rep="Análisis"), more="Último año: más de 90.000 reproducciones en reels y 20.000 en YouTube · Benidorm Fest 2026: más de 34.000 en reels",
  st="En desarrollo · Búsqueda de productora", by="Un documental de Marc Alonso",
  dlog="La historia de los Barcelona Dragons: del título de la World Bowl de 1997 a su desaparición en 2003, el regreso en 2020 y una última temporada caótica fuera de la ELF. Un relato sobre la fragilidad del éxito y el deporte minoritario en Cataluña, contado desde dentro.",
  tz="Teaser", radio="Radio",
  rad=[("Catalunya Ràdio", "Productor de informativos: boletines y Catalunya Migdia · 2026"), ("Ràdio 4 · RNE", "Redacción, locución y producción para los informativos de fin de semana · 2025")],
  pieces="Piezas", aud=[("Inauguración del parque de las Glòries", "Noticia"), ("Aumentan las consultas sobre suicidio", "Noticia"), ("Avisos automáticos de accidentes", "Reportaje"), ("Arranca la jornada electoral en Alemania", "Crónica"), ("Olly gana el Festival de Sanremo", "Crónica"), ("Un test para detectar el alzhéimer de forma precoz", "Noticia")],
  edu="Formación", eduL=[("Diploma de Especialización en Producción de TV, Radio y Prensa", "UAB · 2026"), ("Grado en Periodismo", "UAB · 2025"), ("Grado en Educación Primaria, mención en Educación Física", "UB · 2020")],
  com="Comunicación", comL=[("Community Manager · Barcelona Dragons", "2024"), ("Creador de contenido · El Condado", "Desde 2020")],
  tools="Herramientas", talk="¿Hablamos?", listen="Vídeos, audios y episodios en la web"),
 'en': dict(
  acts=[("Act one","American football arrives in Catalonia and the golden era of the 90s."),("Act two","The 2003 disappearance and the hidden side of minority sport."),("Act three","The return under new ownership and the failed 2024 season.")],
  role="Journalist · TV, radio and press production", h1="Sport, culture and politics",
  lead="Journalist covering sport, culture and politics, specialising in television, radio and press production.",
  stats=[("2020", "El Condado launched"), ("NFL", "and Benidorm Fest accredited media"), ("2", "broadcasters: Catalunya Ràdio and Ràdio 4"), ("3", "languages: Catalan, Spanish, English")],
  cond="My own digital outlet and podcast: behind-the-scenes vlogs, previews, analysis and the HailMary podcast, on YouTube, Instagram, TikTok, X and Spotify.",
  cat=dict(vlog="Vlog", pod="Podcast", guia="Preview", rep="Analysis"), more="Last year: over 90,000 reel views and 20,000 YouTube views · Benidorm Fest 2026: over 34,000 reel views",
  st="In development · Seeking a production company", by="A documentary by Marc Alonso",
  dlog="The story of the Barcelona Dragons: from the 1997 World Bowl title to their disappearance in 2003, their return in 2020 and a chaotic final season out of the ELF. A story about the fragility of success and minority sport in Catalonia, told from the inside.",
  tz="Teaser", radio="Radio",
  rad=[("Catalunya Ràdio", "News producer: hourly bulletins and Catalunya Migdia · 2026"), ("Ràdio 4 · RNE", "Writing, voicing and producing weekend news · 2025")],
  pieces="Pieces", aud=[("Glòries Park opens", "News"), ("Rise in suicide-related consultations", "News"), ("Automatic crash alerts", "Feature"), ("Polling day gets under way in Germany", "Report"), ("Olly wins the Sanremo Festival", "Report"), ("A test for early detection of Alzheimer's", "News")],
  edu="Education", eduL=[("Postgraduate Diploma in TV, Radio and Press Production", "UAB · 2026"), ("BA in Journalism", "UAB · 2025"), ("BA in Primary Education, Physical Education", "UB · 2020")],
  com="Communications", comL=[("Community Manager · Barcelona Dragons", "2024"), ("Content creator · El Condado", "Since 2020")],
  tools="Tools", talk="Let's talk", listen="Videos, audio and episodes on the website"),
}
EPS = {'ca': [('Animales en la NFL, Madrid y expansión | Hail Mary', '1 des. 2026', '56 min'), ("Una de castells y ajedrez", '28 set. 2026', "44 min"), ("¿Estamos dentro de una burbuja? | HailMary", '22 set. 2026', "36 min")],
 'es': [('Animales en la NFL, Madrid y expansión | Hail Mary', '1 dic. 2026', '56 min'), ("Una de castells y ajedrez", '28 sept. 2026', "44 min"), ("¿Estamos dentro de una burbuja? | HailMary", '22 sept. 2026', "36 min")],
 'en': [('Animales en la NFL, Madrid y expansión | Hail Mary', '1 Dec 2026', '56 min'), ("Una de castells y ajedrez", '28 Sep 2026', "44 min"), ("¿Estamos dentro de una burbuja? | HailMary", '22 Sep 2026', "36 min")]}
TOOLS = ["DaVinci Resolve", "Fusion", "OBS Studio", "CapCut", "Canva", "Riverside.fm"]
e = html.escape
PLAY = '<svg viewBox="0 0 20 20" width="16" height="16"><circle cx="10" cy="10" r="10" fill="#1fcfa3"/><path d="M8 6l6 4-6 4z" fill="#06261d"/></svg>'

def page(L):
    t = T[L]
    stats = ''.join(f'<div class="stat"><b>{e(a)}</b><span>{e(b)}</span></div>' for a, b in t['stats'])
    vids = ''.join(f'<div class="vt"><i>{t["cat"][c]}</i>{PLAY}<p>{e(n)}</p></div>' for n, c in VIDS)
    rad = ''.join(f'<div class="rr"><b>{e(a)}</b><span>{e(b)}</span></div>' for a, b in t['rad'])
    aud = ''.join(f'<li>{e(a)}<em>{e(b)}</em></li>' for a, b in t['aud'])
    edu = ''.join(f'<li>{e(a)}<em>{e(b)}</em></li>' for a, b in t['eduL'])
    com = ''.join(f'<li>{e(a)}<em>{e(b)}</em></li>' for a, b in t['comL'])
    eps = ''.join(f'<div class="ep">{PLAY}<b>{e(n)}</b><span>{d} · {m}</span></div>' for n, d, m in EPS[L])
    acts = ''.join(f'<div><b>{e(a)}</b><span>{e(b)}</span></div>' for a, b in t['acts'])
    tools = ''.join(f'<span>{x}</span>' for x in TOOLS)
    return f'''<!DOCTYPE html><html lang="{L}"><head><meta charset="utf-8"><style>
@font-face{{font-family:A;src:url(file://{ANTON})}}
@font-face{{font-family:I;src:url(file://{INTER}Inter-Regular.otf);font-weight:400}}
@font-face{{font-family:I;src:url(file://{INTER}Inter-SemiBold.otf);font-weight:600}}
@page{{size:A4;margin:0}}*{{box-sizing:border-box;margin:0;padding:0}}
body{{font:400 9.2pt/1.45 I;color:#141615;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.pg{{width:210mm;height:297mm;overflow:hidden;position:relative;page-break-after:always;background:#fff}}
.dark{{background:#141615;color:#eceeed}}
h2{{font:400 22pt/1 A;margin-bottom:3mm}}
.top{{padding:14mm 14mm 9mm;display:grid;grid-template-columns:44mm 1fr;gap:9mm;align-items:center}}
.ph{{width:44mm;height:44mm;border-radius:50%;border:1.6mm solid #1fcfa3;background:url(file://{R}marc.jpg) 50% 22%/cover}}
.nm{{font:400 30pt/1 A;color:#fff}}.nm span{{color:#1fcfa3}}
.role{{color:#a3aaa7;margin:2mm 0 5mm;font-weight:600}}
.h1{{font:400 25pt/1 A;color:#fff;margin-bottom:2.5mm}}.lead{{color:#c4cbc8;font-size:9.6pt}}
.stats{{display:grid;grid-template-columns:repeat(4,1fr);background:#1fcfa3;color:#06261d}}
.stat{{padding:5mm 5mm 5.5mm;border-right:.3mm solid rgba(6,38,29,.25)}}.stat:last-child{{border:0}}
.stat b{{display:block;font:400 22pt/1 A}}.stat span{{font-size:8.2pt;font-weight:600;line-height:1.3;display:block;margin-top:1.5mm}}
.sec{{padding:9mm 14mm 0}}
.ch{{display:grid;grid-template-columns:30mm 1fr;gap:7mm;align-items:center;margin-bottom:6mm}}
.ch img{{width:30mm;border-radius:2mm}}.ch p{{color:#444;font-size:9.8pt}}
.vg{{display:grid;grid-template-columns:repeat(3,1fr);gap:3.5mm}}
.vt{{background:#141615;border-radius:2mm;padding:4mm;height:27mm;position:relative;color:#fff}}
.vt i{{font-style:normal;font-weight:600;font-size:7.6pt;color:#1fcfa3}}.vt svg{{position:absolute;right:4mm;top:3.6mm}}
.vt p{{position:absolute;left:4mm;right:4mm;bottom:3.6mm;font-weight:600;font-size:8.8pt;line-height:1.3}}
.more{{margin-top:3.5mm;color:#0b8f6f;font-weight:600}}
.foot1{{display:none!important;position:absolute;bottom:9mm;left:14mm;right:14mm;color:#888;font-size:8pt;display:flex;justify-content:space-between}}
.doc{{background:#0b0c0c;color:#e9ece9;padding:13mm 14mm 11mm;display:grid;grid-template-columns:52mm 1fr;gap:8mm}}
.eg{{display:grid;grid-template-columns:repeat(3,1fr);gap:3.5mm}}.ep{{border:.4mm solid #1fcfa3;border-radius:2mm;padding:4mm;min-height:24mm}}.ep svg{{display:block;margin-bottom:2mm}}.ep b{{display:block;font-size:9pt;line-height:1.3}}.ep span{{color:#777;font-size:8pt}}
.acts{{display:grid;grid-template-columns:repeat(3,1fr);gap:4mm;margin-top:6mm}}.acts div{{border-top:.6mm solid #1d6b35;padding-top:2mm}}.acts b{{display:block;color:#f2c230;font:400 12pt A}}.acts span{{color:#b4bbb6;font-size:8.2pt;line-height:1.35;display:block;margin-top:1mm}}
.doc{{padding:15mm 14mm 14mm!important;grid-template-columns:62mm 1fr!important}}.doc img{{width:62mm;border-radius:1.5mm;display:block}}
.pill{{display:inline-block;background:#f2c230;color:#1b1503;font-weight:600;font-size:8pt;padding:1.2mm 3.5mm;border-radius:5mm;margin-bottom:3mm}}
.doc h2{{color:#f2c230;font-size:24pt;margin-bottom:1.5mm}}.by{{color:#9aa39e;margin-bottom:4mm}}.doc p{{color:#c7cdc9}}
.tz{{margin-top:4mm;color:#f2c230;font-weight:600}}
.two{{display:grid;grid-template-columns:1fr 1fr;gap:9mm}}
.rr{{border-top:.5mm solid #141615;padding:2.6mm 0 3mm}}.rr b{{display:block;font:400 15pt/1.1 A}}.rr span{{color:#555}}
ul{{list-style:none}}li{{padding:1.7mm 0;border-bottom:.25mm solid #ddd;font-weight:600;font-size:8.8pt}}li em{{display:block;font-style:normal;font-weight:400;color:#777;font-size:8pt}}
h3{{font:400 13pt/1 A;margin-bottom:2mm}}
.three{{display:grid;grid-template-columns:1.25fr 1fr 1fr;gap:7mm;margin-top:7mm}}
.tags span{{display:inline-block;border:.3mm solid #ccc;border-radius:4mm;padding:.8mm 2.6mm;margin:0 1.2mm 1.6mm 0;font-size:8pt}}
.cta{{position:absolute;left:0;right:0;bottom:0;background:#1fcfa3;color:#06261d;padding:8mm 14mm;display:grid;grid-template-columns:auto 1fr;gap:10mm;align-items:center}}
.cta h2{{font-size:28pt;margin:0}}.cta .m{{font:400 15pt A}}.cta p{{font-weight:600;font-size:8.6pt;margin-top:1mm}}
</style></head><body>
<section class="pg">
 <div class="dark top"><div class="ph"></div><div>
  <div class="nm">MARC ALONSO <span>I BUENO</span></div><div class="role">{e(t['role'])}</div>
  <div class="h1">{e(t['h1'])}</div><p class="lead">{e(t['lead'])}</p></div></div>
 <div class="stats">{stats}</div>
 <div class="sec"><div class="ch"><img src="file://{R}condado.jpg"><div><h2>El Condado</h2><p>{e(t['cond'])}</p></div></div>
  <div class="vg">{vids}</div><div class="more">{e(t['more'])}</div></div>
 <div class="sec" style="padding-top:6.5mm"><div class="two"><div><h2>{t['radio']}</h2>{rad}</div><div><h3 style="margin-top:2mm">{t['pieces']}</h3><ul>{aud}</ul></div></div></div>
 <div class="foot1"><span>podcastelcondado.github.io/Portfolio</span><span>1/2</span></div>
</section>
<section class="pg">
 <div class="doc"><img src="file://{R}dragons.jpg"><div><span class="pill">{e(t['st'])}</span><h2>L'últim alè dels Dragons</h2>
  <div class="by">{e(t['by'])}</div><p>{e(t['dlog'])}</p><div class="tz">▶ {t['tz']} · youtu.be/Bhmk9Lj7eF0</div><div class="acts">{acts}</div></div></div>
 <div class="sec" style="padding-top:9mm"><h2>Podcast</h2><div class="eg">{eps}</div><div class="three" style="margin-top:8mm"><div><h3>{t['edu']}</h3><ul>{edu}</ul></div><div><h3>{t['com']}</h3><ul>{com}</ul></div><div><h3>{t['tools']}</h3><div class="tags">{tools}</div></div></div></div>
 <div class="cta"><h2>{e(t['talk'])}</h2><div><div class="m">podcastelcondado@gmail.com</div>
  <p>podcastelcondado.github.io/Portfolio · {e(t['listen'])}</p>
  <p>LinkedIn: marc-alonso-bueno · Instagram: @marcalob97 · X: @MarcAloB · Bluesky: @marcalob.bsky.social</p></div></div>
</section></body></html>'''

if __name__ == '__main__':
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=os.environ.get("CHROME") or None)  # cal: pip install playwright && playwright install chromium
        for L, f in [('ca', 'CA'), ('es', 'ES'), ('en', 'EN')]:
            src = R + f'tools/_pdf_{L}.html'; open(src, 'w').write(page(L))
            pg = b.new_page(); pg.goto('file://' + src); pg.wait_for_timeout(400)
            pg.pdf(path=f'{R}pdf/Portfolio_Marc_Alonso_{f}.pdf', width='210mm', height='297mm', print_background=True, margin={'top': '0', 'bottom': '0', 'left': '0', 'right': '0'})
            pg.close(); os.remove(src)
        b.close()
