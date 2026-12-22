# Dubbi aperti sul documento SEO di MC (verifica del 22/12)

Questo file raccoglie solo le istruzioni di MC che IT potrebbe applicare con il ruolo **Editore** ma che non ha ancora applicato, perché il testo si presta a più letture. Non comprende le attività che richiedono l'accesso Amministratore o i dati del cliente: sono elencate in [confronto-mc-it.md](confronto-mc-it.md).

- **Pag. Word**: pagina del documento Word originale di MC esportato in PDF (40 pagine). Il file è stato tolto dal repository il 22/12 e resta nella cronologia git (commit 66583f9).
- **Riga .md**: riga di [SEO_Zincoplating.md](SEO_Zincoplating.md), la versione Markdown dello stesso documento.
- **Percorso WordPress**: tutti i percorsi partono da <https://www.zincoplating.eu/wp-admin/>.

## Come funzionano gli alt su questo sito

Gli elementi Immagine (schede) e Carosello di Avada **possono avere un alt proprio**: è stato verificato sul sito il 22/12. Fino a quella data però nessuno dei 292 elementi immagine lo usava, quindi la pagina mostrava il "Testo alternativo" della **Libreria Media**, uno per ogni file. Da M-09 l'alt proprio si usa dove MC ha scritto testi diversi per la stessa foto. Le copertine degli articoli usano sempre la Libreria. Le foto inserite nel testo di un articolo hanno invece l'alt scritto nel testo stesso.

**Eccezione: le foto del team** in Chi siamo e Company. L'elemento "Persona" di Avada usa come alt il **nome della persona**. La pagina mostra "Rosa Schiariti", mentre la libreria contiene "Zincoplating - Rosa Schiariti". Modificare la libreria non cambierebbe quindi nulla.

## A. Decisioni che IT può prendere

**Stato al 22/12: A1–A6 decisi e applicati** (M-09 in [registro-modifiche.md](../registro-modifiche.md), 35 verifiche su 35 OK). Per A4 si è deciso di non modificare nulla. Racconto della giornata: [recap-2026-12-22.md](../recap-2026-12-22.md).

| # | Dubbio | Pag. Word / riga .md | Pagina del sito | Proposta IT |
|---|---|---|---|---|
| A1 | Frase chiave Yoast: MC indica "contatti, contatti zincoplating" senza sceglierne una | 26 / 1279 | /contatti/ | "contatti zincoplating". È un'indicazione interna di Yoast che Google non legge. |
| A2 | "Tag title facoltativo" | 27 / 1359 e 32 / 1609 | /news-e-video/ e /en/treatments/zamak-protection/ | Applicarli entrambi. Il title inglese attuale dice "Zama" invece di "Zamak", quello di MC corregge l'errore. |
| A3 | Carosello Antifriction: «la foto compare due volte». MC propone due soluzioni: foto fissa oppure seconda foto | 17 / 875 | /trattamenti/antifriction-coatings/ e versione EN | Il carosello contiene **una sola** foto (3347 IT, 3402 EN) che si ripete. Sostituirlo con un'immagine fissa. La seconda foto andrebbe chiesta al cliente. |
| A4 | Alt delle foto del team («Ritratto di Rosa Schiariti, Presidente…») | 4 / 189 e 5 | /zincoplating-chi-siamo/ e /en/company/ | Non applicabile senza cambiare il nome visibile. Il nome è già un alt corretto. Informare MC. |
| A5 | Stessa foto, due descrizioni MC **entrambe corrette** (11 foto, controllate a occhio il 22/12) | tabella A5 | tabella A5 | Scegliere la descrizione più fedele alla foto (tabella A5). |
| A6 | Alluminio: MC descrive le 3 foto del carosello in un ordine diverso da quello del sito, ma ogni descrizione corrisponde chiaramente a una foto (controllo a occhio). Le 3 foto sono **condivise** dalla pagina IT e da quella EN: si può salvare un solo alt. | 30–31 / 1547–1551; 31 / 1571–1575 | /trattamenti/protezione-alluminio/ e /en/treatments/aluminum-protection/ | Abbinare per contenuto (tabella A5). Fatto così: alt italiani nella Libreria, alt inglesi propri nel carosello della pagina EN. Non è servito caricare copie delle foto. I loghi condivisi IT/EN rientrano in B2. |

