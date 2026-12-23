"""Verifica di tutte le modifiche IT (M-01...M-08; M-09 ha il suo `apply_dubbi_a.py check`).
Per ogni modifica controlla il valore salvato in WordPress (quello che vede l'Editore) e, dove si vede, il sito pubblicato.
Uso (radice del progetto, WP_COOKIES di una sessione `wp.py login`): python tools/verifica_completa.py"""
import html as H, json, os, re, sys, time, urllib.error, urllib.request
sys.path.insert(0, "tools")
import wp
import fix_links as FL
from apply_dubbi_a import SEO as SEO_A

OUT = f"scans/{__import__('datetime').date.today()}_verifica-completa"  # una cartella per giorno
res = []


def ok(m, obj, cond, det=""):
    res.append({"modifica": m, "oggetto": obj, "ok": bool(cond), "dettaglio": det})


def live(url):
    req = urllib.request.Request(f"{url}?v={int(time.time())}", headers={"User-Agent": "Mozilla/5.0"})
    return urllib.request.urlopen(req, timeout=90).read().decode("utf-8", "replace")


def norm(s):
    s = H.unescape(re.sub(r"<[^>]+>", " ", s or "")).replace("’", "'").replace("‘", "'")
    return re.sub(r"\s+", " ", s).strip()


items = {}
for t in ("pages", "posts"):
    for p in wp.get_all(f"/wp/v2/{t}?context=edit&status=publish"):
        items[p["id"]] = (t, p)
by_link = {p["link"].rstrip("/"): pid for pid, (t, p) in items.items()}
raw = lambda pid: items[pid][1]["content"]["raw"]

# M-01: ogni link interno delle pagine corrette risponde 200 senza redirect; le pagine EN puntano a pagine EN;
# i link puntuali vecchi sono assenti e i nuovi presenti
class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None


_op, _codes = urllib.request.build_opener(_NoRedirect), {}


def code(url):
    if url not in _codes:
        try:
            _codes[url] = _op.open(urllib.request.Request(url, method="HEAD", headers={"User-Agent": "Mozilla/5.0"}), timeout=60).status
        except urllib.error.HTTPError as e:
            _codes[url] = e.code
    return _codes[url]


for pid in sorted(set(FL.CARD_PAGES) | set(FL.EXACT)):
    links = set(re.findall(r'(?:link|link_url|href)="(https://www\.zincoplating\.eu/[^"#]*)"', raw(pid)))
    broken = sorted(f"{u} -> {code(u)}" for u in links if code(u) != 200)
    shown = live(items[pid][1]["link"])  # sezioni con render_logics "solo amministratore" non arrivano ai visitatori
    en_to_it = sorted(u for u in links if "/en/" in items[pid][1]["link"] and "/wp-content/" not in u and "/en/" not in u
                      and f'"{u}"' in shown)
    bad = [o for o, n, _ in FL.EXACT.get(pid, []) if o in raw(pid) or n not in raw(pid)]
    ok("M-01 link interni", f"{items[pid][1]['link']} ({len(links)} link)", not broken and not en_to_it and not bad,
       f"non 200: {broken} | EN->IT: {en_to_it} | puntuali: {bad}")

# M-02: categorie e tag demo eliminati
demo = {"architecture", "buildings", "construction", "engineering", "marketing", "news", "uncategorized",
        "honored", "house-building", "how-to-build", "marketing-plan"}
left = {x["slug"] for tx in ("categories", "tags") for x in wp.get_all(f"/wp/v2/{tx}?_fields=slug")} & demo
ok("M-02 tassonomie demo", "categorie e tag", not left, str(left))

