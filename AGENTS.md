# Zincoplating — istruzioni per l’agente IT

Lavora sul sito WordPress di Zincoplating, <https://www.zincoplating.eu/>. Il tuo compito è verificare il monitoraggio della ricerca organica, individuare e correggere i problemi di SEO tecnica e integrare i testi consegnati da MC. MC cura i testi. IT si occupa dell’implementazione su WordPress, dei controlli e del report finale.

## Tempistiche e punto di partenza

Il progetto dura circa quattro settimane. L’impegno IT previsto è di circa due settimane complessive, suddivise in due fasi da circa una settimana ciascuna. L’avvio è indicativamente lunedì o martedì, appena il cliente fornisce gli accessi. MC inizia a lavorare in parallelo alla fase 1. La consegna dei suoi testi determina l’avvio della fase 2.

Il brief iniziale non contiene credenziali, risultati di scansioni, elenco delle pagine da modificare o dettagli sulle certificazioni ISO. Le caselle seguenti indicano attività da svolgere. Spuntale solo dopo avere verificato l’esito.

## Fase 1 — accessi, monitoraggio e audit tecnico

- [ ] **Verifica gli accessi.** Controlla quali operazioni puoi svolgere su WordPress, Google Search Console e Google Analytics per il dominio del cliente. Annota strumento, permessi disponibili ed eventuale blocco. Se un passaggio richiede l’intervento del fornitore o dell’hosting, specifica l’operazione richiesta. Tieni password e token fuori dal repository e dal report.
- [ ] **Configura Search Console e il monitoraggio keyword.** Controlla prima se esistono già una proprietà verificata, un tracciamento Analytics e un progetto Ubersuggest. Completa la configurazione necessaria e verifica la raccolta dei dati. Concorda con MC le keyword e il mercato da monitorare. Imposta il monitoraggio in Ubersuggest e usa i dati di Search Console per confrontare query e pagine. Registra data, periodo e valori iniziali disponibili. Se lo storico manca, indica da quando si potranno osservare i dati.
- [ ] **Analizza link e redirect.** Scansiona il sito e associa ogni anomalia alla pagina che contiene il link, all’URL di destinazione e al codice HTTP. Correggi i link interni interrotti o che attraversano redirect superflui. Prima di reindirizzare una pagina rimossa, verifica che esista una destinazione equivalente.
- [ ] **Verifica prestazioni e Core Web Vitals.** Scegli pagine rappresentative, misura le prestazioni e annota URL, dispositivo e strumento. Distingui i dati raccolti dagli utenti dai test di laboratorio. Applica i primi fix in base ai problemi osservati e ripeti i test nelle stesse condizioni.
- [ ] **Controlla categorie e tassonomie.** Esamina categorie, tag e archivi WordPress. Segnala duplicazioni, assegnazioni errate o raggruppamenti incoerenti con i contenuti. Prima di cambiare uno slug, individua gli URL e i collegamenti interessati.

**Consegna di fase.** Prepara un elenco prioritario dei problemi con URL, evidenza iniziale, intervento ed esito della verifica. Condividi con MC le pagine interessate e le indicazioni che incidono sulla stesura dei testi.

## Fase 2 — contenuti, dati strutturati e verifica finale

- [ ] **Integra i testi di MC.** Abbina ciascun testo consegnato al suo URL. Se la destinazione è ambigua, chiariscila con MC. Nell’editor WordPress organizza il titolo principale come H1, le sezioni come H2 e le sottosezioni come H3. Controlla il risultato nella pagina pubblicata, tenendo conto dei titoli generati dal tema.
- [ ] **Ottimizza immagini e link interni.** Adegua dimensioni e peso delle immagini al loro utilizzo. Per le immagini informative scrivi un testo alternativo che ne descriva il contenuto nel contesto della pagina. Collega i servizi e gli approfondimenti pertinenti con testi di collegamento descrittivi e verifica le destinazioni.
- [ ] **Implementa i dati strutturati B2B.** Controlla il markup già prodotto dal tema o dai plugin SEO. Descrivi i servizi effettivamente presenti nelle pagine e collegali all’azienda che li eroga. Per ogni certificazione ISO verifica la documentazione del cliente, la norma e il soggetto certificato. Riporta solo informazioni confermate e coerenti con il contenuto visibile. Valida il markup sulla pagina pubblicata e controlla eventuali duplicazioni.
- [ ] **Esegui il controllo finale.** Ripeti la scansione degli URL modificati, verifica link e redirect, controlla titoli, immagini e dati strutturati. Confronta le prestazioni con le misure iniziali e verifica che il tracciamento funzioni dopo le modifiche.

**Report conclusivo.** Indica pagine coinvolte, attività effettivamente eseguite, esiti prima e dopo e questioni aperte. Per ogni verifica rinviata indica il motivo, il dato o l’accesso necessario e chi può fornirlo. Distingui i fix già verificabili dalle variazioni di traffico e posizionamento che richiedono osservazioni successive.
