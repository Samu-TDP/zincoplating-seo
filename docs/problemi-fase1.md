# Fase 1 – Elenco prioritario dei problemi (audit tecnico SEO)

Sito: https://www.zincoplating.eu/ · Rilevazioni del 12–13/12/2026 · Dati: `scans/2026-12-13_baseline/` (prima) e
`scans/2026-12-13_dopo-fix/` (dopo le correzioni).

Priorità (manuale, cap. 7.6): **P1** impedisce misura/indicizzazione o danneggia l'azienda · **P2** spreca il lavoro di
Google o danneggia l'utente · **P3** peggiora prestazioni o comprensione · **P4** rifiniture.
Chi: **IT** = possiamo farlo noi con l'utente Editore · **ADMIN** = serve un Amministratore WordPress ·
**CLIENTE** = serve una decisione o un accesso del cliente · **MC** = marketing/testi.

## Cosa funziona già (nessun intervento)

- HTTPS attivo; `http://`, senza `www` e `/index.php` arrivano a `https://www.zincoplating.eu/` con **un solo 301**.
- `robots.txt` non blocca nulla; sitemap Yoast presente (`/sitemap_index.xml`, 71 URL); un solo plugin SEO (Yoast).
- Tutte le 66 pagine HTML rispondono 200, hanno canonical corretto e sono indicizzabili.
- Server veloce (TTFB mediano ~75 ms), HTML e file statici compressi (gzip) con cache di 1 anno.
- Immagini già in WebP, la maggior parte con caricamento differito (lazy).

## Elenco

