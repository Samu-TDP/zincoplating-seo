"""Crawler SEO minimo (stile Screaming Frog) per https://www.zincoplating.eu/.

Visita le pagine HTML interne partendo da home + sitemap, segue i link e registra
per ogni link: pagina sorgente, destinazione, testo del link, codice HTTP, catena
di redirect. Per ogni pagina: title, meta description, canonical, robots, H1-H3,
immagini senza alt. Solo libreria standard.

Uso:  python crawl.py <cartella_output>        (es. ../scans/2026-12-13)
      python crawl.py --selftest
"""
import concurrent.futures as cf
import csv
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import defaultdict
from html.parser import HTMLParser

START = "https://www.zincoplating.eu/"
HOSTS = {"www.zincoplating.eu", "zincoplating.eu"}
UA = "Mozilla/5.0 (compatible; JEToP-SEO-audit/1.0)"
SKIP = re.compile(r"/(wp-admin|wp-login\.php|wp-json|feed|xmlrpc\.php)|[?&](replytocom|s)=")
PAGE_EXT = re.compile(r"\.(jpe?g|png|gif|webp|svg|pdf|zip|docx?|xlsx?|mp4|css|js|ico|woff2?)$", re.I)


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None


OPENER = urllib.request.build_opener(NoRedirect)


