"""M-05: correzioni di testo indicate da MC (sezioni "Modifiche al testo" del documento SEO Zincoplating.docx).
Uso (dalla radice del progetto): python tools/apply_text_fixes.py <cartella_backup> [--dry]
Ogni voce: (id, vecchio, nuovo[, 're']). Si sostituiscono tutte le occorrenze (Avada duplica alcune sezioni
per desktop/mobile); se una voce non si trova, la pagina NON viene salvata."""
import json, re, sys
sys.path.insert(0, "tools")
import wp

N = "</li>\r\n \t<li>"
FIX = [
    (1470, "Trattamenti superficiali sui metalli,<br />", "Trattamenti superficiali sui metalli:<br />"),
    (1470, "Garantisce prestazioni superiori e tempi di lavorazione contenuti.", "Garantiamo trattamenti galvanici ad alte prestazioni e tempi di lavorazione contenuti per l'industria metalmeccanica."),
    (1470, "garantisce una più che soddisfacente protezione delle superfici. Le ottime performance sono garantite dall", "garantisce una protezione ottimale delle superfici metalliche. Le elevate performance sono assicurate dall"),
    (1556, "<p>ZINC-NICHEL</p>", "<p>ZINC-NICKEL</p>"),
    (1556, "It guarantees superior performance and short processing times.", "We guarantee high-performance galvanising treatments and short processing times for the metalworking industry."),
    (1556, "Surface treatments on metals,<br />", "Surface treatments on metals:<br />"),
    (7, "maturata dal 1964, dal suo fondatore Nicola Dicosta, è un grande", "maturata dal 1964 dal suo fondatore Nicola Dicosta è un grande"),
    (7, "tutt'ora ne proseguono", "tuttora ne proseguono"),
    (7, "ISO 9001 e e soprattutto le omologazioni di aziende primarie del settore Auto, evidenziano la particolare attenzione da parte di Zincoplating srl, nella costante",
        "ISO 9001 e soprattutto le omologazioni di aziende primarie del settore Auto evidenziano la particolare attenzione da parte di Zincoplating S.r.l. nella costante"),
    (1562, "Galvanic treatments and specific coatings for metals", "Galvanising treatments and specific coatings for metals"),
    (1562, "Nicola Di Costa", "Nicola Dicosta"),
    (1495, "n°1 assorbimento atomico per controllo processi galvanici</li>", "n°1 assorbimento atomico per controllo processi galvanici.</li>"),
    (2554, "Il suo approccio è integrato a sostenibilità e riduzione al minimo di emissione e sprechi.", "Il suo approccio mira a ridurre al minimo le emissioni e gli sprechi."),
    (2554, "Il suo approccio è integrato a sostenibilità e riduzione al minimo di emissione e sprechi", "Il suo approccio mira a ridurre al minimo le emissioni e gli sprechi."),
    (1497, "di particolare torniti", "di particolari torniti"),
    (1571, "CATAFORESIS", "CATAPHORESIS"),
    (1571, "cataforesis treatments", "cataphoresis treatments"),
    (1571, "Other custom checks as required</li>", "Other custom checks as required.</li>"),
    (3800, "favorire la relazione con le parti interessate.</li>", "favorire la relazione con le parti interessate;</li>"),
    (3800, "modelli organizzativi ex D.Lgs. 231/2001.</li>", "modelli organizzativi ex D.Lgs. 231/2001;</li>"),
    (3800, r"gestione (<strong>)?risorse idriche", r"gestione \1delle risorse idriche", "re"),
    (3804, "Sistema di gestione Qualità e Ambiente", "Quality and Environmental Management System"),
    (3804, ">La direzione\r\n", ">Management\r\n"),
    (3804, "and promoting continuous improvement", "and promote continuous improvement"),
    (1525, "Trattamenti superficali", "Trattamenti superficiali"),
    (1525, "<li>molykote;</li>", "<li>Molykote;</li>"),
    (1525, "<li>berucoat;</li>", "<li>Berucoat;</li>"),
    (1525, "<li>fischerscope x-ray;</li>", "<li>Fischerscope X-Ray;</li>"),
    (1525, "<li>fischer dualscope magne gage;</li>", "<li>Fischer Dualscope Magne-Gage;</li>"),
    (1591, "<li>Ductile zinc-nickel platingZinc flake coating</li>", "<li>Ductile zinc-nickel plating" + N + "Zinc flake coating</li>"),
    (1512, "uniforme e con aderenza massima e con un basso spessore", "uniforme, con massima aderenza e un basso spessore"),
    (1514, "Questa tipologia di rivestimento viene applicato", "Questa tipologia di rivestimento viene applicata"),
    (1514, "Zinco.Nichel nero", "Zinco-Nichel nero"),
    (1583, "and in a frame for larger", "and on a rack for larger"),
    (1583, "increasingly demanding market demands", "increasingly demanding market requirements"),
    (1519, "Prodotti /Sistemi in uso", "Prodotti / Sistemi in uso"),
    (1519, r"(MAGNI SYSTEM \d+) :", r"\1:", "re"),
    (1519, "(ZINCATURA+TOP COAT POLIURETANICO)", "(ZINCATURA + TOP COAT POLIURETANICO)"),
    (1587, r"(MAGNI SYSTEM \d+) :", r"\1:", "re"),
    (1587, "ZINC OR ZINC-NICHEL + TOP COAT", "ZINC OR ZINC-NICKEL + TOP COAT"),
    (1587, "DUPLEX (ZINCPLATING +TOP COAT POLYURETHANE</li>", "DUPLEX (ZINC PLATING + TOP COAT POLYURETHANE)</li>"),
    (1587, "DUPLEX (ZINCO-NICHEL + TOP COAT POLYURETHANE)", "DUPLEX (ZINC-NICKEL + TOP COAT POLYURETHANE)"),
    (1529, "<li>Riduzione dell'attrito e dell'usura;", "<li>riduzione dell'attrito e dell'usura;"),
    (1597, "<li>**Option to create coatings resistant to mineral oils and chemical</li>", "<li>Option to create coatings resistant to mineral oils and chemicals</li>"),
    (2111, "in molto casi", "in molti casi"),
    (2111, "automazione di precisione..</p>", "automazione di precisione.</p>"),
    (1564, "]ZINC-NICHEL[", "]ZINC-NICKEL["),
    (1564, "LRARN MORE", "LEARN MORE"),
    (1499, "matalmeccanica", "metalmeccanica"),
    (1493, "BREMBO BDS 11.22\r\nBREMBO BDS 11.22\r\n", "BREMBO BDS 11.22\r\n"),
    (1493, "TRIUNPH S 5041", "TRIUMPH S 5041"),
    (1566, "BREMBO BDS 11.22\r\nBREMBO BDS 11.22\r\n", "BREMBO BDS 11.22\r\n"),
    (1566, "TRIUNPH S 5041", "TRIUMPH S 5041"),
    (1566, "TOP COAT W102E (PER INOX)", "TOP COAT W102E (FOR STAINLESS STEEL)"),
    (2384, "carichi di serraggi elevati", "carichi di serraggio elevati"),
    (2382, "sia a spruzzo che in dip spin.", "sia a spruzzo che in dip-spin."),
    (2382, "I prodotti TOP COATS utilizzati", "I prodotti TOP COAT utilizzati"),
    (1533, "laddove necessita avere una determinata", "laddove è necessario ottenere una determinata"),
    (1533, "laddove il rivestimento viene eseguito", "laddove il rivestimento viene applicato"),
    (1527, "laddove necessita un apporto", "laddove è necessario un apporto"),
    (1527, "Zinc Protector strato Max Black FC 8.14:</li>", "Zinc Protector strato Max Black FC 8.14;</li>"),
    (1527, "Coventya/Mac Dermid", "Coventya/MacDermid"),
    (1593, "Zinc Protector strato Max Black FC 8.14", "Zinc Protector Max Black FC 8.14"),
    (1593, "Coventya/Mac Dermid", "Coventya/MacDermid"),
    (1530, "trattamenti anti corrosione", "trattamenti anticorrosione"),
    (1530, "ampia gamma di colori ;", "ampia gamma di colori;"),
    (2112, "più piccole ed ad alta resistenza", "più piccole e ad alta resistenza"),
    (2112, "all' utilizzo", "all'utilizzo"),
    (3814, "“dialoga”con", "“dialoga” con"),
    (3830, "Competenza, controllo, Conformità", "Competenza, controllo, conformità"),
    (3841, "su elementi di fissaggio filettati</li>", "su elementi di fissaggio filettati;</li>"),
    (3841, "Automotive fluid testing</li>", "Automotive fluid testing;</li>"),
    (3858, "prime fasi di sviluppo del prodotto, la Zincoplating affianca", "prime fasi dello sviluppo del prodotto, Zincoplating affianca"),
    (3858, "non solo fornitore: Supportare i clienti", "non solo fornitore: supportare i clienti"),
    (3849, "Zincoplating si caratterizza dalla qualità al rispetto ambientale.", "Zincoplating si distingue per la qualità e il rispetto ambientale."),
]
TITLES = {3830: ("QUALITA’", "QUALITÀ")}  # titolo dell'articolo (H1 della testata)