## B. Domande per MC

| # | Dubbio | Pag. Word / riga .md | Pagina del sito |
|---|---|---|---|
| B1 | Stessa foto, descrizioni MC **contraddittorie** (14 foto, tabella sotto). Ora sappiamo che schede e caroselli accettano un alt proprio per pagina. Resta però da capire quale foto descrive davvero ciascun testo. Probabilmente MC ha numerato le foto dei caroselli in un ordine diverso da quello del sito. Su /qualita/ è stato verificato a occhio: l'ordine di MC non coincide con quello del sito. | vedi tabella | vedi tabella |
| B2 | Meno descrizioni che foto: /qualita/ e /en/quality/ 4 su 5 (manca la foto 2, tecnico allo strumento con finestra arancione); zinc-nickel EN 1 su 5; zinc flake EN 1 su 4; caroselli Chi siamo/Company 3 su 19; capitolati/specifications 4 loghi su 8 immagini. Le foto mancanti le scrive IT o MC? | 6–7, 15, 16, 3–6, 28–29 | rispettive pagine |
| B3 | Alt "Articolo" in home, News e Archivio: riguardano le **immagini di copertina** degli articoli, che spesso compaiono anche nei caroselli (3331, 3332, 3327, 3360, 3426). La foto 3838 è la copertina sia di Codice etico sia di Modello 231. Quale testo prevale? | 2, 27, 35 / 1787 | /, /news-e-video/, /archivio-articoli/ |
| B4 | Meta "da mantenere" di due articoli. Il testo che MC indica come attuale era l'estratto automatico di Avada, non la meta salvata. IT ha applicato il testo di MC; la versione precedente è nel backup. Va bene così o si torna alla precedente? Precedente 1: «Scopri la nuova linea galvanica 4.0 di Zincoplating Srl: innovazione, automazione e sostenibilità nei trattamenti superficiali». Precedente 2: «Scopri come Zincoplating Srl garantisce qualità e affidabilità grazie alla metodologia e documentazione PPAP». | 37 / 1895; 38 / 1919 | articoli "Zincoplating investe nel futuro" e "Qualità – PPAP" |
| B5 | Categoria degli articoli: MC propone 2–3 alternative per ogni articolo. Inoltre il cambio modifica l'URL e richiede un redirect 301, che si imposta solo con l'accesso Amministratore. Quale categoria scegliamo? | 20–22 / 1025, 1059, 1087 | articoli /senza-categoria/… |
| B6 | URL Company: due alternative (/en/zincoplating-company/ o /en/about-zincoplating/). IT consiglia di **non** cambiarlo: il vantaggio è piccolo e servono redirect, quindi l'accesso Amministratore. | 6 / 273 | /en/company/ |
| B7 | MC scrive che non esiste una pagina "Cookie Policy" separata. Esiste invece /cookie-policy/, una pagina vecchia (B6 in problemi-fase1.md). Va tolta? Toglierla richiede un redirect. | 19 / 963 | /cookie-policy/ |

### Tabella B1: foto con descrizioni contraddittorie

