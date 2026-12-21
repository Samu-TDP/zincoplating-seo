# Zincoplating – progetto SEO (JEToP, area IT)

Lavoro tecnico SEO sul sito WordPress <https://www.zincoplating.eu/> (cliente: ZINCOPLATING S.r.l.).
Il sito vive sul server del cliente (hosting Aruba): **questo repository non contiene il sito**, ma
il lavoro di progetto: analisi, registro delle modifiche, script di controllo e report.

| Cartella / file | Contenuto |
|---|---|
| `AGENTS.md` | Istruzioni operative del team IT (checklist fasi 1 e 2) |
| `Manuale_Progetto_Zincoplating.pdf` | Manuale di progetto per chi parte da zero |
| `docs/accessi.md` | Strumenti, permessi, blocchi (mai password) |
| `docs/problemi-fase1.md` | Elenco prioritario dei problemi (consegna di fase 1) |
| `docs/registro-modifiche.md` | Ogni modifica fatta sul sito: prima, dopo, verifica, come annullarla |
| `docs/monitoraggio-keyword.md` | Keyword monitorate su Ubersuggest: valori di partenza (18/12) |
| `docs/recap-AAAA-MM-GG.md` | Riepiloghi giornalieri del lavoro IT |
| `docs/fase2/confronto-mc-it.md` | Documento SEO di MC: cosa era già fatto, cosa è stato fatto il 21/12, cosa resta |
| `docs/fase2/alt-abbinamento.md` | Testi alternativi di MC da abbinare alle immagini (da confermare con MC) |
| `report/` | Report di fase 1 per i responsabili (HTML + PDF) |
| `scans/<data>/` | Esportazioni delle scansioni (CSV), backup dei contenuti modificati |
| `tools/` | Script Python (solo libreria standard) usati per scansioni e correzioni |
| `snippets/` | Codice (JSON-LD, PHP) effettivamente pubblicato – fase 2 |

## Script

```bash
cd tools
python crawl.py ../scans/AAAA-MM-GG        # scansione completa: link rotti, redirect, title, H1, alt
python weight.py ../scans/AAAA-MM-GG       # TTFB, peso pagine, immagini pesanti
python psi.py ../scans/AAAA-MM-GG          # PageSpeed Insights (serve quota API) / LH_LOCAL=1 per Lighthouse locale
```

Gli script che usano l'area admin (`wp.py`, `fix_links.py`) leggono utente e password da variabili
d'ambiente al momento del login e tengono la sessione in un file cookie **fuori** dal repository.
