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

**Stato al 23/12** (M-10 in [registro-modifiche.md](../registro-modifiche.md), racconto in [recap-2026-12-23.md](../recap-2026-12-23.md)):

- **B1, B2, B3, B5: applicati** come proposto qui sotto. Verifica sul sito pubblicato: 306 controlli su 306 OK.
- **B5, seguito:** gli altri 3 articoli in "Senza categoria", non citati da MC, sono stati spostati da IT il 23/12: Supporto tecnico e PPAP in "Qualità", Rivestimento acciaio inox in "trattamenti" (M-13).
- **B4: lasciato com'è** (restano i testi di MC applicati il 21/12; la versione precedente è nel backup `scans/2026-12-21_fase2-mc/prima_3814.json` e `prima_3830.json`).
- **B6: non fatto, serve l'Amministratore.** Ricontrollato il 23/12: se si rinomina /en/company/, WordPress cerca da solo una pagina il cui indirizzo *inizia* con "company" e trova /en/company-policy/, cioè la pagina **sbagliata**. Il redirect giusto va creato a mano con il plugin Redirection, che all'Editore dà "accesso negato" (403). Inoltre /en/company/ è collegata 69 volte da 22 pagine, quasi tutte nel menu e nel piè di pagina (Layout Avada, Amministratore).
- **B7: non fatto, serve il consenso del cliente** per togliere una pagina. Verificato il 23/12 che la richiesta di MC alla riga 963 («verificare che i link all'informativa rimandino alla versione UE») è già soddisfatta: tutte le 67 pagine del sito (scansione del 23/12) collegano /cookie-policy-ue/ e nessuna collega /cookie-policy/.

| # | Dubbio | Pag. Word / riga .md | Pagina del sito |
|---|---|---|---|
| B1 | Stessa foto, descrizioni MC **contraddittorie** (14 foto, tabella sotto). Ora sappiamo che schede e caroselli accettano un alt proprio per pagina. Resta però da capire quale foto descrive davvero ciascun testo. Probabilmente MC ha numerato le foto dei caroselli in un ordine diverso da quello del sito. Su /qualita/ è stato verificato a occhio: l'ordine di MC non coincide con quello del sito. | vedi tabella | vedi tabella |
| B2 | Meno descrizioni che foto. **Ricontrollato a occhio il 22/12.** Capitolati/specifications e Chi siamo/Company sono completi: le "immagini in più" sono gli stessi 4 loghi ripetuti (copia desktop e copia mobile). I loghi oggi hanno alt **vuoto**. Mancano davvero: /qualita/ e /en/quality/ foto 2 (3348/3415, che ha già un alt corretto, «Strumentazione di laboratorio…»: proposta IT, lasciarlo); zinc-nickel EN 4 foto su 5 e zinc flake EN 3 su 4 (proposta IT: tradurre i testi IT di MC delle stesse foto, abbinati per contenuto). | 6–7, 15, 16, 3–6, 28–29 / 299–305, 333–339, 703–711, 747, 791–797, 843 | rispettive pagine |
| B3 | Alt "Articolo" in home, News e Archivio: riguardano le **immagini di copertina** degli articoli. La copertina usa sempre l'alt della Libreria, uno solo per foto. Oggi 3838 (facciata, copertina di Codice etico **e** Modello 231) e 3862 (riunione, Supporto tecnico) hanno alt vuoto. Proposta IT: Libreria = testo "Articolo" di MC (1077 = 1105, 1991, 1937, 1961); nei caroselli alt proprio per pagina, quindi niente conflitti. | 2, 27, 35 / 63–67, 1379–1383, 1795–1813 | /, /news-e-video/, /archivio-articoli/ |
| B4 | Meta "da mantenere" di due articoli. Il testo che MC indica come attuale era l'estratto automatico di Avada, non la meta salvata. IT ha applicato il testo di MC; la versione precedente è nel backup. Va bene così o si torna alla precedente? Precedente 1: «Scopri la nuova linea galvanica 4.0 di Zincoplating Srl: innovazione, automazione e sostenibilità nei trattamenti superficiali». Precedente 2: «Scopri come Zincoplating Srl garantisce qualità e affidabilità grazie alla metodologia e documentazione PPAP». | 37 / 1895; 38 / 1919 | articoli "Zincoplating investe nel futuro" e "Qualità – PPAP" |
| B5 | Categoria degli articoli: MC propone 2–3 alternative per 4 articoli (Certificazioni, Codice etico, Modello 231, Fotovoltaico). Il cambio modifica l'URL. **Verificato il 22/12:** WordPress manda già da solo un 301 dal vecchio indirizzo al nuovo (es. /azienda/il-codice-etico-di-zincoplating/ → 301 → /senza-categoria/…), quindi l'accesso Amministratore non serve. Proposta IT: Certificazioni e Fotovoltaico → "Ambiente e sostenibilità"; Codice etico e Modello 231 → "Azienda". | 20–22 / 1053, 1081, 1109, 1137 | articoli /senza-categoria/… |
| B6 | URL Company: due alternative (/en/zincoplating-company/ o /en/about-zincoplating/). IT consiglia di **non** cambiarlo: il vantaggio è piccolo e servono redirect, quindi l'accesso Amministratore. | 6 / 273 | /en/company/ |
| B7 | MC scrive che non esiste una pagina "Cookie Policy" separata. Esiste invece /cookie-policy/, una pagina vecchia (B6 in problemi-fase1.md). Va tolta? Toglierla richiede un redirect. | 19 / 963 | /cookie-policy/ |

### Tabella B1: abbinamento per contenuto (controllo a occhio del 22/12)

Nei caroselli MC ha numerato le foto in un ordine diverso da quello del sito. I testi di MC sono quasi tutti giusti: basta abbinarli guardando la foto, non la posizione. "Foto 1, 2…" è l'ordine in cui compaiono sul sito. Il numero dopo la freccia è la riga del .md da usare.

| Pagina (ID) | Foto sul sito → riga .md |
|---|---|
| /trattamenti/trattamenti-superficiali/ (1525) | 1: 3356 cilindri neri → 571; 2: 3341 telaio con staffe e mozzo ventola → 567; 3: 3325 fascette lucide → 569 |
| /en/galvanising-treatments/ (1591) | 1: 3420 → 601; 2: 3395 → 605; 3: 3401 → 603 |
| /trattamenti/sigillatura/ (1527) | 3341 → 1683; 3352 → 1685; 3353 → 1687 (ordine già giusto) |
| /en/treatments/sealing/ (1593) | 1: 3422 boccole → 1715; 2: 3421 viti scure → 1713; 3: 3420 → 1711 |
| /trattamenti/zincatura-elettrolitica/ (1512) | 1: 3325 → 641; 2: 3324 ingranaggi → 643; 3: 3343 minuteria → 639 |
| /en/treatments/zinc-electroplating/ (1581) | 1: 3401 → 671; 2: 3400 → 673; 3: 3399 → 669 |
| /trattamenti/protezione-acciaio-inox/ (2384) | 1: 3318 fila di sette viti → 1499; 2: 3335 due Torx → 1497; 3: 3334 cinque viti nere → 1501 |
| /en/treatments/stainless-steel-protection/ (1579) | 1: 3426 → 1523; 2: 3427 → 1525; 3: 3428 → 1521 |
| /trattamenti/zinco-nichel/ (1514) | 1: 3361 scatola scura lucida → 707; 2: 3326 piastre → 703; 3: 3314 boccole filettate → 711; 4: 3327 flangia e perni → 705; 5: 3328 bulloni neri → 709 |
| /trattamenti/zinco-lamellare/ (1519) | 1: 3360 ugello spray → 795; 2: 3359 telai → 791; 3: 3358 staffa e minuteria → 797; 4: 3357 viti → 793 |
| /trattamenti/top-coat/ (1530) | 1: 3322 assortimento blu → 1743; 2: 3323 raccordo blu → 1737; 3: 3354 molla scura → 1739; 4: 3360 ugello → 1741 |
| Schede home (1470) | 3343 → 53; 3361 → 55; 3357 → 57; 3321 → 61 |
| Schede /en/ (1556) | 3399 → 127; 3419 → 135 |
| Schede /trattamenti/ (9) | 3343 → 1195; 3361 → 1197; 3357 → 1199; 3318 → 1209; scheda 6 (3321): **riga 1203 sbagliata** (descrive staffe appese, la foto non le mostra) → usare 61 |
| Schede /en/treatments/ (1564) | 3399 → 1247; 3426 → 1261; scheda 6 (3419): **riga 1255 sbagliata** → usare 135 |

Alt della Libreria proposto (vale per copertine, elenchi articoli e come riserva): 3321 → 61, 3419 → 135, 3341 → 1683, 3420 → 1711, 3343 → 1195, 3399 → 1247, 3325 → 641, 3401 → 671, 3361 → 1197, 3327 → 1887, 3357 → 1199, 3360 → 795 (la riga 1807 dice «componente cilindrico», ma è un ugello), 3318 → 1499, 3426 → 1961.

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
| servizi-aggiuntivi-01 (3351) | testa di una macchina utensile sopra una piastra | /servizi-aggiuntivi/ carosello 1 (439); /trattamenti/ scheda 12 (1215) | vuoto | 439 (la scheda 12 ha l'alt proprio 1215) |
| services-01 (3423) | stessa foto, versione EN | /en/services/ carosello 1 (479); /en/treatments/ scheda 12 (1267) | vuoto | 479 (la scheda 12 ha l'alt proprio 1267) |
| antifriction-coating-01 (3347) | mucchio di viti scure | /trattamenti/antifriction-coatings/ (871); /trattamenti/ scheda 10 (1211) | "Viti trattate con rivestimento antifrizione…" | 871 |
| aluminum-protection-01 (3392) | assortimento: raccordo filettato nero, pezzo centrale argentato, perni | carosello 3 IT/EN; /trattamenti/ e /en/treatments/ scheda 8 (1207, 1259) | "Treated aluminium surface…" | 1547 / 1571 (= 1207 / 1259) |
| aluminum-protection-03 (3394) | due flange circolari, una nera e una argentata | carosello 1 IT/EN | "Aluminium component with anti-corrosion…" | 1549 / 1573 |
| aluminum-protection-02 (3393) | mucchio di piccoli perni su una linea di lavorazione | carosello 2 IT/EN | "Mechanical aluminium parts…" | 1551 / 1575 |

## C. Già applicato interpretando il testo

**Stato al 23/12: chiuso.** Le 3 interpretazioni sono state approvate dal referente IT; sul sito non c'è nulla da cambiare.

| Cosa | Pag. Word / riga .md | Pagina del sito |
|---|---|---|
| Home: titolo e paragrafo uniti in un solo "Da". Applicato ai due elementi separati. | 1 / 19 | / |
| Supporto tecnico: MC scrive «dello sviluppo del prodotto», sul sito c'era «di sviluppo». Applicato il testo di MC. | 39 / 1985 | articolo Supporto tecnico |
| Title con più di 60 caratteri: certificazioni (69), Chi siamo (65), Ambiente (65). Meta con più di 160 caratteri: Company (176), Zincatura (177), Zinc-Nickel EN (177), Antifriction (176). Il suffisso del marchio varia: Zincoplating, Zincoplating S.r.l., Zincoplating Srl. Applicati come scritti; Google potrebbe tagliarli. **Conteggio completo (scansione del 23/12, escluse pagine demo, cookie e privacy):** 9 title oltre 60 caratteri e 22 meta oltre 160; qui sono citati solo i più lunghi. | vari | vari |

## Dove guardare in WordPress (solo lettura)

- **Testi di una pagina, title, meta e frase chiave**: *Pagine → Tutte le pagine* → cercare la pagina → *Modifica*. Title, meta e frase chiave si trovano nel riquadro **Yoast SEO**, in fondo alla pagina.
- **Articoli**: *Articoli → Tutti gli articoli*. **Categorie**: *Articoli → Categorie*.
- **Carosello o immagine in una pagina**: in *Modifica* (Avada Builder) cliccare la **matita** dell'elemento per vedere le foto contenute, poi chiudere con la **X**.
- **Alt di una foto**: *Media → Libreria* → vista a elenco → cercare il nome del file (es. `zincoplating-sigillatura-02`). Il campo **Testo alternativo** compare a destra. ⚠️ Nella libreria i campi si **salvano da soli** quando si esce dal campo, quindi non bisogna scriverci.
- **Confronto prima/dopo delle modifiche IT**: in *Modifica*, riquadro **Revisioni** → *Sfoglia*.
- In generale: **non premere mai "Aggiorna"** se si vuole solo guardare.
