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

## Modifiche NON fatte (in attesa)

| Proposta | Perché non è stata fatta |
|---|---|
| Testi alternativi delle immagini proposti da MC (tranne quelli di M-09) | In 42 pagine su 53 il numero di proposte non corrisponde alle immagini; spesso in ordine diverso dal sito; 11 immagini sono usate sia in pagine IT sia EN (un solo alt nella libreria media). Abbinamento da confermare con MC: `docs/fase2/alt-abbinamento.md` |
| Togliere dalla pubblicazione `/contatti/dove-siamo/`, `/en/contact-us/where-we-are/`, `/cookie-policy/` | Contenuti del cliente: serve il suo consenso (l'Editore potrebbe farlo tecnicamente) |
| Footer IT/EN, opzioni Avada, impostazioni Yoast, redirect 301 | Servono permessi da Amministratore |
| Rinomina "Senza categoria" e "trattamenti" | Servono i redirect 301 degli archivi (plugin Redirection, Amministratore) |
