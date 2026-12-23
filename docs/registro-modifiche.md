# Registro delle modifiche sul sito

Ogni intervento su www.zincoplating.eu: data, pagina, prima → dopo, verifica, come annullarlo.

## M-01 – 13/12/2026 15:49 – Correzione link interni nelle card dei trattamenti (72 link, 6 pagine)

**Problema (evidenza iniziale):** scansione `scans/2026-12-13_baseline/` → link interni verso pagine 404
(`/trattamenti/trattamenti-galvanici/`, `/zinco-nichel-nero/`, `/zinco-lamellare-magni/`, `/chi-siamo/`, `/azienda/`),
link che attraversano redirect (`/trattamenti/zincatura/`, `/trattamenti/top-coats/`, `href="top"`) e card che
puntano alla pagina sbagliata (es. card "SIGILLATURA" → pagina Zincatura elettrolitica). Le pagine inglesi linkavano
le pagine italiane anche dove la versione inglese esiste.

**Regola usata:** la destinazione di ogni link è quella indicata dal titolo della sua card (es. card "PROTEZIONE PER LA ZAMA"
→ `/trattamenti/protezione-zama/`). Nessun testo visibile modificato (controllato automaticamente dallo script).

**Strumento:** `tools/fix_links.py` via REST API (utente Editore). Backup del contenuto originale:
`scans/2026-12-13_baseline/backup_contenuti/<id>.txt`.

| Pagina (ID) | Link cambiati | Cosa | Revisione prima → dopo |
|---|---|---|---|
| `/` Home (1470) | 8 | Card Trattamenti superficiali (3) → `/trattamenti/trattamenti-superficiali/`; card Top-coat (2) → `/trattamenti/top-coat/`; card Sigillatura (2) → `/trattamenti/sigillatura/`; pulsante "Approfondisci" (storia aziendale) `/azienda/` → `/zincoplating-chi-siamo/` | 3827 → 3879 |
| `/trattamenti/` (9) | 8 | Trattamenti superficiali (2), Top coat (2, prima passavano dalla pagina inglese), Protezione zama, Protezione alluminio, Protezione acciaio inox; colonna `/chi-siamo/` → `/zincoplating-chi-siamo/` | 3650 → 3878 |
| `/servizi-aggiuntivi/` (1497) | 1 | `/chi-siamo/` (404) → `/zincoplating-chi-siamo/` | 3662 → 3880 |
| `/trattamenti/zinco-lamellare/` (1519) | 1 | `href="top"` (relativo, via redirect) → `/trattamenti/top-coat/` | 3672 → 3881 |
| `/en/` English Home (1556) | 18 | Tutte le card → pagine inglesi `/en/treatments/...`; pulsanti Treatments / Quality / Environment → `/en/treatments/`, `/en/quality/`, `/en/environment-and-sustainability/`; pulsante "Discover our history" aveva il link rotto (HTML dentro il campo link) → `/en/company/` | 3736 → 3882 |
| `/en/treatments/` (1564) | 36 | 12 card × 3 link (titolo, immagine, "Learn more") → corrispondenti pagine `/en/treatments/...` e `/en/services/` | 3658 → 3883 |