out_dir, dry = sys.argv[1], "--dry" in sys.argv
types = {p["id"]: t for t in ("pages", "posts") for p in wp.get_all(f"/wp/v2/{t}?context=edit&status=publish&_fields=id")}
report = []
for pid in dict.fromkeys(f[0] for f in FIX):
    t = types[pid]
    _, _, p = wp.rest("GET", f"/wp/v2/{t}/{pid}?context=edit")
    raw = new = p["content"]["raw"]
    rec = {"id": pid, "link": p["link"], "voci": []}
    for f in (f for f in FIX if f[0] == pid):
        old, rep = f[1], f[2]
        if len(f) > 3:
            new, n = re.subn(old, rep, new)
        else:
            n = new.count(old); new = new.replace(old, rep)
        rec["voci"].append({"da": old, "a": rep, "occorrenze": n})
    body = {"content": new}
    if pid in TITLES:
        a, b = TITLES[pid]
        rec["titolo"] = [p["title"]["raw"], p["title"]["raw"].replace(a, b)]
        if a in p["title"]["raw"]:
            body["title"] = rec["titolo"][1]
    missing = [v["da"] for v in rec["voci"] if v["occorrenze"] == 0]
    if missing:
        rec["esito"] = "NON SALVATA: voci non trovate"; report.append(rec); print(pid, rec["esito"], missing); continue
    if dry:
        rec["esito"] = "dry-run"; report.append(rec); print(pid, "dry-run", [v["occorrenze"] for v in rec["voci"]], rec.get("titolo", "")); continue
    json.dump({"id": pid, "content_raw": raw, "title_raw": p["title"]["raw"]}, open(f"{out_dir}/testo_prima_{pid}.json", "w", encoding="utf-8"), ensure_ascii=False)
    st, _, r = wp.rest("POST", f"/wp/v2/{t}/{pid}", body)
    _, _, chk = wp.rest("GET", f"/wp/v2/{t}/{pid}?context=edit")
    ok = st == 200 and chk["content"]["raw"] == new and ("title" not in body or chk["title"]["raw"] == body["title"])
    rec["esito"] = "ok" if ok else f"DA CONTROLLARE (http {st})"
    report.append(rec); print(pid, rec["esito"], [v["occorrenze"] for v in rec["voci"]])
json.dump(report, open(f"{out_dir}/report_testi{'_dry' if dry else ''}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
