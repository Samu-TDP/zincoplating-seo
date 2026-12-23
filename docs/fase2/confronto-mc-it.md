# Documento SEO di MC – cosa è già fatto, cosa ho fatto il 21/12, cosa resta

Fonte: documento Word di MC (dicembre 2026), ora in versione Markdown in [SEO_Zincoplating.md](SEO_Zincoplating.md); il Word originale resta nella cronologia git (commit 66583f9), convertito in `mc_seo_strutturato.json`: 59 pagine con URL.
Dettaglio tecnico di ogni intervento: `docs/registro-modifiche.md` (M-01…M-13). Aggiornato il 23/12.

## Cosa contiene il documento di MC

Per ogni pagina (home, azienda, qualità, ambiente, servizi, politica aziendale, trattamenti, articoli, contatti, news, capitolati, privacy/cookie, IT ed EN):

- **Parole chiave** della pagina;
- **Tag title** attuale e proposto (il titolo blu nei risultati di Google);
- **Meta description** proposta o "da mantenere" (il testo grigio sotto il titolo su Google);
- **H1** (il titolo principale della pagina);
- **Modifiche al testo** (coppie "Da → A" e correzioni descritte a parole);
- **Testi alternativi delle immagini** (descrizione di ogni immagine, per Google e per chi usa lettori di schermo);
- **Correzioni tecniche** (link sbagliati, meta description doppia di Avada, categoria "Senza categoria", redirect).

## Stato di ogni indicazione

