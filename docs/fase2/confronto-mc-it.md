# Documento SEO di MC – cosa è già fatto, cosa ho fatto il 21/12, cosa resta

Fonte: documento Word di MC (dicembre 2026), ora in versione Markdown in [SEO_Zincoplating.md](SEO_Zincoplating.md); il Word originale resta nella cronologia git (commit 66583f9), convertito in `mc_seo_strutturato.json`: 59 pagine con URL.
Dettaglio tecnico di ogni intervento: `docs/registro-modifiche.md` (M-01…M-07).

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
| Categorie/tag demo | **Già fatto** il 15/12 (M-02); resta "Senza categoria" (vedi sotto) | IT, 15/12 |
| Certificato SSL segnalato da Ubersuggest | **Già verificato** il 18/12: valido fino al 19/02/2027, falso positivo | IT, 18/12 |
| Tag title proposti (36 pagine) | **Fatto** (M-04) | IT, 21/12 |
| Meta description proposte / da mantenere (52 pagine) | **Fatto** (M-04) | IT, 21/12 |
| "Impostare X come parola chiave principale nel plugin SEO" (9 pagine EN) | **Fatto** (M-04) | IT, 21/12 |
| Meta description duplicata di Avada (52 pagine) | **Attenuato** (M-04): il duplicato ora ha lo stesso testo di Yoast. Per toglierlo del tutto: disattivare le meta di Avada nelle opzioni del tema | IT 21/12; eliminazione: Amministratore |
| Modifiche al testo "Da → A" e correzioni a parole (refusi, punteggiatura, traduzioni EN) | **Fatto** su 36 pagine, 75 correzioni (M-05) | IT, 21/12 |
| H1 proposti | **Fatto** (M-06): un H1 per dispositivo col testo di MC, tolti gli H1 annidati su 39 pagine | IT, 21/12 |
| Pulsanti `/get-quote/` e `/work/` in Where We Are | **Fatto** (M-07): puntano a `/en/contact-us/` | IT, 21/12 |
| Testi alternativi delle immagini (≈250) | **In parte fatto** (M-09, 22/12: 15 foto dei dubbi A5/A6). Il resto è **da abbinare con MC**: in 42 pagine su 53 il numero di proposte non corrisponde alle immagini presenti, nell'ordine diverso da quello del sito, e la grande immagine in alto ("Testata") è uno sfondo dello slider Avada, che non ha alt. Solo 11 immagini (soprattutto loghi dei partner) sono usate sia in pagine IT sia EN. Tabella pronta: `alt-abbinamento.md`; dubbi aperti (foto in conflitto, decisioni) in [dubbi-mc.md](dubbi-mc.md) | MC conferma → IT |
| "99%" → "99,9%" (zincatura elettrolitica IT/EN); valori tecnici e codice "P06G" di Top Coats EN | **In attesa**: MC stesso chiede conferma del dato tecnico | Cliente → IT |
| Pagine Dove siamo / Where We Are da rifare | **In attesa**: decisione del cliente (pagine demo, problema A3) | Cliente |
| Banner "AZIENDA" → `/zincoplating-chi-siamo/` (34 pagine), doppio spazio "TRATTAMENTI  E", H1 del banner | **Serve Amministratore**: il banner è nel Layout Avada "IT Footer" | Amministratore |
| Redirect 301 (`/azienda/`, `/chi-siamo/`, `/about/`, `/trattamenti-galvanici/`, `/get-quote/`, `/work/`, `/trattamenti/zinco-lamellare-magni/`, `/trattamenti/zinco-nichel-nero/`) | **Serve Amministratore** (plugin Redirection) | Amministratore |
| "MENÙ" → "MENU", copyright EN, alt del logo | **Serve Amministratore** (header/footer del tema) | Amministratore |
| Privacy Policy (title, meta, correzioni al testo) | **Serve Amministratore**: WordPress permette di modificare la pagina privacy solo all'Amministratore | Amministratore |
| Cookie Policy UE: email "amnistrazione@", testi in inglese, cookie da completare | **Serve Amministratore**: il testo è generato dal plugin Complianz | Amministratore |
| Categoria predefinita "Senza categoria" | **Serve Amministratore** (rinomina con redirect degli URL `/senza-categoria/...`) | Amministratore |
| "By / Published On" → "Di Zincoplating / Pubblicato il", date in italiano nelle anteprime | **Serve Amministratore**: diciture generate dal tema | Amministratore |
| Testi "CONTACT ZINCOPLATING" e "Mon–Fri" nella pagina Contact Us | **Fatto** (M-08) | IT, 21/12 |
| Etichette del modulo contatti EN ("PROVINCE", "SUBJECT") | **Serve Amministratore**: modulo Avada separato, accesso negato all'Editore | Amministratore |
| Verifiche chieste da MC sugli URL | **Fatte il 21/12**: `/trattamenti-superficiali/` non esiste (404) e nessuna pagina la collega; `/en/galvanising-treatments/` e `/azienda/zincoplating-chi-siamo/` vengono già reindirizzati da WordPress alla pagina giusta; `/cookie-policy/` esiste (vecchia, problema B6); `meta author` è doppio sugli articoli (si toglie dalle opzioni del tema, Amministratore) | IT, 21/12 |
| Meta "da mantenere" di 2 articoli (Zincoplating investe nel futuro, PPAP) | **Da confermare con MC**: il testo indicato come "attuale" non era quello di Yoast ma l'estratto automatico di Avada; ho applicato il testo di MC, la versione precedente è nel backup | MC |
| Carosello Antifriction con la stessa foto ripetuta | **Fatto** (M-09): immagine fissa al posto del carosello, IT ed EN | IT, 22/12 |
| Tag title "facoltativi" (News e Video, Zamak Protection) | **Fatto** (M-09) | IT, 22/12 |
| Parola chiave principale di Contatti (MC indica due alternative) | **Fatto** (M-09): "contatti zincoplating" | IT, 22/12 |
| Alt delle foto del team (Chi siamo / Company) | **Non applicabile**: l'elemento Persona di Avada usa come alt il nome della persona, che è già un alt corretto (dubbio A4) | — |
| Proposta di cambiare l'URL `/en/company/` | **Non fatto**: cambiare URL richiede redirect (Amministratore) e non è necessario | MC / Amministratore |
