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

## Modifiche NON fatte (in attesa)

| Proposta | Perché non è stata fatta |
|---|---|
| Togliere dalla pubblicazione `/contatti/dove-siamo/`, `/en/contact-us/where-we-are/`, `/cookie-policy/` | Contenuti del cliente: serve il suo consenso (l'Editore potrebbe farlo tecnicamente) |
| Footer IT/EN, opzioni Avada, impostazioni Yoast, redirect 301 | Servono permessi da Amministratore |
| Rinomina "Senza categoria" e "trattamenti" | Servono i redirect 301 degli archivi (plugin Redirection, Amministratore) |
