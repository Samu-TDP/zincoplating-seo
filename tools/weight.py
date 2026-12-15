"""Misura di base delle prestazioni senza browser (complementare a PageSpeed/Lighthouse).

Per ogni pagina: TTFB mediano su 3 richieste, peso HTML, numero e peso delle risorse
(CSS, JS, immagini) referenziate nell'HTML, compressione, immagini più pesanti.
Uso: python weight.py <cartella_output>
"""
import csv
import json
import os
import re
import statistics
import sys
import time
import urllib.parse
import urllib.request

from psi import PAGES

UA = {"User-Agent": "Mozilla/5.0", "Accept-Encoding": "gzip, br"}


def ttfb(url):
    t = time.time()
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
        r.read(1)
        first = time.time() - t
        return first, r.headers.get("Content-Encoding", "nessuna")


def size(url, cache={}):
    if url not in cache:
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}, method="HEAD")
            with urllib.request.urlopen(req, timeout=30) as r:
                cache[url] = int(r.headers.get("Content-Length") or 0)
        except Exception:
            cache[url] = 0
    return cache[url]


def main(outdir):
    rows, heavy = [], {}
    for url in PAGES:
        runs = [ttfb(url) for _ in range(3)]
        # HTML senza compressione: urllib non decomprime da solo le risposte gzip/br
        html = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}),
                                      timeout=30).read().decode("utf-8", "replace")
        res = {"css": set(re.findall(r'<link[^>]+rel=["\']stylesheet["\'][^>]+href=["\']([^"\']+)', html)),
               "js": set(re.findall(r'<script[^>]+src=["\']([^"\']+)', html)),
               "img": set(re.findall(r'<img[^>]+(?:data-orig-src|src)=["\'](https?://[^"\']+)', html))}
        head = html.split("</head>")[0]
        blocking = len(re.findall(r'<link[^>]+rel=["\']stylesheet', head)) + len(
            [s for s in re.findall(r"<script[^>]+src=[^>]+>", head) if "async" not in s and "defer" not in s])
        kb = {k: round(sum(size(urllib.parse.urljoin(url, u)) for u in v) / 1024) for k, v in res.items()}
        imgs = sorted(((size(u), u) for u in res["img"]), reverse=True)
        heavy[url] = [{"KB": round(s / 1024), "url": u} for s, u in imgs[:5]]
        rows.append({"url": url, "data": time.strftime("%Y-%m-%d %H:%M"), "TTFB_ms_mediana": round(statistics.median(r[0] for r in runs) * 1000),
                     "compressione_html": runs[0][1], "html_KB_non_compresso": round(len(html.encode()) / 1024),
                     "n_css": len(res["css"]), "css_KB": kb["css"], "n_js": len(res["js"]), "js_KB": kb["js"],
                     "n_img": len(res["img"]), "img_KB": kb["img"], "risorse_bloccanti_head": blocking,
                     "img_formati": ",".join(sorted({u.rsplit(".", 1)[-1].lower()[:4] for u in res["img"]})),
                     "img_lazy": len(re.findall(r'<img[^>]+loading=["\']lazy', html))})
        print(rows[-1], flush=True)
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "prestazioni_base.csv"), "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, list(rows[0]), delimiter=";")
        w.writeheader()
        w.writerows(rows)
    json.dump(heavy, open(os.path.join(outdir, "immagini_pesanti.json"), "w", encoding="utf-8"), indent=1)


if __name__ == "__main__":
    main(sys.argv[1])