| ID | P | Problema | URL / evidenza | Intervento | Chi | Stato |
|---|---|---|---|---|---|---|
| A1 | P1 | **Google Analytics 4 assente** | Nessun codice Google nell'HTML (né diretto né gestito da Complianz) | Creare proprietà GA4 del cliente; inserirla tramite Complianz (categoria "statistiche", consenso GDPR) o Site Kit; verificare con Tempo reale | CLIENTE + ADMIN | Aperto – manca accesso |
| A2 | P1 | **Search Console: proprietà non verificabile da noi** | Nessun meta di verifica; possibile verifica DNS | Chiedere se esiste; se no proprietà Dominio con record TXT su Aruba; inviare `sitemap_index.xml`; registrare la baseline (clic, impressioni, query) | CLIENTE | Aperto – manca accesso |
| A3 | P1 | **Pagine demo di Avada pubblicate e indicizzate** con dati falsi (uffici Londra/New York/Singapore, `info@your-domain.com`, Lorem ipsum, team finto, form "Get free quote" demo, immagini mancanti, errore Google Maps "API not activated"; segnalate anche da MC il 14/12) | `/contatti/dove-siamo/`, `/en/contact-us/where-we-are/` (in sitemap, non linkate da nessuna pagina) | Togliere dalla pubblicazione (bozza) + redirect 301 verso `/contatti/` e `/en/contact-us/` | CLIENTE (ok) → IT; 301: ADMIN | Proposto |
| A4 | P1 | **Dominio dell'agenzia scaduto** linkato su ogni pagina | `comunic-action.it` non esiste (DNS). Footer "Sviluppato da…" su 64 pagine; **la Privacy Policy rimanda alla cookie policy su quel dominio** | Rimuovere/aggiornare il link nel footer IT/EN; nella Privacy Policy puntare a `/cookie-policy-ue/`. Rischio: chiunque può ricomprare il dominio | ADMIN (+ CLIENTE: chi gestisce il sito?) | Aperto |
| B1 | P2 | **Link interni rotti o sbagliati nelle card dei trattamenti** | 72 link in 6 pagine (home IT/EN, /trattamenti/, /en/treatments/, /servizi-aggiuntivi/, /trattamenti/zinco-lamellare/) | Ogni link puntato alla pagina indicata dalla card; pagine EN verso pagine EN | IT | ✅ **Risolto e verificato** (registro M-01) |
| B2 | P2 | Link "AZIENDA / APPROFONDISCI" del footer verso pagina inesistente | `/azienda/` → 404 su 42 pagine (Layout Section "IT Footer", id 1733) | Cambiare link in `/zincoplating-chi-siamo/`; aggiungere 301 `/azienda/` → `/zincoplating-chi-siamo/` (Redirection) | ADMIN | **Attenuato il 23/12** (effetto di M-10, B5): /azienda/ ora mostra l'archivio della categoria Azienda (200, canonical /category/azienda/), quindi il link non è più rotto; il cambio di destinazione resta ADMIN |
| B3 | P2 | **Due meta description per pagina** (Yoast + Avada) | 53 pagine su 66; nella home la seconda è il testo demo "Build the perfect construction website with Avada…", ripetuto anche in `og:description` | Disattivare l'output SEO/Open Graph di Avada (Avada → Options, sezioni SEO / Advanced → Theme Features) e lasciare solo Yoast; verificare il sorgente dopo. **Fatto il 18/12 (M-03):** testo demo tolto da home e `/en/`. **21/12 (M-04):** su 57 pagine il campo Avada = descrizione Yoast (testo di MC), quindi le due meta sono identiche | ADMIN (eliminazione del duplicato) | Attenuato su 57 pagine; eliminazione aperta |
| B4 | P2 | **H1 multipli** | 63 pagine su 66 hanno 2–3 H1: il titolo della pagina è ripetuto (barra titolo + contenuto) e il box del footer "SCOPRI TUTTI I NOSTRI TRATTAMENTI…" è un H1 su ogni pagina | Footer: trasformare il titolo in H2/paragrafo (ADMIN). Corpo pagina: un solo H1, poi H2/H3 – insieme ai testi MC in fase 2 (IT) | ADMIN + IT/MC (fase 2) | Corpo pagina fatto il 21/12 (M-06): 0 H1 annidati, una testata H1 per dispositivo col testo di MC; footer aperto (ADMIN) |
| B5 | P2 | **Sitemap con URL tecnici di Avada** | 8 URL `/element_category/…`, `/fusion_tb_category/…` (redirect 301 alla home) + sitemap `slide-page` e `author` | Yoast → Impostazioni: escludere dai risultati le tassonomie Avada e gli archivi autore | ADMIN | Aperto. **Ricontrollato il 23/12:** i termini `element_category` e `fusion_tb_category` non sono modificabili dall'Editore ("Non hai i permessi"); la sitemap `slide-page` è vuota (0 URL); l'opzione Yoast sull'archivio autore non compare nel profilo dell'Editore |
| B6 | P2 | Vecchia cookie policy pubblicata | `/cookie-policy/`: testo standard WordPress che cita il dominio di staging `0002.cp-promotion.it` e contiene link demo (`/about/`, ThemeFusion); duplicato di `/cookie-policy-ue/` (Complianz) | Togliere dalla pubblicazione + 301 → `/cookie-policy-ue/` | CLIENTE (ok) → IT; 301: ADMIN | Proposto |
| B7 | P2 | Pagine News duplicano la home | `/news-e-video/` e `/en/news-and-video/` hanno stesso title, description e H1 della home | Title/description/H1 propri (testi MC) | MC → IT (fase 2) | Description fatta il 21/12 (M-04); title "facoltativo" da confermare con MC |
| C1 | P3 | **Categorie e tag incoerenti** | 8 categorie e 5 tag demo vuoti (Architecture, Buildings, Construction, Engineering, Marketing, News, Uncategorized, treatment; Construction, Honored, House Building, How to Build, Marketing Plan); 7 articoli aziendali in "Senza categoria" (URL `/senza-categoria/...`); categoria "trattamenti" (5 articoli) con URL `/trattamenti/...` che si confondono con le pagine servizio | Vedi proposta di riordino sotto | IT (passo 1); ADMIN (passi 2–3, redirect archivi) | Passo 1 fatto il 15/12. **23/12 (M-10, dubbio B5 di MC):** 4 articoli spostati in "Ambiente e sostenibilità" e "Azienda", 301 automatici verificati; gli ultimi 3 spostati lo stesso giorno in "Qualità" e "trattamenti" (M-13): "Senza categoria" è vuota. Resta il passo 3, facoltativo |
| C2 | P3 | Pagine inglesi dichiarate in italiano, senza `hreflang` | `lang="it-IT"` su tutte le pagine `/en/`; nessun collegamento IT↔EN per Google | Valutare plugin multilingua gratuito (es. Polylang) o `hreflang` manuale: è sviluppo aggiuntivo (nota 3 del contratto) → da concordare | Responsabili JEToP + CLIENTE | Da valutare |
| C3 | P3 | LCP lento su mobile (tema pesante) | Lighthouse 14/12: LCP mobile 3,6–4,9 s su 5 pagine (obiettivo 2,5 s), desktop 1,1–1,4 s; l'elemento LCP è testo e l'85–88% è "render delay" (CSS Avada 115 KB compresso bloccante, 110–140 KB di JS e 75–100 KB di CSS inutilizzati) – `scans/2026-12-14_lighthouse/` | Opzioni prestazioni di Avada (CSS critico, CSS/JS differiti), una alla volta, ripetendo i 30 test | ADMIN | Misurato, fix in attesa |
| C4 | P3 | Archivi autore indicizzati e utenti esposti | `/author/zincoplating/` indicizzato; `/wp-json/wp/v2/users` pubblico mostra il nome utente usato per il login | Yoast: disattivare archivi autore; limitare l'endpoint utenti (sicurezza) | ADMIN | Aperto (ricontrollato il 23/12: l'opzione Yoast non compare nel profilo dell'Editore) |
| C5 | P3 | Immagini senza testo alternativo | 185 occorrenze senza `alt`, 117 con `alt` vuoto (su 547) – `pagine.csv` | Alt descrittivi sulle immagini informative | IT (fase 2) | ✅ **Fatto il 22–23/12** (M-09, M-10): da 302 a **10**, tutte su /cookie-policy/ e /en/contact-us/where-we-are/ (in attesa del cliente, A3/B6). Logo compreso, tramite la Libreria |
| C6 | P3 | Immagine con indirizzo non valido | `src="http://Array"` su `/trattamenti/` e `/en/treatments/` (elemento del layout, non del contenuto) | Correggere l'opzione | IT | ✅ **Fatto il 23/12** (M-10). Ricontrollando si è visto che non era il layout ma l'opzione "immagine di riserva" dello slider nella pagina stessa (valore "Array"), modificabile dall'Editore |
| C7 | P3 | Moduli newsletter esterni pesanti | 2 moduli `spg-fidelizer.it` (iframe) nella parte finale di ogni pagina: ~1,1 MB su ~1,8 MB per pagina (jQuery, Bootstrap, datepicker, Google reCAPTCHA); reCAPTCHA caricato prima del consenso cookie | Caricarli solo quando servono o tenerne uno; segnalare al cliente il tema consenso | CLIENTE + ADMIN | Aperto |
| C8 | P3 | Immagini cancellate ancora richiamate (trovato il 23/12) | Mappa `mappa1` (media 2246, file 404) su `/contatti/` e `/en/contact-us/`; carosello "Montaggio Capitolati" con l'unica foto cancellata (media 2044) su `/capitolati/` e `/en/specifications/` | Togliere gli elementi vuoti | IT | ✅ **Fatto il 23/12** (M-10) |
| C9 | P3 | Sfondi cancellati ancora richiamati (trovato il 23/12) | `45A5111_sfondo-chiaro_Stabilimento` in home IT/EN; `Striscia-banner_piede_bluette.jpg` nel piè di pagina inglese da telefono (22 pagine) | Togliere il primo; ricaricare il secondo allo stesso indirizzo | IT | ✅ **Fatto il 23/12** (M-11, M-12) |
| C10 | P3 | Immagine per i social inesistente (trovato il 23/12) | `avada-construction.svg` in `og:image` su `/archivio-articoli/`, `/politica-aziendale/`, `/en/company-policy/`, `/en/specifications/` | Impostare un'immagine vera | IT | ✅ **Fatto il 23/12** (M-12) |
| C11 | P3 | Dati strutturati doppi del tema (verificato il 23/12) | Avada aggiunge un `NewsArticle` su articoli ed elenchi, in più rispetto all'`Article` di Yoast, e l'etichetta `hentry` su ogni pagina | Disattivare i "rich snippets" nelle opzioni di Avada | ADMIN (403 per l'Editore) | Aperto |
| D1 | — | Core Web Vitals | **Misurati il 14/12**: Lighthouse 12.8.2 locale, 5 pagine × mobile/desktop × 3 test (mediana). API PageSpeed ancora 429: dati di campo non disponibili | Dati di campo dal report Core Web Vitals di Search Console | IT | Fatto (campo: rinviato) |
| E1 | P4 | `robots.txt` senza riga Sitemap | file fisico con solo `allow: /` | Aggiungere `Sitemap: https://www.zincoplating.eu/sitemap_index.xml` | ADMIN/hosting | Aperto |
| E2 | P4 | Link del copyright al dominio senza www | `https://zincoplating.eu/` → 301 su 64 pagine (footer) | Puntare a `https://www.zincoplating.eu/` | ADMIN | Aperto |
| E3 | P4 | Title lunghi / duplicati | 12 title > 60 caratteri; home e `/news-e-video/` identici | Riscrittura con le keyword (MC) | MC → IT | Fase 2 |
| E4 | P4 | Contenuti residui non pubblici | 5 pagine in bozza (tra cui "Work" demo), 4 articoli EN in bozza, Layout Section "Construction Footer" demo | Pulizia dopo conferma del cliente | CLIENTE → IT/ADMIN | Proposto |
| E5 | P4 | Logo e striscia blu non ottimizzati | Logo JPG/PNG 800 px anche dove è mostrato più piccolo, PNG non differito; `Striscia-BLU-definitiva_1920x350pxl.jpg` non in WebP (Lighthouse: 50–100 KB risparmiabili per pagina) | Versioni WebP alle dimensioni mostrate | ADMIN (header) / IT | **In parte fatto il 23/12** (M-12): alleggerite 17 immagini del contenuto. Logo dell'intestazione e striscia blu sono nel Layout: ADMIN |

Nota: i 4 profili LinkedIn della pagina Chi siamo risultano "999" alla scansione perché LinkedIn blocca i programmi automatici: **non sono link rotti**.

## Proposta di riordino tassonomie (C1) – da approvare

Verificato il 13/12: con i permalink attuali, se un articolo cambia categoria WordPress reindirizza da solo (301) il vecchio indirizzo
a quello nuovo (test: `/categoria-inesistente/il-codice-etico-di-zincoplating/` → 301 → URL corretto). Quindi spostare gli articoli non rompe i link.

1. ~~Eliminare le categorie e i tag demo vuoti~~ **Fatto il 15/12** (vedi registro M-02): 7 categorie + 5 tag; "treatment" tenuta.
2. **Superato il 23/12 (M-10, M-13):** i 7 articoli sono stati divisi in "Ambiente e sostenibilità", "Azienda", "Qualità" e "trattamenti". Proposta originale: **"Senza categoria" → "News"** (slug `news`): i 7 articoli aziendali (codice etico, PPAP, fotovoltaico, rivestimento inox, certificazioni ambiente, modello 231, supporto tecnico) passano a `/news/...` (301 automatici).
3. **Categoria "trattamenti" → "Approfondimenti"** (slug `approfondimenti`): i 5 articoli tecnici non si confondono più con le pagine servizio `/trattamenti/...`.
4. Categoria "treatment": **tenuta**, usata da 4 bozze EN e dai blocchi articoli di `/en/` e `/en/news-and-video/` (`include_category=61`).
5. Dopo l'intervento: aggiornare i link interni agli articoli, rifare la scansione, aggiungere 301 per gli archivi `/category/senza-categoria/` e `/category/trattamenti/` (ADMIN).

## Da condividere con MC

- **Pagine servizio** che riceveranno i testi: `/trattamenti/` e le 11 sottopagine (trattamenti-superficiali, zincatura-elettrolitica, zinco-nichel, zinco-lamellare, top-coat, sigillatura, protezione-zama, protezione-alluminio, protezione-acciaio-inox, antifriction-coatings, sabbiatura-deidrogenazione), `/servizi-aggiuntivi/`, `/qualita/`, `/zincoplating-chi-siamo/`, `/ambiente-e-sostenibilita/`, home. Esiste una versione EN di ciascuna: decidere se i testi riguardano anche l'inglese.
- **H1:** il tema stampa già il titolo della pagina come H1 nella barra del titolo; nel testo va previsto **un solo H1**, poi H2 per le sezioni e H3 per le sottosezioni.
- **Title e description:** 12 title superano i 60 caratteri; home e `/news-e-video/` hanno title e description identici; mancano description per gli archivi categoria e per `/cookie-policy-ue/`.
- **Query reali di Search Console:** non ancora disponibili (manca l'accesso, A2). Appena arrivano, le esportiamo per la scelta delle keyword.
- **Mercato da monitorare** su Ubersuggest (Italia/italiano? anche estero per le pagine EN?) e 10–30 keyword: da concordare.