def fetch(url, read=False):
    """Una richiesta senza seguire i redirect. -> (status, location, content_type, body, secondi)"""
    t = time.time()
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/html,*/*"})
    try:
        with OPENER.open(req, timeout=30) as r:
            body = r.read().decode("utf-8", "replace") if read else ""
            return r.status, None, r.headers.get("Content-Type", ""), body, time.time() - t
    except urllib.error.HTTPError as e:
        return e.code, e.headers.get("Location"), e.headers.get("Content-Type", ""), "", time.time() - t
    except Exception as e:  # timeout, DNS, SSL...
        return 0, None, "", f"ERRORE {type(e).__name__}: {e}", time.time() - t


def resolve(url):
    """Segue i redirect a mano: -> (catena [(url, codice)], url finale, codice finale)"""
    chain, cur = [], url
    for _ in range(10):
        st, loc, *_ = fetch(cur)
        chain.append((cur, st))
        if st in (301, 302, 303, 307, 308) and loc:
            cur = urllib.parse.urljoin(cur, loc)
            continue
        return chain, cur, st
    return chain, cur, -1  # loop di redirect


def norm(base, href):
    href = (href or "").strip()
    if not href or href.startswith(("#", "mailto:", "tel:", "javascript:", "data:", "whatsapp:")):
        return None
    u = urllib.parse.urldefrag(urllib.parse.urljoin(base, href))[0]
    return u if u.startswith("http") else None


def internal(u):
    return urllib.parse.urlparse(u).hostname in HOSTS


class Page(HTMLParser):
    def __init__(self, url):
        super().__init__(convert_charrefs=True)
        self.url, self.links, self.imgs = url, [], []
        self.title, self.descs, self.canon, self.robots, self.hreflang = "", [], [], [], []
        self.heads, self.ldjson = [], []
        self._a = self._h = self._t = self._ld = None

    def handle_starttag(self, tag, at):
        a = dict(at)
        if tag == "a":
            self._a = [a.get("href"), ""]
        elif tag == "img":
            src = a.get("src") or a.get("data-orig-src") or a.get("data-src")
            self.imgs.append((norm(self.url, src), a.get("alt")))
        elif tag == "meta" and (a.get("name") or "").lower() == "description":
            self.descs.append(a.get("content", ""))
        elif tag == "meta" and (a.get("name") or "").lower() == "robots":
            self.robots.append(a.get("content", ""))
        elif tag == "link" and a.get("rel") == "canonical":
            self.canon.append(a.get("href"))
        elif tag == "link" and a.get("rel") == "alternate" and a.get("hreflang"):
            self.hreflang.append(a.get("hreflang"))
        elif tag in ("h1", "h2", "h3"):
            self._h = [tag, ""]
        elif tag == "title":
            self._t = ""
        elif tag == "script" and a.get("type") == "application/ld+json":
            self._ld = ""

    def handle_data(self, d):
        if self._a is not None:
            self._a[1] += d
        if self._h is not None:
            self._h[1] += d
        if self._t is not None:
            self._t += d
        if self._ld is not None:
            self._ld += d

    def handle_endtag(self, tag):
        if tag == "a" and self._a:
            u = norm(self.url, self._a[0])
            if u:
                self.links.append((u, " ".join(self._a[1].split())[:100]))
            self._a = None
        elif tag in ("h1", "h2", "h3") and self._h:
            self.heads.append((self._h[0], " ".join(self._h[1].split())[:120]))
            self._h = None
        elif tag == "title" and self._t is not None:
            self.title, self._t = " ".join(self._t.split()), None
        elif tag == "script" and self._ld is not None:
            self.ldjson.append(self._ld)
            self._ld = None


def sitemap_urls():
    urls, todo = set(), [START + "sitemap_index.xml"]
    while todo:
        st, _, _, body, _ = fetch(todo.pop(), read=True)
        for loc in re.findall(r"<loc>\s*([^<]+?)\s*</loc>", body):
            (todo.append(loc) if loc.endswith(".xml") else urls.add(loc))
    return urls


def schema_types(blocks):
    out = []
    for b in blocks:
        try:
            d = json.loads(b)
        except ValueError:
            out.append("JSON-NON-VALIDO")
            continue
        for n in (d.get("@graph") or [d]) if isinstance(d, dict) else d:
            t = n.get("@type")
            out += t if isinstance(t, list) else [t]
    return out


def crawl(outdir):
    os.makedirs(outdir, exist_ok=True)
    smap = sitemap_urls()
    queue, seen, pages, edges = [START] + sorted(smap), set(), {}, []
    while queue:
        batch = [u for u in dict.fromkeys(queue) if u not in seen]
        queue = []
        seen.update(batch)
        with cf.ThreadPoolExecutor(4) as ex:  # 4 richieste in parallelo: rispettoso verso l'hosting
            for u, res in zip(batch, ex.map(lambda u: fetch(u, read=True), batch)):
                st, loc, ctype, body, secs = res
                pages[u] = {"url": u, "status": st, "location": loc, "secs": round(secs, 2), "bytes": len(body)}
                if st != 200 or "text/html" not in ctype:
                    continue
                p = Page(u)
                p.feed(body)
                h = [x for x in p.heads]
                pages[u].update({
                    "title": p.title, "title_len": len(p.title), "n_desc": len(p.descs),
                    "desc": p.descs[0] if p.descs else "", "desc_len": len(p.descs[0]) if p.descs else 0,
                    "canonical": " | ".join(c or "" for c in p.canon), "robots": " | ".join(p.robots),
                    "hreflang": ",".join(p.hreflang),
                    "n_h1": sum(1 for t, _ in h if t == "h1"), "h1": " | ".join(x for t, x in h if t == "h1"),
                    "n_h2": sum(1 for t, _ in h if t == "h2"), "n_h3": sum(1 for t, _ in h if t == "h3"),
                    "img_total": len(p.imgs), "img_no_alt": sum(1 for _, a in p.imgs if a is None),
                    "img_empty_alt": sum(1 for _, a in p.imgs if a == ""),
                    "schema": ",".join(sorted(set(map(str, schema_types(p.ldjson))))),
                    "in_sitemap": u in smap,
                })
                for t, txt in p.links:
                    edges.append({"source": u, "target": t, "anchor": txt, "kind": "a"})
                    if internal(t) and not SKIP.search(t) and not PAGE_EXT.search(urllib.parse.urlparse(t).path) and t not in seen:
                        queue.append(t)
                for src, alt in p.imgs:
                    if src:
                        edges.append({"source": u, "target": src, "anchor": f"[img alt={alt!r}]"[:100], "kind": "img"})

    # verifica di ogni destinazione unica (interna ed esterna)
    targets = sorted({e["target"] for e in edges if not SKIP.search(e["target"])})
    status = {}
    with cf.ThreadPoolExecutor(6) as ex:
        for t, (chain, final, st) in zip(targets, ex.map(resolve, targets)):
            status[t] = {"status": chain[0][1], "final": final, "final_status": st,
                         "hops": len(chain) - 1, "chain": " -> ".join(f"{c}" for _, c in chain)}

    n_pages_html = sum(1 for p in pages.values() if "title" in p)
    seen_on = defaultdict(set)
    for e in edges:
        seen_on[(e["target"], e["kind"])].add(e["source"])
    for e in edges:
        s = status.get(e["target"], {"status": "skip", "final": "", "final_status": "", "hops": 0, "chain": ""})
        e.update(s)
        e["internal"] = internal(e["target"])
        e["sitewide"] = len(seen_on[(e["target"], e["kind"])]) >= 0.8 * n_pages_html  # menu/footer

    def dump(name, rows, cols):
        with open(os.path.join(outdir, name), "w", newline="", encoding="utf-8-sig") as f:
            w = csv.DictWriter(f, cols, extrasaction="ignore", delimiter=";")
            w.writeheader()
            w.writerows(rows)

    pcols = ["url", "status", "location", "secs", "bytes", "in_sitemap", "title", "title_len", "n_desc", "desc", "desc_len",
             "canonical", "robots", "hreflang", "n_h1", "h1", "n_h2", "n_h3", "img_total", "img_no_alt", "img_empty_alt", "schema"]
    dump("pagine.csv", sorted(pages.values(), key=lambda p: p["url"]), pcols)
    ecols = ["source", "target", "anchor", "kind", "internal", "sitewide", "status", "final_status", "hops", "chain", "final"]
    dump("link_tutti.csv", edges, ecols)
    broken = [e for e in edges if e["final_status"] not in (200, "") or e["status"] == 0]
    dump("link_rotti.csv", broken, ecols)
    dump("link_con_redirect.csv", [e for e in edges if e["internal"] and e["hops"] > 0 and e not in broken], ecols)
    dump("sitemap_non_200.csv", [{"url": u, **status.get(u, {}), "pag": pages.get(u, {}).get("status")}
                                for u in sorted(smap) if pages.get(u, {}).get("status") != 200], ["url", "pag", "chain", "final"])
    linked = {e["target"] for e in edges if e["internal"]}
    dump("sitemap_orfane.csv", [{"url": u} for u in sorted(smap) if u not in linked], ["url"])
    print(f"pagine visitate: {len(pages)} (HTML 200: {n_pages_html}) | link: {len(edges)} | destinazioni uniche: {len(targets)}")
    print(f"link rotti (occorrenze): {len(broken)} | sitemap URL: {len(smap)}")


def selftest():
    p = Page("https://www.zincoplating.eu/a/")
    p.feed('<title> T </title><meta name="description" content="d"><h1>Uno</h1><h2>Due</h2>'
           '<a href="../b/#x">Vai <b>qui</b></a><a href="mailto:x@y">m</a><img src="/i.jpg"><img src="/j.jpg" alt="">'
           '<script type="application/ld+json">{"@graph":[{"@type":"Organization"}]}</script>')
    assert p.title == "T" and p.descs == ["d"], p.title
    assert p.links == [("https://www.zincoplating.eu/b/", "Vai qui")], p.links
    assert p.heads == [("h1", "Uno"), ("h2", "Due")]
    assert p.imgs == [("https://www.zincoplating.eu/i.jpg", None), ("https://www.zincoplating.eu/j.jpg", "")]
    assert schema_types(p.ldjson) == ["Organization"]
    assert internal("https://zincoplating.eu/x") and not internal("https://example.com/")
    print("selftest ok")


if __name__ == "__main__":
    selftest() if sys.argv[1] == "--selftest" else crawl(sys.argv[1])