| Indicazione di MC | Stato | Chi / quando |
|---|---|---|
| Link interni verso `/trattamenti/trattamenti-galvanici/`, `/trattamenti/zinco-nichel-nero/`, `/trattamenti/zinco-lamellare-magni/`, `/chi-siamo/` | **Già fatto prima del documento**: corretti il 13/12 (M-01), sul sito non compaiono più | IT, 13/12 |
| Testo demo di Avada nella meta description di home IT/EN | **Già fatto** il 18/12 (M-03) | IT, 18/12 |
| Categorie/tag demo | **Già fatto** il 15/12 (M-02); "Senza categoria" svuotata il 23/12 (vedi sotto) | IT, 15/12 |
| Certificato SSL segnalato da Ubersuggest | **Già verificato** il 18/12: valido fino al 19/02/2027, falso positivo | IT, 18/12 |
| Tag title proposti (36 pagine) | **Fatto** (M-04) | IT, 21/12 |
| Meta description proposte / da mantenere (52 pagine) | **Fatto** (M-04) | IT, 21/12 |
| "Impostare X come parola chiave principale nel plugin SEO" (9 pagine EN) | **Fatto** (M-04) | IT, 21/12 |
| Meta description duplicata di Avada (52 pagine) | **Attenuato** (M-04): il duplicato ora ha lo stesso testo di Yoast. Per toglierlo del tutto: disattivare le meta di Avada nelle opzioni del tema | IT 21/12; eliminazione: Amministratore |
| Modifiche al testo "Da → A" e correzioni a parole (refusi, punteggiatura, traduzioni EN) | **Fatto** su 36 pagine, 75 correzioni (M-05). Il 23/12 (M-11) allineate le due copie, computer e telefono, dove una correzione era presente in una sola; corretto anche il titolo "Cataforesis" → "Cataphoresis" di /en/services/ (riga 465) | IT, 21/12 e 23/12 |
| H1 proposti | **Fatto** (M-06): un H1 per dispositivo col testo di MC, tolti gli H1 annidati su 39 pagine. Il 23/12 (M-11) riordinati anche H2 e H3 | IT, 21/12 e 23/12 |
| Pulsanti `/get-quote/` e `/work/` in Where We Are | **Fatto** (M-07): puntano a `/en/contact-us/` | IT, 21/12 |
| Testi alternativi delle immagini (≈250) | **Fatto** (M-09 il 22/12, M-10 il 23/12): ogni foto abbinata al testo di MC guardandola; 81 alt nella Libreria, alt proprio per pagina dove MC scrive testi diversi per la stessa foto (22 pagine), alt nel testo di tutti i 12 articoli, 18 titoli dei video. Sul sito restano 10 immagini senza alt, solo nelle due pagine in attesa del cliente. **Non applicabile:** "Testata" e "Banner" sono sfondi CSS, non immagini (MC stesso indica alt vuoto per gli sfondi decorativi) | IT, 22–23/12 |
| "99%" → "99,9%" (zincatura elettrolitica IT/EN); valori tecnici e codice "P06G" di Top Coats EN | **In attesa**: MC stesso chiede conferma del dato tecnico | Cliente → IT |
| Pagine Dove siamo / Where We Are da rifare | **In attesa**: decisione del cliente (pagine demo, problema A3) | Cliente |
| Banner "AZIENDA" → `/zincoplating-chi-siamo/` (34 pagine), doppio spazio "TRATTAMENTI  E", H1 del banner | **Serve Amministratore**: il banner è nel Layout Avada "IT Footer" | Amministratore |
| Redirect 301 (`/azienda/`, `/chi-siamo/`, `/about/`, `/trattamenti-galvanici/`, `/get-quote/`, `/work/`, `/trattamenti/zinco-lamellare-magni/`, `/trattamenti/zinco-nichel-nero/`) | **Serve Amministratore** (plugin Redirection, 403 per l'Editore; ricontrollato il 23/12: il redirect automatico di WordPress non copre questi indirizzi). Gli altri 7 rispondono 404 ma nessuna pagina del sito li collega. `/azienda/` dal 23/12 risponde 200: mostra l'archivio della nuova categoria Azienda (effetto di B5), quindi il pulsante "AZIENDA" del piè di pagina non è più un link rotto | Amministratore |
| Alt del logo | **Fatto** per l'italiano (M-10): il logo prende l'alt dalla Libreria, ora «Logo ufficiale di Zincoplating S.r.l., trattamenti galvanici», su tutte le 68 pagine. Il testo inglese nelle pagine EN richiede il Layout Avada (Amministratore) | IT 23/12; EN: Amministratore |
| "MENÙ" → "MENU", copyright EN | **Serve Amministratore** (Layout Avada di intestazione e piè di pagina, 403 per l'Editore; ricontrollato il 23/12) | Amministratore |
| Privacy Policy (title, meta, correzioni al testo) | **Serve Amministratore**: WordPress permette di modificare la pagina privacy solo all'Amministratore | Amministratore |
| Cookie Policy UE: email "amnistrazione@", testi in inglese, cookie da completare | **Serve Amministratore**: il testo è generato dal plugin Complianz | Amministratore |
| Categoria predefinita "Senza categoria" (4 articoli) | **Fatto** (M-10, dubbio B5): Certificazioni e Fotovoltaico → "Ambiente e sostenibilità", Codice etico e Modello 231 → "Azienda". I vecchi URL vanno con un 301 ai nuovi (redirect automatico di WordPress: l'Amministratore non è servito). Nessun link interno puntava ai vecchi URL. Gli altri 3 articoli, non citati da MC, sono stati spostati da IT (M-13): Supporto tecnico e PPAP → "Qualità", Rivestimento acciaio inox → "trattamenti" | IT, 23/12 |
| "By / Published On" → "Di Zincoplating / Pubblicato il", date in italiano nelle anteprime | **Serve Amministratore**: diciture generate dal tema | Amministratore |
| Testi "CONTACT ZINCOPLATING" e "Mon–Fri" nella pagina Contact Us | **Fatto** (M-08) | IT, 21/12 |
| Etichette del modulo contatti EN ("PROVINCE", "SUBJECT") | **Serve Amministratore**: modulo Avada separato, accesso negato all'Editore | Amministratore |
| Verifiche chieste da MC sugli URL | **Fatte il 21/12**: `/trattamenti-superficiali/` non esiste (404) e nessuna pagina la collega; `/en/galvanising-treatments/` e `/azienda/zincoplating-chi-siamo/` vengono già reindirizzati da WordPress alla pagina giusta; `/cookie-policy/` esiste (vecchia, problema B6); `meta author` è doppio sugli articoli (si toglie dalle opzioni del tema, Amministratore) | IT, 21/12 |
| Meta "da mantenere" di 2 articoli (Zincoplating investe nel futuro, PPAP) | **Da confermare con MC**: il testo indicato come "attuale" non era quello di Yoast ma l'estratto automatico di Avada; ho applicato il testo di MC, la versione precedente è nel backup | MC |
| Carosello Antifriction con la stessa foto ripetuta | **Fatto** (M-09): immagine fissa al posto del carosello, IT ed EN | IT, 22/12 |
| Tag title "facoltativi" (News e Video, Zamak Protection) | **Fatto** (M-09) | IT, 22/12 |
| Parola chiave principale di Contatti (MC indica due alternative) | **Fatto** (M-09): "contatti zincoplating" | IT, 22/12 |
| Alt delle foto del team (Chi siamo / Company) | **Non applicabile**: l'elemento Persona di Avada usa come alt il nome della persona, che è già un alt corretto (dubbio A4) | — |
| Proposta di cambiare l'URL `/en/company/` (dubbio B6) | **Non fatto, serve l'Amministratore** (ricontrollato il 23/12): il redirect automatico di WordPress manderebbe il vecchio URL a /en/company-policy/, la pagina sbagliata; il redirect giusto richiede Redirection. In più /en/company/ è collegata 69 volte da 22 pagine, quasi tutte nel menu e nel piè di pagina (Layout) | Amministratore |
| Pagina "Cookie Policy" separata (dubbio B7) | **Verificato** (23/12): tutte le 67 pagine del sito (scansione del 23/12) collegano /cookie-policy-ue/, nessuna /cookie-policy/. Togliere la vecchia /cookie-policy/ richiede il consenso del cliente | Cliente |
