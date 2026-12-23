"""PageSpeed Insights (API v5): dati di campo (CrUX) + laboratorio (Lighthouse).

Per ogni URL e dispositivo esegue N test e salva la mediana dei valori di laboratorio.
Uso: python psi.py <cartella_output> [ripetizioni=3]
     LH_LOCAL=1 python psi.py ...   -> Lighthouse locale via npx + Chrome (nessun dato di campo)
"""
import csv
import json
import os
import statistics
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

PAGES = [  # pagine rappresentative, una per tipo di template
    "https://www.zincoplating.eu/",                                            # home
    "https://www.zincoplating.eu/trattamenti/zincatura-elettrolitica/",        # pagina servizio
    "https://www.zincoplating.eu/qualita/",                                    # qualità / certificazioni
    "https://www.zincoplating.eu/contatti/",                                   # contatti (form + mappa)
    "https://www.zincoplating.eu/ambiente-e-sostenibilita/certificazioni-di-sistema-ambiente/",  # articolo (URL nuovo dal 23/12, M-10)
]
API = "https://www.googleapis.com/pagespeedonline/v5/runPagespeed?"
FIELD = {"LCP_ms": "LARGEST_CONTENTFUL_PAINT_MS", "INP_ms": "INTERACTION_TO_NEXT_PAINT",
         "CLS": "CUMULATIVE_LAYOUT_SHIFT_SCORE", "FCP_ms": "FIRST_CONTENTFUL_PAINT_MS", "TTFB_ms": "EXPERIMENTAL_TIME_TO_FIRST_BYTE"}
LAB = {"score": None, "LCP_ms": "largest-contentful-paint", "CLS": "cumulative-layout-shift",
       "TBT_ms": "total-blocking-time", "FCP_ms": "first-contentful-paint", "SI_ms": "speed-index",
       "TTFB_ms": "server-response-time", "peso_KB": "total-byte-weight"}


def run_local(url, strategy):
    """Lighthouse in locale (stesso motore di PSI, solo laboratorio): usato se l'API non ha quota."""
    out = os.path.join(os.environ.get("TEMP", "."), "lh_tmp.json")
    preset = " --preset=desktop" if strategy == "desktop" else ""
    # versione fissata: i confronti prima/dopo devono usare lo stesso motore della misura del 14/12
    subprocess.run(f'npx -y lighthouse@12.8.2 "{url}" --only-categories=performance --output=json --output-path="{out}" '
                   f'--quiet --locale=it --chrome-flags="--headless=new"{preset}', shell=True, check=True)
    return {"lighthouseResult": json.load(open(out, encoding="utf-8"))}


def run(url, strategy):
    if os.environ.get("LH_LOCAL"):
        return run_local(url, strategy)
    q = urllib.parse.urlencode({"url": url, "strategy": strategy, "category": "performance", "locale": "it"})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(API + q, timeout=180) as r:
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            if e.code != 429 and e.code < 500:
                raise
            time.sleep(30 * (attempt + 1))  # quota/errore temporaneo: attendo e riprovo
    raise RuntimeError(f"PSI non disponibile per {url}")


def lab(d):
    a = d["lighthouseResult"]["audits"]
    out = {"score": round(d["lighthouseResult"]["categories"]["performance"]["score"] * 100)}
    for k, aid in LAB.items():
        if aid:
            v = a[aid]["numericValue"]
            out[k] = round(v / 1024) if k == "peso_KB" else (round(v, 3) if k == "CLS" else round(v))
    return out


def field(d, key):
    le = d.get(key) or {}
    m = le.get("metrics") or {}
    out = {f"campo_{k}": (m[v]["percentile"] / 100 if k == "CLS" else m[v]["percentile"]) if v in m else "" for k, v in FIELD.items()}
    out["campo_esito"] = le.get("overall_category", "nessun dato")
    return out


def problems(d):
    a = d["lighthouseResult"]["audits"]
    out = []
    for k, v in a.items():
        sav = (v.get("metricSavings") or {})
        ms = (v.get("details") or {}).get("overallSavingsMs") or sav.get("LCP") or sav.get("FCP") or 0
        kb = ((v.get("details") or {}).get("overallSavingsBytes") or 0) / 1024
        if v.get("score") is not None and v["score"] < 0.9 and (ms > 0 or kb > 0):
            out.append({"audit": k, "titolo": v["title"], "risparmio_ms": round(ms), "risparmio_KB": round(kb)})
    lcp = (a.get("largest-contentful-paint-element", {}).get("details") or {}).get("items") or []
    node = ""
    try:
        node = lcp[0]["items"][0]["node"]["snippet"]
    except (KeyError, IndexError, TypeError):
        pass
    return sorted(out, key=lambda x: -x["risparmio_ms"]), node


def main(outdir, reps):
    os.makedirs(outdir, exist_ok=True)
    rows, detail = [], {}
    for url in PAGES:
        for strategy in ("mobile", "desktop"):
            runs = [run(url, strategy) for _ in range(reps)]
            labs = [lab(r) for r in runs]
            med = {k: statistics.median(x[k] for x in labs) for k in labs[0]}
            mid = runs[[x["score"] for x in labs].index(sorted(x["score"] for x in labs)[len(labs) // 2])]
            row = {"url": url, "dispositivo": strategy, "test": reps,
                   "data": time.strftime("%Y-%m-%d %H:%M"), **{f"lab_{k}": v for k, v in med.items()},
                   **field(mid, "loadingExperience"),
                   **{f"origine_{k}": v for k, v in field(mid, "originLoadingExperience").items()}}
            rows.append(row)
            probs, node = problems(mid)
            detail[f"{strategy} {url}"] = {"lcp_element": node, "problemi": probs[:12]}
            print(strategy, url, "score", [x["score"] for x in labs], "LCP", med["LCP_ms"], "campo:", row["campo_esito"], flush=True)
    with open(os.path.join(outdir, "pagespeed.csv"), "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, list(rows[0]), delimiter=";")
        w.writeheader()
        w.writerows(rows)
    json.dump(detail, open(os.path.join(outdir, "pagespeed_problemi.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 3)
