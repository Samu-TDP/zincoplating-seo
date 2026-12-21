"""M-04: applica tag title / meta description / keyword principale proposti da MC (docs/fase2/mc_seo_strutturato.json).
Uso (dalla radice del progetto): python tools/apply_seo_fields.py <cartella_backup> <id|all> [--dry]
Per ogni pagina: backup dei campi, salvataggio col contenuto esatto, rilettura e diff (devono cambiare solo i campi previsti)."""
import hashlib, json, re, sys
sys.path.insert(0, "tools")
import wp

out_dir, which, dry = sys.argv[1], sys.argv[2], "--dry" in sys.argv
mc = [s for s in json.load(open("docs/fase2/mc_seo_strutturato.json", encoding="utf-8")) if s.get("url")]
VOLATILE = {"_wpnonce", "_ajax_nonce", "_wp_http_referer", "meta-box-order-nonce", "closedpostboxesnonce",
            "samplepermalinknonce", "yoast_free_metabox_nonce", "_wp_original_http_referer"}
DERIVED = {"yoast_wpseo_linkdex", "yoast_wpseo_content_score", "yoast_wpseo_estimated-reading-time-minutes",
           "yoast_wpseo_inclusive_language_score", "yoast_wpseo_seo_title_score", "yoast_wpseo_meta_description_score",
           "hidden_mm", "hidden_jj", "hidden_aa", "hidden_hh", "hidden_mn", "cur_mm", "cur_jj", "cur_aa", "cur_hh", "cur_mn"}
items = {}
for t in ("pages", "posts"):
    for p in wp.get_all(f"/wp/v2/{t}?context=edit&status=publish"):
        items[p["link"].rstrip("/")] = (t, p)


def plan(s, fields):
    d = dict(fields)
    o = {}
    if s.get("title"):
        o["yoast_wpseo_title"] = s["title"]
    meta = s.get("meta") or s.get("meta_keep") or d.get("yoast_wpseo_metadesc", "")
    if meta:
        o["yoast_wpseo_metadesc"] = meta
        if "_fusion[meta_description]" in d:
            o["_fusion[meta_description]"] = meta  # il duplicato di Avada diventa identico a quello di Yoast
    kw = next((m.group(1) for t in s["tech"] for m in [re.search(r"Impostare “([^”]+)” come parola chiave principale", t)] if m), None)
    if kw:
        o["yoast_wpseo_focuskw"] = kw
    return {k: v for k, v in o.items() if d.get(k) != v}


report = []
for s in mc:
    t, p = items.get(s["url"].rstrip("/"), (None, None))
    if which != "all" and not (p and str(p["id"]) == which):
        continue
    if not p:
        report.append({"url": s["url"], "esito": "pagina non trovata via REST"}); continue
    fields, _ = wp.read_form(p["id"])
    o = plan(s, fields)
    rec = {"id": p["id"], "url": s["url"], "modifiche": {k: [dict(fields).get(k), v] for k, v in o.items()}}
    if not o or dry:
        rec["esito"] = "dry-run" if o else "niente da cambiare"
        report.append(rec); print(p["id"], rec["esito"], list(o)); continue
    raw = p["content"]["raw"]
    json.dump({"id": p["id"], "campi": fields, "content_raw": raw}, open(f"{out_dir}/prima_{p['id']}.json", "w", encoding="utf-8"), ensure_ascii=False)
    st, final = wp.save_form(p["id"], raw, o)
    after, _ = wp.read_form(p["id"])
    b = {n: v for n, v in fields if n not in VOLATILE}
    a = {n: v for n, v in after if n not in VOLATILE}
    changed = {k for k in set(a) | set(b) if a.get(k) != b.get(k)}
    unexpected = sorted(changed - set(o) - DERIVED)
    not_applied = [k for k, v in o.items() if a.get(k) != v]
    _, _, p2 = wp.rest("GET", f"/wp/v2/{t}/{p['id']}?context=edit")
    same = p2["content"]["raw"] == raw
    rec.update(http=st, contenuto_identico=same, campi_inattesi={k: [b.get(k), a.get(k)] for k in unexpected},
               non_applicati=not_applied, sha=hashlib.sha256(raw.encode()).hexdigest()[:16],
               esito="ok" if same and not unexpected and not not_applied else "DA CONTROLLARE")
    report.append(rec)
    print(p["id"], rec["esito"], "| inattesi:", unexpected, "| non applicati:", not_applied, "| contenuto identico:", same)
    if rec["esito"] != "ok":
        break  # mi fermo al primo esito anomalo

json.dump(report, open(f"{out_dir}/report_{which}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