**Verifica:** nuova scansione `scans/2026-12-13_dopo-fix/`:
- link interni rotti: **71 → 46 occorrenze, 8 → 4 URL** (i 4 rimasti sono nel footer o in pagine demo: richiedono un Amministratore o una decisione del cliente, vedi `problemi-fase1.md`);
- link interni via redirect: **78 → 65 occorrenze, 4 → 1 URL** (resta il link del copyright nel footer);
- le 6 pagine rispondono 200, layout invariato (stesso numero di righe Avada nell'HTML).

**Come annullare:** WordPress → Pagine → apri la pagina → Revisioni → ripristina la revisione "prima" indicata in tabella;
in alternativa ripubblicare il contenuto del file di backup.

## M-02 – 15/12/2026 – Eliminazione categorie e tag demo vuoti (Editore)

**Prima:** controllati tutti gli articoli (16, anche bozze) e le pagine (52): nessuno usa i termini eliminati, nessuno shortcode Avada li richiama.
Backup completo dei termini: `scans/2026-12-15_tassonomie/termini_backup.json`.

| Tassonomia | Eliminati |
|---|---|
| Categorie (7) | architecture (2), buildings (3), construction (4), engineering (5), marketing (6), news (7), uncategorized (8) |
| Tag (5) | construction (9), honored (10), house-building (11), how-to-build (12), marketing-plan (13) |

**Non eliminata:** `treatment` (61): usata da 4 articoli EN in bozza e da `include_category=61` nelle pagine `/en/` e `/en/news-and-video/`.

**Verifica:** restano solo le categorie senza-categoria (7), trattamenti (5), treatment (0) e nessun tag; `/category/architecture/` e `/category/news/` → 404;
home, `/en/`, `/en/news-and-video/`, archivi reali e `category-sitemap.xml` → 200.

**Come annullare:** Articoli → Categorie/Tag → ricreare nome e slug dal file di backup (l'ID sarà nuovo; i termini erano vuoti).

## M-03 – 18/12/2026 13:38 – Testo demo tolto dalla meta description di home IT ed EN (Editore)

**Problema:** nelle opzioni pagina di Avada (SEO → Meta Description) di Home (ID 1470) e English Home (ID 1556) c'era ancora il testo del tema demo
"Build the perfect construction website with Avada…", pubblicato come seconda `description` e come `og:description` (anteprima nelle condivisioni). Segnalato anche da Ubersuggest (2 meta description duplicate).

| Pagina | Prima | Dopo (= descrizione Yoast già presente, nessun testo nuovo) |
|---|---|---|
| `/` (1470) | Build the perfect construction website with Avada… | Esperti in trattamenti superficiali dei metalli. Qualità certificata, resistenza alla corrosione e soluzioni su misura. |
| `/en/` (1556) | Build the perfect construction website with Avada… | Experts in metal surface treatments. Certified quality and custom solutions. |

**Come:** salvataggio dall'editor della pagina con il contenuto inviato identico all'originale (il pulsante "Aggiorna" dell'editor classico avrebbe tolto i tag `<p>`/`<br>`).

**Verifica:**
- contenuto delle pagine identico prima/dopo (confronto carattere per carattere);
- su 69 opzioni Avada per pagina è cambiata solo `meta_description` (`scans/2026-12-18_meta-demo/opzioni_avada_prima.json` / `_dopo.json`);
- sito pubblico: `/` e `/en/` rispondono 200, nessuna traccia del testo demo, `description` e `og:description` ora uguali alla descrizione Yoast.

**Resta (Admin):** le altre ~50 pagine hanno ancora due meta description (Yoast + quella generata da Avada dal contenuto); si risolve disattivando le meta di Avada nelle opzioni del tema.

**Come annullare:** Pagine → Home / English Home → Avada Page Options → SEO → Meta Description → reinserire il testo precedente → Aggiorna.

## M-04 – 21/12/2026 – Tag title, meta description e parola chiave principale di MC su 57 pagine (Editore)

**Fonte:** documento di MC `SEO Zincoplating.docx` (convertito in `docs/fase2/mc_seo_strutturato.json`).

**Cosa:** per ogni pagina del documento, nel box Yoast: "Titolo SEO" = tag title proposto (36 pagine), "Meta description" = proposta o "da mantenere" (52 pagine), "Frase chiave" dove MC la indica esplicitamente (9 pagine EN). Nel campo Avada "Meta Description" ho messo lo stesso testo di Yoast: la seconda meta description generata da Avada (segnalata da MC su 52 pagine) ora è **identica** a quella di Yoast invece di essere un estratto casuale del testo.

**Come:** `tools/apply_seo_fields.py` – salvataggio dal form dell'editor con il contenuto identico all'originale (vedi M-03), backup di tutti i campi in `scans/2026-12-21_fase2-mc/prima_<id>.json`, rilettura e confronto campo per campo dopo ogni salvataggio (si ferma al primo esito anomalo).

**Verifica:** 57/57 esito ok (contenuto identico, nessun campo cambiato oltre a quelli previsti; unica eccezione la Cookie Policy UE, dove WordPress ha aggiunto il campo vuoto `fusion_builder_status` = builder non attivo, come prima). Sul sito pubblico title e meta description di tutte le pagine coincidono con il documento di MC (controllo del 21/12, tutte 200).

**Non fatto:** `/privacy-policy/` (la pagina privacy è modificabile solo dall'Amministratore); "Tag title facoltativo" di News e Video e Zamak Protection (MC li indica come facoltativi).

**Come annullare:** i valori precedenti sono nei file `prima_<id>.json` (campi `yoast_wpseo_title`, `yoast_wpseo_metadesc`, `_fusion[meta_description]`).

## M-05 – 21/12/2026 – Correzioni di testo di MC su 36 pagine (Editore)

**Cosa:** 75 sostituzioni esatte prese dalle sezioni "Modifiche al testo" del documento di MC (refusi, punteggiatura, traduzioni rimaste in italiano nelle pagine EN, nomi corretti: ZINC-NICKEL, CATAPHORESIS, MacDermid, TRIUMPH, Nicola Dicosta, "LEARN MORE", BREMBO duplicato nei capitolati…), più il titolo dell'articolo PPAP ("QUALITA’" → "QUALITÀ"). Elenco completo voce per voce in `tools/apply_text_fixes.py`.

**Come:** sostituzione del testo esatto nel contenuto via REST; se anche una sola voce non veniva trovata la pagina non veniva salvata. Le voci compaiono spesso 2 volte perché Avada ha una copia desktop e una mobile delle stesse sezioni: sono corrette entrambe.

**Verifica:** per ogni pagina il contenuto salvato è uguale all'originale + le sole sostituzioni previste (36/36).

**Non fatto (di proposito):** "99%" → "99,9%" in zincatura elettrolitica IT/EN e i valori tecnici di Top Coats EN (MC chiede di confermarli prima col cliente); testi nell'header/footer (MENÙ, copyright EN, doppio spazio nel banner: Amministratore); privacy policy (Amministratore); cookie policy UE (testo generato da Complianz: si corregge nelle impostazioni del plugin, Amministratore); modulo contatti EN (PROVINCE, SUBJECT…: è un modulo Avada separato, non nel contenuto della pagina); date delle anteprime articoli e diciture "By/Published On" (generate dal tema).

**Incidente:** durante l'esecuzione il disco del PC si è riempito (0 MB liberi): il backup della pagina 3804 non è stato scritto, ma la pagina è stata salvata correttamente (verificata); l'originale è comunque in `prima_3804.json` (M-04). Nessun dato perso.

**Come annullare:** il contenuto originale di ogni pagina è in `scans/2026-12-21_fase2-mc/prima_<id>.json` (campo `content_raw`).

## M-06 – 21/12/2026 – Un H1 per pagina, col testo di MC (Editore)

**Problema:** nelle pagine Avada il titolo principale conteneva un secondo `<h1>` annidato e c'erano 2 copie della testata (una solo desktop, una solo mobile): i crawler contavano 4–5 H1 per pagina. In home, Chi siamo e Company su mobile l'H1 visibile non era il titolo principale.

**Cosa (39 pagine):** tolti i `<h1>` annidati dentro gli elementi Titolo (resta il testo); la testata desktop e la sua copia mobile restano H1 (una sola visibile per dispositivo) e prendono il testo H1 di MC dove indicato (21 pagine); gli altri Titoli di livello 1 diventano livello 2. Gli articoli usano già il titolo dell'articolo come H1 (uguale a quello di MC).

**Come:** `tools/apply_h1.py`; backup in `scans/2026-12-21_fase2-mc/h1_prima_<id>.json`. Pilota su `/qualita/` e home con screenshot desktop/mobile prima e dopo: stile invariato, cambia solo il testo (il titolo più lungo di MC va su due righe).

**Verifica (sito pubblico, 59 pagine del documento):** 0 H1 annidati; H1 di MC presente in tutte. Restano 3 H1 nel codice: copia desktop + copia mobile + "SCOPRI TUTTI I NOSTRI TRATTAMENTI…" del footer (Layout Avada, Amministratore).

**Come annullare:** reinserire `content_raw` dal file `h1_prima_<id>.json`.

## M-07 – 21/12/2026 – Pulsanti demo di Where We Are verso la pagina contatti (Editore)

**Cosa:** in `/en/contact-us/where-we-are/` (1577) i due pulsanti del tema demo puntavano a `/get-quote/` e `/work/` (404); ora puntano a `/en/contact-us/`, come chiede MC. Backup: `scans/2026-12-21_fase2-mc/link_prima_1577.json`. Verifica: contenuto salvato = previsto, 0 link residui. La pagina resta comunque una pagina demo da rifare o togliere (A3, decisione del cliente).

## M-08 – 21/12/2026 – Due correzioni di MC sulla pagina Contact Us (Editore)

**Cosa:** in `/en/contact-us/` (1575) "contact zincplating" → "contact zincoplating" (a video appare in maiuscolo: CONTACT ZINCOPLATING) e "Lun–Ven 9.00–18.00" → "Mon–Fri 9.00–18.00". Erano sfuggite a M-05 perché nel documento di MC sono scritte con maiuscole e trattino diversi da quelli del sito. Backup: `scans/2026-12-21_fase2-mc/contatti_prima_1575.json`. Verifica: contenuto salvato = previsto; sul sito pubblico compaiono i testi nuovi.

**Non fatto:** "PROVINCIA" → "PROVINCE" e "OBJECT" → "SUBJECT" sono etichette del modulo Avada (id 2954): l'Editore riceve "accesso negato" (403) sui moduli, serve l'Amministratore.

## M-09 – 22/12/2026 – Dubbi A1–A6 sul documento di MC (Editore)

**Cosa:** le decisioni prese con il referente IT il 22/12 sui dubbi del gruppo A ([fase2/dubbi-mc.md](fase2/dubbi-mc.md)). Script: `tools/apply_dubbi_a.py`. Backup: `scans/2026-12-22_fase2-dubbiA/`. Verifica: `python tools/apply_dubbi_a.py check` sul sito pubblicato, **35 controlli su 35 OK**.

| # | Cosa | Pagine (id) |
|---|---|---|
| A1 | Frase chiave Yoast "contatti zincoplating". Prima nel campo c'era "Zincoplating Srl \| Come contattarci", un title finito nel campo sbagliato. | /contatti/ (15) |
| A2 | Title "News, Video e Approfondimenti Galvanici \| Zincoplating" (prima "News & Video \| Zincoplating Srl"). Title "Protection Treatments for Zamak \| Zincoplating Srl" (prima "…for Zama…"). | /news-e-video/ (1499), /en/treatments/zamak-protection/ (1585) |
| A3 | Carosello con una sola foto (che mostrava l'inizio della stessa foto accanto) sostituito da un'immagine fissa, nella copia per computer e in quella per cellulare. Stesso bordo, 40 px di margine sotto per lasciare lo spazio di prima. Controllo visivo prima/dopo su computer e cellulare. | /trattamenti/antifriction-coatings/ (1529), /en/treatments/anti-friction-coatings/ (1597) |
| A4 | Nessuna modifica: l'elemento Persona di Avada usa il nome della persona come alt. | — |
| A5 | Alt della Libreria Media su 15 foto (comprese le 3 di A6). Alt proprio, col testo di MC di quella pagina, su 10 schede: home IT 2, home EN 4, /trattamenti/ 2, /en/treatments/ 2. Alt nel testo dell'articolo Certificazioni. | 1470, 1556, 9, 1564, 3849 |
| A6 | Alluminio: alt italiani nella Libreria, alt inglesi propri nel carosello della pagina inglese (3 foto × copia computer/cellulare) e nella scheda 8 di /en/treatments/. Nessuna copia delle foto da caricare. | 1589, 1564 |

**Scoperte utili per il resto della fase 2:**
- Gli elementi Immagine e Carosello di Avada 7.15.5 accettano un alt proprio, che vale al posto di quello della Libreria. Lo stesso file può quindi avere alt diversi su pagine diverse.
- Le foto inserite nel testo di un articolo con l'editor classico hanno l'alt copiato al momento dell'inserimento e non seguono la Libreria. È il caso dell'articolo Certificazioni, ed è l'unica foto di questo tipo tra quelle toccate.

## M-10 – 23/12/2026 – Dubbi B1, B2, B3, B5, tutti gli alt di MC, titoli dei video, logo, 3 correzioni tecniche (Editore)

**Cosa:** le decisioni del 23/12 sui dubbi del gruppo B ([fase2/dubbi-mc.md](fase2/dubbi-mc.md)) e tutti gli alt di MC che mancavano. Script: `tools/apply_dubbi_b.py`. Backup: `scans/2026-12-23_fase2-dubbiB/` (41 file). Ogni foto è stata abbinata al testo di MC **guardandola**, non per posizione.

| Cosa | Dettaglio | Dove |
|---|---|---|
| Alt della Libreria Media | 81 foto: 79 col testo di MC della foto (12 erano vuote) + il logo (2199, 1605 = riga 39). La Libreria vale per copertine, elenchi articoli e ogni immagine senza alt proprio. | Media → Libreria |
| Alt proprio nelle pagine | Dove MC scrive per la stessa foto un testo diverso da quello della Libreria, l'elemento Avada (Immagine o voce del Carosello) ha ora l'alt proprio con il testo di quella pagina (B1, copie IT/EN). | 22 pagine (sotto) |
| B1 | 14 foto con descrizioni contraddittorie: abbinate per contenuto (tabella B1). Due righe di MC erano sbagliate (1203, 1255: descrivono staffe appese che la foto non mostra): usati i testi 61 e 135 della stessa foto. | trattamenti IT/EN, home IT/EN |
| B2 | 6 foto inglesi senza testo di MC: alt tradotto dal testo italiano di MC della stessa foto. 3348/3415 (Qualità, foto 2) tengono l'alt che avevano, già corretto. | /en/treatments/zinc-nickel/, /en/treatments/zinc-flake/ |
| B3 | Copertine degli articoli = testo "Articolo" di MC; nel testo di 11 articoli l'alt della foto inserita = testo di MC (il 12°, Certificazioni, era già fatto in M-09). | home, News, Archivio, 11 articoli |
| B5 | Nuove categorie "Ambiente e sostenibilità" (id 74) e "Azienda" (id 75). Certificazioni e Fotovoltaico → Ambiente e sostenibilità; Codice etico e Modello 231 → Azienda. Filtro degli elenchi articoli di home, News e Archivio da "1,56" a "1,56,74,75", altrimenti i 4 articoli sparivano dagli elenchi. I vecchi URL /senza-categoria/… rispondono 301 verso i nuovi (redirect automatico di WordPress, nessun plugin). | 4 articoli; pagine 1470, 1499, 13 |
| Video | 18 titoli dei video YouTube (attributo `title`, l'equivalente dell'alt per un video) = testi "Video" di MC. | /, /en/, /zincoplating-chi-siamo/, /en/company/, /news-e-video/, /en/news-and-video/ |
| Logo | Logo dell'intestazione e del piè di pagina: alt vuoto → «Logo ufficiale di Zincoplating S.r.l., trattamenti galvanici» (riga 39) dalla Libreria, perché l'elemento del Layout non ha un alt proprio. Vale anche per le pagine inglesi: il testo inglese (riga 113) richiede di modificare il Layout (Amministratore). | tutte le 68 pagine |
| Correzione 1 | Slider di testata con `src="http://Array"` (immagine rotta richiesta a ogni visita): opzione "immagine di riserva" svuotata. Contenuto invariato. | /trattamenti/ (9), /en/treatments/ (1564) |
| Correzione 2 | Mappa con file cancellato (media 2246, 404) tolta. | /contatti/ (×2), /en/contact-us/ (×1) |
| Correzione 3 | Carosello "Montaggio Capitolati" con una sola foto, cancellata (media 2044, 404), tolto. | /capitolati/ (1493), /en/specifications/ (1566) |

**Pagine col contenuto modificato (22):** 7, 15, 1470, 1493, 1495, 1499, 1512, 1514, 1519, 1525, 1530, 1556, 1562, 1564, 1566, 1573, 1575, 1579, 1581, 1587, 1591, 1595.

**Verifica (sito pubblicato, 23/12):**
- `python tools/apply_dubbi_b.py check`: **306 controlli su 306 OK** (alt di ogni foto di ogni pagina, copertine, video, logo, Libreria, categorie, nuovi URL 200, vecchi URL 301, elenchi articoli con gli stessi articoli di prima).
- `python tools/apply_dubbi_a.py check`: OK (M-09 intatto). `python tools/verifica_completa.py`: **215 su 215** (M-01…M-08 intatti).
- Scansione completa del sito (`scans/2026-12-23_crawl/`): immagini senza alt da 194 a **10**, tutte su due pagine in attesa del cliente (/cookie-policy/ vecchia e /en/contact-us/where-we-are/ con le immagini demo di Avada).
- Logo con l'alt di MC su 68 pagine su 68.

**Effetto collaterale di B5 (positivo):** il pulsante "AZIENDA" del banner nel piè di pagina (45 pagine nella scansione del 23/12) punta a /azienda/, che prima rispondeva 404 ed era il gruppo più grande di link rotti. Ora /azienda/ mostra l'archivio della categoria Azienda (Codice etico, Modello 231), risponde 200 e ha il canonical su /category/azienda/. Per questo i link rotti scendono da 123 (22/12) a 79. La destinazione voluta da MC (/zincoplating-chi-siamo/) resta da impostare nel Layout del piè di pagina (Amministratore).

**Come annullare:** alt della Libreria da `media_prima.json` e `media_prima_011345.json` (logo); contenuto delle pagine da `contenuto_prima_<id>.json`; articoli da `articolo_prima_<id>.json`; opzione slider da `opzioni_prima_<id>.json`; B5: rimettere la categoria 1 ai 4 articoli (`articoli_prima.json`), il filtro da `elenco_prima_<id>.json`, poi eliminare le categorie 74 e 75.

## M-11 – 23/12/2026 – Fase 2: titoli, link interni, dati strutturati (Editore)

**Cosa:** struttura dei contenuti su **53 pagine e articoli**. Script: `tools/apply_fase2.py` (`plan`, `apply`, `check`). Backup: `scans/2026-12-23_fase2-struttura/contenuto_prima_*.json`, con il contenuto prima e dopo di ogni pagina.

| Cosa | Dettaglio | Dove |
|---|---|---|
| Copie computer/telefono allineate | Molte pagine contengono ogni testo due volte, una per il computer e una per il telefono, e le due copie non erano uguali. Google legge quella per il telefono. Ora coincidono. | 1493, 1514, 1525, 1527, 1566, 1571, 1591, 2378, 2382, 2384, 2554, 2602, 7, 9, 15 |
| Refusi rimasti | "Post-Tattamenti" nell'H1 di Sigillatura; "Cataforesis" nel titolo di /en/services/ (riga 465 di MC, prima corretta solo nell'elenco); "ISO 9001e e"; "coefficente"; "protezione aziendale" → "ambientale" e "corporate protection" → "environmental protection" nelle pagine Ambiente IT/EN; frase troncata nella copia per telefono di Protezione acciaio inox | 1527, 1571, 7, 2554, 2602, 2384 |
| Titoli H2/H3 | I paragrafi introduttivi non sono più H2 e "APPROFONDISCI"/"LEARN MORE" non sono più titoli. I sottotitoli scritti solo in grassetto sono diventati H2. Tolti gli H2 vuoti e i titoli uno dentro l'altro. Le schede di /trattamenti/ sono passate da H3 a H2. L'aspetto è rimasto uguale. | pagine servizi, trattamenti, contatti; 6 articoli |
| Link interni | 166 link (contando le due copie) in 44 pagine, su parole già presenti nel testo: nessuna frase aggiunta. IT → IT ed EN → EN. Le destinazioni rispondono 200 senza redirect. Colore del testo, sottolineati. | tabella `LINKS` nello script |
| Link sbagliati corretti | Riquadro COMPANY di /en/services/ (puntava a sé stesso) → /en/company/; 3 schede con link `#` che non portavano da nessuna parte: "TOP COAT" in home e in /trattamenti/, "ZINC-NICKEL" in /en/ | 1571, 1470, 9, 1556 |
| Nome dei riquadri cliccabili | Riquadri e schede interamente cliccabili hanno ora un nome (`aria-label`): prima Google e i lettori di schermo trovavano un link senza testo | home, trattamenti, servizi IT/EN |
| Dati strutturati | `Service` su 22 pagine trattamento e 2 pagine servizi; elenco dei servizi (`OfferCatalog`) su /trattamenti/ e /en/treatments/; indirizzo, telefono, fax, email e partita IVA su /contatti/ e /en/contact-us/. Tutti agganciati all'azienda già descritta da Yoast (`#organization`). **Nessuna ISO nel markup:** mancano i certificati del cliente. | 28 pagine |
| Sfondo cancellato | Tolto lo sfondo `45A5111_sfondo-chiaro_Stabilimento` (404) | home IT/EN |

**Verifica (sito pubblicato):**
- `python tools/apply_fase2.py check`: **832 controlli su 832**. `plan` dopo il salvataggio: 0 pagine da cambiare.
- Schermate prima/dopo di 10 pagine su computer e telefono: da qui sono emersi due difetti di aspetto (un titolo diventato grigio, "LEARN MORE" spostato di pochi pixel), corretti subito.
- `python tools/valida_schema.py scans/2026-12-23_fase2-struttura`: **60 pagine su 60** senza problemi, 28 con i dati aggiunti oggi (tipi e proprietà confrontati con il vocabolario ufficiale di schema.org). Sul validatore online le 28 pagine danno 0 avvisi e 1 solo errore, dovuto all'etichetta `hentry` che il tema mette su ogni pagina del sito.

**Come annullare:** contenuto "prima" dai file `contenuto_prima_*.json`; se una pagina compare in più file, vale il più vecchio.

## M-12 – 23/12/2026 – Fase 2: peso delle immagini, sfondo inglese, immagini per i social (Editore)

**Cosa:** script `tools/apply_immagini.py`. Backup e corrispondenze vecchia → nuova foto: `scans/2026-12-23_fase2-immagini/`. Gli originali restano nella Libreria Media.

| Cosa | Dettaglio | Dove |
|---|---|---|
| 17 foto alleggerite | 12 foto a 768×576 (sul telefono sono mostrate a circa 350 px), la foto della sabbiatura da JPG a WebP, 4 loghi dei partner da JPG a WebP. Stesso alt e stesso titolo. Il nome è quello vecchio + `-web`. | 17 pagine; Media → Libreria, dicembre 2026 |
| Sfondo del piè di pagina inglese (telefono) | Il file `2024/09/Striscia-banner_piede_bluette.jpg` era stato cancellato: 404 su 22 pagine inglesi e riquadro grigio. Il blocco è nel Layout (Amministratore), ma il file è stato **ricaricato allo stesso indirizzo** con la stessa foto del piè di pagina italiano (26 KB). **Non va eliminato**: è scritto nel titolo del file. | media 4125 |
| Immagine per i social | Archivio articoli, Politica aziendale e Company policy dichiaravano un logo demo di Avada inesistente: ora usano il logo aziendale, dal campo "immagine social" di Avada e Yoast. /en/specifications/ ha la stessa copertina di /capitolati/. | 13, 3800, 3804, 1566 |
| Copertina di /trattamenti/ | Era la copia inglese della foto, con descrizione inglese: ora è quella italiana | 9 |

**Risultato, a parità di pagina e per le sole foto sostituite:** telefono da 2253 a 1499 KB (**−33%**), computer da 1362 a 1030 KB (**−24%**). Dettaglio pagina per pagina: `peso_foto_prima_dopo.csv`.

**Provato e annullato:**
- `Trattamento-superficiale-4.0`: a 600 px, la misura usata, la versione nuova pesava di più (54 KB contro 41). Rimessa quella di prima.
- Logo come copertina di Archivio e Politica aziendale: queste due pagine mostrano la copertina in grande. Tolta dopo pochi minuti e sostituita con il campo social, che nella pagina non si vede.

**Non toccati:** gli sfondi di testata 1920×500 sono già ottimizzati (ricomprimerli farebbe risparmiare il 3–5%). Logo dell'intestazione e striscia blu italiana sono nel Layout (Amministratore).

**Verifica:** `python tools/apply_immagini.py check`: **292 controlli su 292**. Tutti i 748 file citati nelle pagine pubblicate rispondono 200, tranne gli elementi demo di Avada nelle pagine demo e nelle due cookie policy.

**Come annullare:** `prima` e `copertina` dai file `contenuto_prima_*.json`.

## M-13 – 23/12/2026 – Gli ultimi 3 articoli fuori da "Senza categoria" (Editore)

**Cosa:** MC aveva indicato la categoria per 4 articoli su 7 (M-10, B5). Per gli altri 3 l'ha decisa IT, su incarico del referente IT del 23/12, leggendo il contenuto. Script: `tools/apply_dubbi_b.py cats`.

| Articolo (ID) | Perché questa categoria | Vecchio indirizzo → nuovo |
|---|---|---|
| Supporto tecnico (3858) | Parla di affiancamento al cliente in progettazione e di controllo del risultato → **Qualità** (nuova, id 76) | `/senza-categoria/supporto-tecnico-importanza-in-fase-progettuale/` → `/qualita/supporto-tecnico-importanza-in-fase-progettuale/` |
| Documentazione PPAP (3830) | Il PPAP è una procedura di qualità; il titolo inizia con "QUALITÀ" → **Qualità** | `/senza-categoria/qualita-documentazione-ppap-approccio-alla-metodologia/` → `/qualita/qualita-documentazione-ppap-approccio-alla-metodologia/` |
| Rivestimento acciaio inox (3841) | Descrive un trattamento, il Magni 504 → **trattamenti** (già esistente, id 56) | `/senza-categoria/rivestimento-acciaio-inox/` → `/trattamenti/rivestimento-acciaio-inox/` |

**Che cosa è stato aggiornato insieme agli articoli:**
- **Redirect:** i 3 vecchi indirizzi rispondono 301 verso i nuovi (automatico di WordPress).
- **Link interni:** 6 link su 3 pagine (2384, 1497, 1495) puntano ora direttamente ai nuovi indirizzi.
- **Elenchi articoli** di home, News e Archivio (1470, 1499, 13): filtro esteso alla categoria Qualità ("1,56,74,75,76"), altrimenti 2 articoli sarebbero spariti.
- **Indirizzo dichiarato a Google** (`canonical` e `og:url`): dopo il cambio di categoria Yoast continuava a dichiarare quello vecchio. Gli articoli sono stati salvati una seconda volta senza cambiare il testo e ora è giusto. Lo script lo fa da solo e lo controlla.

"Senza categoria" ora è vuota e non compare più nella sitemap. Non va eliminata: è la categoria predefinita di WordPress.

**Verifica (sito pubblicato, dopo lo spostamento):** `apply_dubbi_b.py check` **323 su 323**; `apply_fase2.py check` 832 su 832; `apply_immagini.py check` 292 su 292; `verifica_completa.py` 215 su 215; `apply_dubbi_a.py check` OK; `valida_schema.py` 60 pagine su 60. Scansione rifatta (69 pagine, 6189 link): 0 link a `/senza-categoria/`, nessun nuovo link rotto o redirect. Schermate dei 3 articoli e dell'Archivio: aspetto invariato, l'elenco mostra "Categories: Qualità".

**Come annullare:** rimettere le categorie da `articoli_prima_123657.json`, i filtri da `elenco_prima_<id>_<ora>.json` e i link da `link_prima_<id>.json` (`scans/2026-12-23_fase2-dubbiB/`), poi salvare di nuovo i 3 articoli ed eliminare la categoria 76.

## Modifiche NON fatte (in attesa)

| Proposta | Perché non è stata fatta |
|---|---|
| Alt inglese del logo nelle pagine EN (riga 113) | Il logo è nel Layout Avada dell'intestazione e del piè di pagina: serve l'Amministratore. Oggi le pagine EN mostrano l'alt italiano della Libreria (M-10). |
| Alt delle "Testate" e del "Banner" del piè di pagina | Non applicabile: sono sfondi CSS dello slider e del contenitore, non immagini; MC stesso indica alt vuoto per gli sfondi decorativi. |
| Togliere dalla pubblicazione `/contatti/dove-siamo/`, `/en/contact-us/where-we-are/`, `/cookie-policy/` | Contenuti del cliente: serve il suo consenso (l'Editore potrebbe farlo tecnicamente) |
| Footer IT/EN, opzioni Avada, impostazioni Yoast, redirect 301 | Servono permessi da Amministratore |
| Rinomina della categoria "trattamenti" | I 7 articoli di "Senza categoria" sono stati spostati (M-10 e M-13), quindi lì non serve più rinominare nulla. Per "trattamenti" MC non chiede cambi. Rinominare una categoria cambia anche l'archivio /category/…/, che WordPress non reindirizza da solo: servirebbe il plugin Redirection (Amministratore). |
| B6: URL /en/company/ | Il redirect automatico di WordPress manderebbe il vecchio URL a /en/company-policy/ (pagina sbagliata); il redirect giusto richiede Redirection (Amministratore). |
| B7: pagina vecchia /cookie-policy/ | Toglierla richiede il consenso del cliente. I link all'informativa puntano già tutti a /cookie-policy-ue/ (scansione del 23/12: 67 pagine su 67, 0 link alla vecchia). |
| `hasCertification` (ISO 9001, ISO 14001, AIA) nei dati strutturati | Mancano i certificati: servono norma, numero, ente e scadenza (cliente). |
| Orari di apertura nei dati strutturati | Il sito riporta orari diversi (/contatti/ 8.00–18.00 da computer e 9.00–18.00 da telefono; EN 9.00–18.00): deve confermarli il cliente. |
| `NewsArticle` doppio e etichetta `hentry` | Li scrive Avada: opzioni del tema e Layout rispondono 403 all'Editore (provato il 23/12). Amministratore. |
| Logo dell'intestazione e striscia blu italiana più leggeri | Sono nel Layout Avada: Amministratore. |