| File (ID media) | Dove compare e cosa descrive MC |
|---|---|
| sigillatura-01 (3321) | Home, scheda 6: "ventola metallica"; /trattamenti/, scheda 6: "staffe appese su telaio" |
| sealing-01 (3419) | come sopra, versione EN |
| sigillatura-02 (3341) | /trattamenti-superficiali/, carosello 2: "fascette e minuterie zincate"; /sigillatura/, carosello 1: "staffe appese su telaio" |
| zincatura-elettrolitica-01 (3343) | home e /trattamenti/: "minuteria, staffe, clip"; /zincatura-elettrolitica/, carosello 3: "ingranaggi, perni, raccordi" |
| electrolytic-galvanizing-01 (3399) | come sopra, versione EN |
| zincatura-elettrolitica-03 (3325) | /trattamenti-superficiali/, carosello 3: "cilindri a finitura nera"; /zincatura-elettrolitica/, carosello 1: "minuteria" |
| electrolytic-galvanizing-03 (3401) | come sopra, versione EN |
| sealing-02 (3420) | /en/galvanising-treatments/, carosello 1: "fan components on a rack"; /en/sealing/, carosello 3: "pile of cylindrical bushings" |
| zinco-nichel-01 (3361) | home e /trattamenti/: "componente rettangolare scuro"; /zinco-nichel/, carosello 1: "piastre metalliche… piegatura" |
| zinco-nichel-04 (3327) | /zinco-nichel/, carosello 4: "viti e bulloni neri"; articolo zinco-nichel: "assortimento di componenti" |
| zinco-lamellare-01 (3357) | home e /trattamenti/: "viti"; /zinco-lamellare/, carosello 4: "staffa e minuteria" |
| zinco-lamellare-04 (3360) | /zinco-lamellare/, carosello 1: "componenti appesi su telaio"; /top-coat/, carosello 4: "raccordi, clip e molla blu/neri/argento"; articolo zinco lamellare: "componente cilindrico" |
| protezione-acciaio-inox-01 (3318) | /trattamenti/, scheda 9: "fila di sette viti"; /protezione-acciaio-inox/, carosello 1: "due viti flangiate Torx" |
| stainless-steel-protection-01 (3426) | come sopra, versione EN; articolo inox: "viti e perni Magni 504" |

### Tabella A5: foto con due descrizioni corrette (controllo a occhio del 22/12)

**Applicato il 22/12 (M-09).** "Scelta" è l'alt salvato nella Libreria. Le schede di home e /trattamenti/ (IT ed EN) hanno invece un alt proprio, col testo che MC ha scritto per quella pagina. L'articolo Certificazioni ha nel testo l'alt della riga 1049.

"Scelta" indica la riga del .md con il testo proposto. Per le copie inglesi si usa il testo inglese corrispondente.

