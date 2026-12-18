# Accessi e permessi – verificato il 12–13/12/2026

Nessuna password in questo file. Le credenziali stanno nel password manager JEToP.

| Strumento | Account | Permessi verificati | Blocchi / richieste |
|---|---|---|---|
| WordPress (www.zincoplating.eu/wp-admin) | utente `zincoplating` | **Editore** (non Amministratore). Può: modificare pagine/articoli/media, gestire categorie e tag, campi Yoast delle singole pagine. Le revisioni sono attive. | **Non può**: plugin, impostazioni WordPress, opzioni del tema Avada, menu, Layout Sections di Avada (header/footer: visibili ma modifica → 403), impostazioni Yoast, plugin Redirection, Duplicator (backup). Per questi interventi serve un Amministratore: vedi "Richieste" sotto. |
| Google Search Console | nessuno | — | Nessun meta tag di verifica nel sito; DNS controllato il 15/12: solo `v=spf1 include:_spf.aruba.it ~all`, nessun record `google-site-verification`. Nessuna proprietà con verifica attiva visibile (potrebbe esistere una vecchia proprietà non più verificata). **Chiedere al cliente** se esiste e farci aggiungere come "Utente con accesso completo". |
| Google Analytics 4 | nessuno | — | **GA4 non installato** (nessun codice Google nella pagina, nemmeno bloccato dal banner cookie). |
| Ubersuggest | account JEToP Premium (`seo@jetop.com`, condiviso con l'area Marketing; password fuori dal repo) | disponibile dal 18/12 | Confermato da MC. Prima di creare il progetto controllare se MC ha già un progetto zincoplating.eu e i limiti del piano; Progetto già creato da MC (10 keyword, Italia, desktop): valori di partenza in `docs/monitoraggio-keyword.md`. |
| Hosting Aruba / FTP / DNS | nessuno | — | Serve per: record DNS TXT (Search Console), `robots.txt`. Contatto da chiedere al cliente. |
| Agenzia che ha realizzato il sito | — | — | Il footer dice "Sviluppato da comunic-action.it", ma **il dominio non esiste più** (DNS: Non-existent domain). Chiedere al cliente chi gestisce oggi il sito. |

## Inventario tecnico (dal sito e dalla REST API)

| Voce | Valore |
|---|---|
| WordPress | 7.2 |
| Tema | Avada 7.15.5 (Website Builder), **nessun child theme** |
| Editor delle pagine | Avada / Fusion Builder (66 contenuti su 68), blocchi Gutenberg solo per le 2 cookie policy |
| Plugin rilevati | Yoast SEO 28.7, Redirection, Duplicator, Complianz GDPR 7.5.6, WPForms, WP Mail SMTP |
| Hosting | Aruba (`server: aruba-proxy`), HTTPS attivo |
| Contenuti | 47 pagine pubblicate + 5 bozze; 12 articoli pubblicati + 4 bozze; 10 categorie; 5 tag; 169 media |
| Lingue | IT + EN come pagine separate (`/en/...`), **nessun plugin multilingua** |
| Permalink | `/%category%/%postname%/` per gli articoli (es. `/senza-categoria/modello-organizzativo-231/`) |

## Richieste da inviare (operazioni precise)

**Al cliente (Zincoplating):**
1. Search Console: esiste già una proprietà per zincoplating.eu? Se sì, aggiungere l'account Google JEToP come *Utente con accesso completo* (Impostazioni → Utenti e autorizzazioni). Se no, autorizzarci a crearla: per la proprietà *Dominio* serve aggiungere nel DNS (pannello Aruba) un record TXT `google-site-verification=…` che invieremo.
2. Google Analytics: confermare che non esiste una proprietà GA4. Per crearla serve un account Google aziendale del cliente (la proprietà deve essere del cliente); ci aggiunge come *Editor*.
3. Accesso **Amministratore** temporaneo a WordPress (utente dedicato, es. `jetop-seo`) **oppure** il contatto di chi gestisce il sito, per gli interventi elencati in `docs/problemi-fase1.md` (colonna "Chi").
4. Conferma dell'esistenza di backup recenti (Duplicator o backup Aruba) e di un eventuale ambiente di staging.
5. Decisione sulle pagine demo pubblicate (`/contatti/dove-siamo/`, `/en/contact-us/where-we-are/`) e sulla vecchia `/cookie-policy/`: proponiamo di toglierle dalla pubblicazione.
6. Copie dei certificati ISO in vigore (servono in fase 2 per i dati strutturati).

**Sicurezza:** la password dell'utente `zincoplating` è stata condivisa in chat durante il lavoro: consigliato cambiarla e, per il resto del progetto, usare un utente dedicato con una *Application Password* revocabile (Utenti → Profilo → Password applicazioni).