# M-03/M-04 (+A1/A2): title, meta, frase chiave Yoast; M-06: H1. Valori salvati + sito pubblicato
mc = [s for s in json.load(open("docs/fase2/mc_seo_strutturato.json", encoding="utf-8")) if s.get("url")]
for s in mc:
    if "privacy-policy" in s["url"]:
        continue  # serve l'Amministratore (manage_privacy_options), escluso dal lavoro dell'Editore
    url = s["url"]
    pid = by_link.get(url.rstrip("/"))
    if pid is None:  # B5 (23/12): articoli spostati di categoria, il vecchio indirizzo risponde 301 al nuovo
        url = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=60).geturl()
        pid = by_link.get(url.rstrip("/"))
    if pid is None:
        ok("M-04 title/meta", s["url"], False, "pagina non trovata via REST"); continue
    d = dict(wp.read_form(pid)[0])
    title = SEO_A.get(pid, {}).get("yoast_wpseo_title") or s.get("title")
    meta = s.get("meta") or s.get("meta_keep")
    kw = SEO_A.get(pid, {}).get("yoast_wpseo_focuskw") or next(
        (m.group(1) for t in s.get("tech", []) for m in [re.search(r"Impostare “([^”]+)” come parola chiave principale", t)] if m), None)
    h = live(url)
    if title:
        lt = H.unescape(re.search(r"<title>(.*?)</title>", h, re.S).group(1)).strip()
        ok("M-04 title", s["url"], H.unescape(d.get("yoast_wpseo_title", "")) == title and lt == title,
           f"WordPress: {d.get('yoast_wpseo_title')!r} | sito: {lt!r} | MC: {title!r}")
    if meta:
        lm = [H.unescape(x) for x in re.findall(r'<meta name="description" content="([^"]*)"', h)]
        fus = d.get("_fusion[meta_description]")
        ok("M-04 meta description", s["url"],
           H.unescape(d.get("yoast_wpseo_metadesc", "")) == meta and lm and all(x == meta for x in lm) and fus in (None, meta),
           f"WordPress Yoast: {d.get('yoast_wpseo_metadesc')!r} | Avada: {fus!r} | sito ({len(lm)} tag): {lm}")
    if kw:
        ok("M-04 frase chiave", s["url"], d.get("yoast_wpseo_focuskw") == kw, f"{d.get('yoast_wpseo_focuskw')!r} attesa {kw!r}")
    if s.get("h1"):
        h1s = re.findall(r"<h1\b[^>]*>(.*?)</h1>", h, re.S)
        ok("M-06 H1", s["url"], any(norm(x).casefold() == norm(s["h1"]).casefold() for x in h1s)
           and not any("<h1" in x for x in h1s), f"H1 sul sito: {[norm(x) for x in h1s]} | MC: {s['h1']!r}")

def norm_t(t): return re.sub(r"\s", "", re.sub(r"<[^>]+>", "", H.unescape(t)))


# M-05: correzioni di testo (lista FIX letta da apply_text_fixes.py senza eseguirlo)
ns = {}
exec(open("tools/apply_text_fixes.py", encoding="utf-8").read().split("\nout_dir, dry")[0], ns)
for f in ns["FIX"]:
    pid, old, new = f[0], f[1], f[2]
    r = raw(pid)
    if len(f) > 3:
        cond = re.search(old, r) is None
    else:
        # senza tag: dal 23/12 (M-11) dentro alcune frasi ci sono link interni
        cond = (new in r or norm_t(new) in norm_t(r)) and (old in new or old not in r)
    ok("M-05 testo", f"{items[pid][1]['link']} | {norm(new)[:70]}", cond, f"da {old[:80]!r}")
for pid, (a, b) in ns["TITLES"].items():
    t = items[pid][1]["title"]["raw"]
    ok("M-05 titolo articolo", items[pid][1]["link"], b in t and a not in t, t)

# M-07 e M-08
r = raw(1577)
ok("M-07 pulsanti Where We Are", items[1577][1]["link"], "/get-quote/" not in r and "/work/" not in r and "/en/contact-us/" in r)
r = raw(1575)
ok("M-08 Contact Us", items[1575][1]["link"], "zincplating" not in r.lower() and "Mon–Fri 9.00–18.00" in r and "Lun–Ven" not in r)

os.makedirs(OUT, exist_ok=True)
json.dump(res, open(f"{OUT}/report.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for m in dict.fromkeys(x["modifica"] for x in res):
    g = [x for x in res if x["modifica"] == m]
    print(f"{m}: {sum(x['ok'] for x in g)}/{len(g)} OK")
for x in res:
    if not x["ok"]:
        print("  NO", x["modifica"], x["oggetto"], "->", x["dettaglio"][:400])