| File (ID) | Cosa si vede | Dove compare (riga .md) | Alt attuale | Scelta |
|---|---|---|---|---|
| trattamenti-superficiali-01 (3355) | pezzi cilindrici zigrinati appesi ai telai | home scheda 1 (51); /trattamenti/ scheda 1 (1193) | "Zincoplating - Trattamenti superficiali e galvanici" | 1193 |
| surface-treatments-01 (3429) | stessa foto, versione EN | /en/ scheda 1 (125); /en/treatments/ scheda 1 (1245) | "Zincoplating - Surface and galvanic treatments" | 1245 |
| top-coat-01 (3342) | molla, raccordi e boccole su fondo chiaro | home scheda 5 (59); /trattamenti/ scheda 5 (1201) | "Rivestimento protettivo Top Coat trasparente…" | 1201 |
| en-top-coat-01 (3403) | stessa foto, versione EN | /en/ scheda 5 (133); /en/treatments/ scheda 5 (1253) | "Transparent top coat layer…" | 1253 |
| flake-zinc-01 (3410) | quattro viti argentate su fondo scuro | /en/ scheda 4 (131); /en/treatments/ scheda 4 (1251) | "Water-based, Cr-free zinc flake coating…" | 1251 |
| zinc-nickel-01 (3432) | scatola metallica stampata scura e lucida | /en/ scheda 3 (129); /en/treatments/ scheda 3 (1249) | "Steel fasteners…" (**sbagliato**: nella foto non ci sono viti) | 1249 |
| ambiente-sostenibilita-02 (3331) | torri di abbattimento fumi | home articolo 3 (67); /ambiente-e-sostenibilita/ carosello 2 (373); articolo certificazioni (1049) | vuoto | 373 |
| ambiente-sostenibilita-03 (3332) | vista aerea dei pannelli fotovoltaici sul tetto | /ambiente-e-sostenibilita/ carosello 3 (375); articolo fotovoltaico (1133) | "Zincoplating - Impegno per l'ambiente - Pannelli Solari" | 375 |
| servizi-aggiuntivi-01 (3351) | testa di una macchina utensile sopra una piastra | /servizi-aggiuntivi/ carosello 1 (439); /trattamenti/ scheda 12 (1215) | vuoto | 1215 |
| services-01 (3423) | stessa foto, versione EN | /en/services/ carosello 1 (479); /en/treatments/ scheda 12 (1267) | vuoto | 1267 |
| antifriction-coating-01 (3347) | mucchio di viti scure | /trattamenti/antifriction-coatings/ (871); /trattamenti/ scheda 10 (1211) | "Viti trattate con rivestimento antifrizione…" | 871 |
| aluminum-protection-01 (3392) | assortimento: raccordo filettato nero, pezzo centrale argentato, perni | carosello 3 IT/EN; /trattamenti/ e /en/treatments/ scheda 8 (1207, 1259) | "Treated aluminium surface…" | 1547 / 1571 (= 1207 / 1259) |
| aluminum-protection-03 (3394) | due flange circolari, una nera e una argentata | carosello 1 IT/EN | "Aluminium component with anti-corrosion…" | 1549 / 1573 |
| aluminum-protection-02 (3393) | mucchio di piccoli perni su una linea di lavorazione | carosello 2 IT/EN | "Mechanical aluminium parts…" | 1551 / 1575 |

## C. Già applicato interpretando il testo (MC conferma e basta)

| Cosa | Pag. Word / riga .md | Pagina del sito |
|---|---|---|
| Home: titolo e paragrafo uniti in un solo "Da". Applicato ai due elementi separati. | 1 / 19 | / |
| Supporto tecnico: MC scrive «dello sviluppo del prodotto», sul sito c'era «di sviluppo». Applicato il testo di MC. | 39 / 1985 | articolo Supporto tecnico |
| Title con più di 60 caratteri: certificazioni (69), Chi siamo (65), Ambiente (65). Meta con più di 160 caratteri: Company (176), Zincatura (177), Zinc-Nickel EN (177), Antifriction (176). Il suffisso del marchio varia: Zincoplating, Zincoplating S.r.l., Zincoplating Srl. Applicati come scritti; Google potrebbe tagliarli. | vari | vari |

## Dove guardare in WordPress (solo lettura)

- **Testi di una pagina, title, meta e frase chiave**: *Pagine → Tutte le pagine* → cercare la pagina → *Modifica*. Title, meta e frase chiave si trovano nel riquadro **Yoast SEO**, in fondo alla pagina.
- **Articoli**: *Articoli → Tutti gli articoli*. **Categorie**: *Articoli → Categorie*.
- **Carosello o immagine in una pagina**: in *Modifica* (Avada Builder) cliccare la **matita** dell'elemento per vedere le foto contenute, poi chiudere con la **X**.
- **Alt di una foto**: *Media → Libreria* → vista a elenco → cercare il nome del file (es. `zincoplating-sigillatura-02`). Il campo **Testo alternativo** compare a destra. ⚠️ Nella libreria i campi si **salvano da soli** quando si esce dal campo, quindi non bisogna scriverci.
- **Confronto prima/dopo delle modifiche IT**: in *Modifica*, riquadro **Revisioni** → *Sfoglia*.
- In generale: **non premere mai "Aggiorna"** se si vuole solo guardare.
