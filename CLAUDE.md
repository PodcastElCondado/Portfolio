# Portfolio de Marc Alonso i Bueno — instruccions per a Claude

Web personal i professional d'en Marc (periodista). Publicada amb GitHub Pages:
**https://podcastelcondado.github.io/Portfolio/** (branca `main`, arrel del repo). Cada push a `main` es publica sol en 1–2 minuts.

Marc escriu en castellà o català; respon-li en el mateix idioma. Treballa de nit (torn a Teladoc): sovint deixa encàrrecs per fer mentre no hi és.

## Estructura

| Fitxer | Què és |
|---|---|
| `index.html` | Tota la web en un sol fitxer: HTML + CSS + JS en línia. No hi ha build. |
| `marc.jpg`, `condado.jpg`, `dragons.jpg` | Foto d'en Marc, logo d'El Condado, cartell del documental |
| `og.jpg` | Imatge de previsualització en compartir l'enllaç (1200×630). Es genera amb `tools/og_build.py` a partir de `tools/og.html`. Si la canvies, puja el `?v=N` de `og:image` i `twitter:image` a `index.html` perquè WhatsApp/LinkedIn no ensenyin la vella de memòria cau |
| `audio/*.mp3` | Peces de ràdio (Ràdio 4) |
| `cv/CV_Marc_Alonso_{CAT,ESP,ENG}.pdf` | CV en tres idiomes (el botó "Currículum" baixa el de l'idioma actiu) |
| `pdf/Portfolio_Marc_Alonso_{CA,ES,EN}.pdf` | Portfolio de 2 pàgines, generat amb `tools/pdf_build.py` |
| `data/stats.json` | Estadístiques de la secció Audiència (s'actualitza sola cada setmana, vegeu més avall) |
| `tools/pdf_build.py` + `tools/fonts/` | Generador dels PDF (Playwright + Chromium; fonts Anton i Inter, llicència OFL) |
| `.nojekyll` | Perquè GitHub Pages serveixi els fitxers tal qual |

## Idiomes

La web és trilingüe: **català (per defecte), castellà i anglès**, per aquest ordre de prioritat.
- Tots els textos són a l'objecte `T` (`T.ca`, `T.es`, `T.en`) dins de l'últim `<script>`. Els elements HTML porten `data-i="clau"`.
- **Qualsevol text nou s'ha d'afegir als tres idiomes.** Una clau repetida dins el mateix idioma sobreescriu l'anterior: comprova-ho.
- La "ela geminada" (l·l) es pinta amb `<span class='pv'>·</span>` perquè la font Barlow posa el punt damunt la l. Si afegeixes text català amb l·l, fes-ho igual.
- Anglès: "press production" (no "print production"); el diploma és "Postgraduate Diploma in TV, Radio and Press Production".

## Seccions (ordre a la pàgina)

Inici (foto amb rètol de TV, titular "Esport, cultura i política", descàrregues) → El Condado (vídeos YouTube + reels) → Documental → Podcast → Ràdio → Perfil (formació, comunicació, eines, idiomes, primers escrits) → Audiència → Contacte.

## Tasques habituals

### Afegir un vídeo de YouTube
1. Títol **exacte** de YouTube (oEmbed: `https://www.youtube.com/oembed?url=https://www.youtube.com/watch?v=ID&format=json`).
2. A `index.html`, just sota la línia `const V=[`, afegeix `["TÍTOL","ID","categoria"],`. La llista va **del més recent al més antic**.
3. Categories: `vlog` (Vlogs), `pod` (Podcast HailMary), `guia` (Guies i previes, també explicadors), `rep` (Anàlisi: opinió i actualitat comentada), `report` (Reportatge: peça amb investigació/fets, des del 17/12/2026; el primer és el d'Eurovisió i Rússia/Israel). Les categories s'afegeixen quan apareix un vídeo que ho demana: si un vídeo no encaixa bé en cap, se'n pot crear una de nova (pas 4).
4. Només es mostren els `MAXV = 12` primers; el 13è desapareix sol. Les etiquetes de filtre es generen soles segons les categories visibles. Categoria nova: afegeix-la a `CAT_ORDER`, `catKey` i el text als tres idiomes.
5. Si el vídeo és una estrena programada encara privada, no es pot llegir el títol: demana'l a en Marc o espera que sigui públic.

**Automàtic (des de l'1/12/2026):** en Marc vol que els vídeos nous es publiquin sols, sense avisar-lo. Ho fa la tasca programada de Claude **"Publicar vídeos nuevos en el portfolio"**, cada dia a les **13:17** (Europe/Madrid), a l'entorn cloud **"portfolio"** (té `www.youtube.com` permès; a l'entorn Default YouTube està bloquejat).
- Detecta vídeos amb el RSS del canal: `https://www.youtube.com/feeds/videos.xml?channel_id=UC5xWb2_I_ZZqhyMtMVla4Jg` (últims 14 dies, IDs que no surten a `index.html`).
- Descarta els Shorts: `https://www.youtube.com/shorts/ID` respon **200 si és un Short** i **303 si és un vídeo normal**.
- Títol amb oEmbed; si el vídeo encara és privat, ho torna a provar l'endemà.
- Fa les comprovacions obligatories, commit "Nou vídeo: …" i push a `main`; avisa en Marc al mòbil.
- Per canviar-la: `update_trigger` sobre `trig_01FekTv7enExiLudtwhVRYzN`.

### Afegir un reel
A `const R=[...]`, al principi: `"ID_INSTAGRAM"` o, si també és a TikTok/Shorts, `["ID_INSTAGRAM","URL_TIKTOK","URL_SHORTS"]` (surt "També a TikTok (@compte) · YouTube"; el compte es llegeix de l'URL). En Marc té **dos comptes de TikTok**: **@condadocat** (esport en català) i **@marcalob** (el gran, el normal). Si un clip és a tots dos, posa'n un (prioritza @marcalob). Sempre l'enllaç d'Instagram com a principal. Si no hi ha TikTok, posa `""` al seu lloc.

La secció es diu **"Reels i clips"** (també hi van clips dels vídeos, no només reels originals). Només es mostren els `MAXR = 6` primers; els antics no cal esborrar-los.

**Automàtic (des de l'1/12/2026):** tasca programada **"Publicar reels y clips nuevos en el portfolio"** (`trig_013GPXgC73EorJ7NTikH9gz3`), cada dia a les **14:17** (Europe/Madrid), entorn "portfolio". Llegeix els reels d'Instagram via **Metricool** (IGRE02/IGRE06/IGRE03) i només afegeix els que porten **#ElCondado** al text (criteri d'en Marc: els reels personals no hi van). Si troba el mateix clip a YouTube Shorts (RSS del canal), hi posa l'enllaç. TikTok: Metricool només admet un compte i en Marc hi connectarà @marcalob; quan hi sigui (mètriques TKPO02/TKPO03/TKPO05), la tasca hi posarà l'enllaç sola. Els de @condadocat els avisa en Marc i s'afegeixen a mà. A 1/12/2026 encara no hi havia cap TikTok connectat a Metricool. Necessita el connector de Metricool afegit a la tasca des de claude.ai.

### Episodis del podcast
`const EP=[...]`: els 5 últims, amb títol, data, durada, URL de l'àudio (enclosure del RSS) i enllaç. RSS: `https://anchor.fm/s/dbef8c98/podcast/rss`. Spotify: `https://open.spotify.com/show/7HmENew442v1DZRjonUowm`.

**Automàtic (des de l'1/12/2026):** ho fa la tasca programada **"Publicar episodios nuevos del podcast en el portfolio"** (`trig_01Ki1ZGj9mipE9Fojo7Zm4yn`), cada dia a les **13:47** (Europe/Madrid), a l'entorn cloud **"portfolio"** (té `anchor.fm` permès). Si el RSS té episodis nous, reescriu `EP` amb els 5 últims, actualitza els 3 episodis del PDF (`EPS` a `tools/pdf_build.py`), regenera els PDF (`CHROME=/opt/pw-browsers/chromium python3 tools/pdf_build.py`), fa les comprovacions i push a `main` ("Nou episodi: …").

### Peces de ràdio
`const A=[[...emeses],[...proves d'estudi]]` amb `["clau","fitxer","durada"]`; els títols i subtítols són a `T.<idioma>.aud`.

### Estadístiques (secció Audiència)
- `data/stats.json` el reescriu cada **dilluns a les 7:49** una tasca programada de Claude ("Actualitzar estadístiques del portfolio (planificador)", `trig_01XA17mY578wwbFTURffYAry`; l'antiga amb Metricool està en pausa) amb les xifres del **planificador d'El Condado**: `https://el-condado-planificador.pages.dev/api/portfolio` (pública, només lectura, sense contrasenya; dades directes d'Instagram i YouTube, sense Metricool des del 29/12/2026). Si algun camp ve `null` o alguna data de `mod` té més de 3 dies, el fitxer es queda com estava. La tasca ha de córrer a l'entorn "portfolio", que té aquest domini permès. No l'editis a mà llevat que en Marc ho demani.
- Camps: `views_30d` (Instagram + YouTube), `tiktok_views_total` (visites acumulades de @marcalob + @condadocat; si la font no el dona, es conserva l'anterior; la web només el pinta a partir d'1 milió), `reels_engagement_pct`, `audience_18_34_pct`, `audience_spain_pct`, `updated`.
- No hi ha total de seguidors: són pocs al costat de les visites.
- Criteri d'en Marc amb les xifres: discretes, una per secció, les més cridaneres; millor creixement o pics que totals de seguidors (que són baixos). No destacar-les amb blocs grans.

### PDF del portfolio
Si canvia contingut que surt al PDF (vídeos destacats, ràdio, formació, xifres, episodis), regenera'l:
```
pip install playwright && playwright install chromium
python3 tools/pdf_build.py
```
Atenció: els textos del PDF són **dins de `tools/pdf_build.py`**, duplicats respecte a `index.html`. Si canvies un text a la web que també surt al PDF, canvia'l als dos llocs. Ha de quedar en **2 pàgines**.

### CV
Són PDF que en Marc fa fora; es poden retocar amb pypdf (el text és pla al content stream). Dades correctes: **Ràdio 4 (RNE) febrer–maig 2025, 228 h**; **Catalunya Ràdio juny–juliol 2026, 320 h** (productor d'informatius: butlletins horaris i Catalunya Migdia). Pendents per si en Marc ho vol: errata al CV català ("en productor" → "en producció") i el nom massa petit al CV anglès.

## Comportaments que NO s'han de trencar
- **Mòbil:** la pàgina ha d'obrir-se a dalt de tot (portada amb la foto). Els iframes d'Instagram i Spotify es carreguen amb `data-src` + IntersectionObserver (`lazyFrames`), i hi ha una protecció de scroll (`keepTop`, `goTop`, `pageshow`) fins que l'usuari toca la pàgina. Els enllaços amb `#secció` han de continuar funcionant.
- **GoatCounter** (`elcondado.goatcounter.com`, públic) compta visites i esdeveniments: `cv-<idioma>`, `portfolio-pdf-<idioma>`, `video-<id>`, `audio-<clau>`, `link-<url>`.
- Vídeos de YouTube amb miniatura i reproductor en clicar (youtube-nocookie).

## Comprovacions abans de cada push (obligatori)
Una vegada, un reemplaçament amb regex massa ampli va esborrar mitja web i la va deixar en blanc. Per això:
1. Fes canvis amb reemplaçaments exactes i únics (comprova que el text a substituir apareix exactament 1 vegada).
2. Extreu l'últim `<script>` a un `.js` i passa `node --check`.
3. Obre la pàgina en un navegador headless (Playwright), viewport de mòbil (390×844), i comprova: cap error de JS, `scrollY == 0` en carregar, i que hi ha 12 `#videos .vid`, els reels, `#documental`, `#podcast`, episodis, peces de ràdio (`.trk`) i les caixes de `#profile`. Canvia als tres idiomes.
4. Commit en català, curt (p. ex. "Nou vídeo: …"), i push a `main`.

## Dades de context (per redactar)
- **El Condado**: mitjà digital i podcast propi des del novembre del 2020 (YouTube @ElCondado_, Instagram @marcalob97, TikTok @condadocat, X @MarcAloB, Bluesky @marcalob.bsky.social). Mitjà acreditat a la NFL i al Benidorm Fest.
- **Documental** "L'últim alè dels Dragons" (Barcelona Dragons): **en desenvolupament, buscant productora i fent pressupost**. Teaser: https://youtu.be/Bhmk9Lj7eF0.
- **Formació**: Diploma d'Especialització en Producció de TV, Ràdio i Premsa (UAB, 2026); Grau en Periodisme (UAB, 2025); Grau en Educació Primària, menció d'Educació Física (UB, 2020).
- **Comunicació**: Community Manager dels Barcelona Dragons (abr.–set. 2024).
- Contacte professional: podcastelcondado@gmail.com. LinkedIn: https://www.linkedin.com/in/marc-alonso-bueno-267721a7/
- "Primers escrits" (blog del 2018–2019): han d'anar discrets, al final del Perfil.

## Idees pendents que en Marc ha esmentat
- Secció de col·laboracions en altres programes (ell ha de buscar el material).
- Domini propi (es configura a Settings → Pages de GitHub).
