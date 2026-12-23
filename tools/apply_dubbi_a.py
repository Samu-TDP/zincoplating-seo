"""Dubbi A1-A6 sul documento di MC, decisi il 22/12 (docs/fase2/dubbi-mc.md).
Uso (con WP_COOKIES di una sessione aperta da `wp.py login`):
  python tools/apply_dubbi_a.py content [id,id]   alt nei blocchi Immagine/Carosello e carosello Antifriction -> immagine fissa
  python tools/apply_dubbi_a.py media             alt della Libreria Media
  python tools/apply_dubbi_a.py seo               frase chiave e title Yoast
  python tools/apply_dubbi_a.py check             verifica sul sito pubblicato
Ogni modifica salva prima un backup in scans/2026-12-22_fase2-dubbiA/ e poi rilegge il valore salvato."""
import json, os, re, sys, time, urllib.request
import wp

MD = open("docs/fase2/SEO_Zincoplating.md", encoding="utf-8").read().splitlines()
OUT = "scans/2026-12-22_fase2-dubbiA"
SITE = "https://www.zincoplating.eu"


def mc(line):
    """Testo alt="..." alla riga indicata del documento di MC."""
    t = re.search(r'alt="([^"]+)"', MD[line - 1]).group(1)
    assert not re.search(r'[\[\]"]', t), t  # romperebbe lo shortcode
    return t


def mc_title(line):
    return re.search(r"\*\*Tag title facoltativo\*\* (.+)", MD[line - 1]).group(1).replace("\\|", "|").strip()


# A5/A6: alt propri del blocco Immagine (schede): pagina -> {id media: riga MC}
FRAME = {1470: {3355: 51, 3342: 59},                       # home IT
         1556: {3429: 125, 3432: 129, 3410: 131, 3403: 133},  # home EN
         9: {3347: 1211, 3351: 1215},                      # /trattamenti/
         1564: {3392: 1259, 3402: 1263, 3423: 1267}}       # /en/treatments/
# A6: alt per singola foto nel carosello della pagina inglese dell'alluminio
CAROUSEL = {1589: {3392: 1571, 3394: 1573, 3393: 1575}}
# A5: foto inserita nel testo di un articolo (alt copiato al momento dell'inserimento, non segue la Libreria)
INTEXT = {3849: {3331: 1049}}
# A3: carosello con una sola foto -> immagine fissa
STATIC = (1529, 1597)
# A5/A6: alt della Libreria Media (uno per foto, usato dove il blocco non ha un alt proprio)
MEDIA = {3355: 1193, 3429: 1245, 3342: 1201, 3403: 1253, 3410: 1251, 3432: 1249, 3331: 373, 3332: 375,
         3351: 439, 3423: 479, 3347: 871, 3402: 901, 3392: 1547, 3394: 1549, 3393: 1551}
# A1/A2: campi Yoast
SEO = {15: {"yoast_wpseo_focuskw": "contatti zincoplating"},
       1499: {"yoast_wpseo_title": mc_title(1359)},
       1585: {"yoast_wpseo_title": mc_title(1609)}}


def ids(img):
    """Id della foto, piu' quello della versione leggera che l'ha sostituita il 23/12 (apply_immagini.py)."""
    f = "scans/2026-12-23_fase2-immagini/mappa.json"
    m = json.load(open(f, encoding="utf-8")) if os.path.exists(f) else {}
    return f"(?:{img}|{m[str(img)]['id']})" if str(img) in m else str(img)


def set_alt(raw, tag, img, text):
    pat = r"\[" + tag + r'\b[^\]]*image_id="' + ids(img) + r'(?:\|[^"]*)?"[^\]]*\]'

    def f(m):
        t = re.sub(r'\salt="[^"]*"', "", m.group(0))
        return t.replace(" image_id=", f' alt="{text}" image_id=', 1)
    return re.subn(pat, f, raw)


def to_static(raw):
    def f(m):
        blk = m.group(0)
        items = re.findall(r"\[fusion_image\b[^\]]*\]", blk)
        assert len(items) == 1, blk[:200]

        def a(k, s=blk):
            x = re.search(r"\b" + k + r'="([^"]*)"', s)
            return x.group(1) if x else ""
        extra = "".join(f' {k}="{a(k)}"' for k in ("margin_right", "margin_left") if a(k))
        # margin_bottom: rende lo spazio che il carosello lasciava sotto la foto (controllo visivo del 22/12)
        return (f'[fusion_imageframe image_id="{a("image_id", items[0]).split("|")[0]}|full" hide_on_mobile="{a("hide_on_mobile")}"'
                f' lightbox="no" linktarget="_self" align="none" bordersize="{a("border_width") or 0}"'
                f' bordercolor="{a("border_color")}" margin_bottom="40px"{extra}]{a("image", items[0])}[/fusion_imageframe]')
    return re.subn(r"\[fusion_images\b.*?\[/fusion_images\]", f, raw, flags=re.S)


def do_content(only):
    for pid in sorted(set(FRAME) | set(CAROUSEL) | set(STATIC)):
        if only and pid not in only:
            continue
        _, _, p = wp.rest("GET", f"/wp/v2/pages/{pid}?context=edit")
        raw = new = p["content"]["raw"]
        log = []
        for img, line in FRAME.get(pid, {}).items():
            new, n = set_alt(new, "fusion_imageframe", img, mc(line)); log.append(("immagine", img, line, n))
        for img, line in CAROUSEL.get(pid, {}).items():
            new, n = set_alt(new, "fusion_image", img, mc(line)); log.append(("carosello", img, line, n))
        if pid in STATIC:
            new, n = to_static(new); log.append(("carosello->immagine fissa", None, None, n))
        assert all(x[3] >= 1 for x in log), (pid, log)
        if new == raw:
            print(pid, "niente da cambiare"); continue
        json.dump({"id": pid, "content_raw": raw}, open(f"{OUT}/contenuto_prima_{pid}.json", "w", encoding="utf-8"), ensure_ascii=False)
        st, _, _ = wp.rest("POST", f"/wp/v2/pages/{pid}", {"content": new})
        _, _, p2 = wp.rest("GET", f"/wp/v2/pages/{pid}?context=edit")
        print(pid, st, "salvato" if p2["content"]["raw"] == new else "ATTENZIONE: contenuto diverso", log)


def do_intext():
    for pid, m in INTEXT.items():
        _, _, p = wp.rest("GET", f"/wp/v2/posts/{pid}?context=edit")
        raw = new = p["content"]["raw"]
        for img, line in m.items():
            new, n = re.subn(r'(<img\b[^>]*\bwp-image-' + str(img) + r'\b[^>]*\salt=")[^"]*(")', lambda x: x.group(1) + mc(line) + x.group(2), new)
            assert n == 1, (pid, img, n)
        if new == raw:
            print(pid, "niente da cambiare"); continue
        json.dump({"id": pid, "content_raw": raw}, open(f"{OUT}/contenuto_prima_{pid}.json", "w", encoding="utf-8"), ensure_ascii=False)
        st, _, _ = wp.rest("POST", f"/wp/v2/posts/{pid}", {"content": new})
        _, _, p2 = wp.rest("GET", f"/wp/v2/posts/{pid}?context=edit")
        print(pid, st, "salvato" if p2["content"]["raw"] == new else "ATTENZIONE: contenuto diverso")


def do_media():
    prima = {}
    for img, line in MEDIA.items():
        _, _, m = wp.rest("GET", f"/wp/v2/media/{img}?context=edit&_fields=alt_text")
        prima[img] = m["alt_text"]
        if m["alt_text"] == mc(line):
            continue
        json.dump(prima, open(f"{OUT}/media_prima.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        wp.rest("POST", f"/wp/v2/media/{img}", {"alt_text": mc(line)})
        _, _, m2 = wp.rest("GET", f"/wp/v2/media/{img}?context=edit&_fields=alt_text")
        print(img, "ok" if m2["alt_text"] == mc(line) else "ATTENZIONE", "| prima:", m["alt_text"])


def do_seo():
    for pid, o in SEO.items():
        fields, _ = wp.read_form(pid)
        d = dict(fields)
        o = {k: v for k, v in o.items() if d.get(k) != v}
        if not o:
            print(pid, "niente da cambiare"); continue
        json.dump({"id": pid, "prima": {k: d.get(k) for k in o}}, open(f"{OUT}/seo_prima_{pid}.json", "w", encoding="utf-8"), ensure_ascii=False)
        _, _, p = wp.rest("GET", f"/wp/v2/pages/{pid}?context=edit")
        wp.save_form(pid, p["content"]["raw"], o)
        after = dict(wp.read_form(pid)[0])
        _, _, p2 = wp.rest("GET", f"/wp/v2/pages/{pid}?context=edit")
        print(pid, {k: (d.get(k), after.get(k)) for k in o}, "contenuto invariato" if p2["content"]["raw"] == p["content"]["raw"] else "ATTENZIONE contenuto")


def live(url):
    req = urllib.request.Request(f"{url}?v={int(time.time())}", headers={"User-Agent": "Mozilla/5.0"})
    return urllib.request.urlopen(req, timeout=60).read().decode("utf-8", "replace")


def alts(html, img):
    """Alt di tutte le <img> che mostrano il file della foto `img`."""
    src = json.load(urllib.request.urlopen(f"{SITE}/wp-json/wp/v2/media/{img}?_fields=source_url", timeout=60))["source_url"]
    stem = "/" + src.rsplit("/", 1)[1].rsplit(".", 1)[0]
    return [re.search(r'\salt="([^"]*)"', t).group(1) if re.search(r'\salt="', t) else None
            for t in re.findall(r"<img\b[^>]*>", html) if stem + "." in t or stem + "-" in t]


def do_check():
    import html as H
    links = {}

    def page(pid):
        if pid not in links:
            links[pid] = wp.rest("GET", f"/wp/v2/pages/{pid}?_fields=link")[2]["link"]
        return links[pid]
    ok = True
    exp = {}  # (pagina, foto) -> alt atteso
    for pid, m in list(FRAME.items()) + list(CAROUSEL.items()):
        for img, line in m.items():
            exp[(pid, img)] = mc(line)
    lib = {2554: (3331, 3332), 1497: (3351,), 1571: (3423,), 1529: (3347,), 1597: (3402,), 9: (3355, 3342),
           1564: (3429, 3432, 3410, 3403), 2382: (3392, 3393, 3394)}
    for pid, imgs in lib.items():
        for img in imgs:
            exp.setdefault((pid, img), mc(MEDIA[img]))
    cache = {}
    for (pid, img), want in sorted(exp.items()):
        html = cache.setdefault(pid, live(page(pid)))
        got = [H.unescape(a) if a is not None else None for a in alts(html, img)]
        good = bool(got) and all(a == want for a in got)
        ok &= good
        print("OK " if good else "NO ", page(pid), img, f"{len(got)} img", "" if good else f"-> {got} atteso: {want}")
    for pid in STATIC:
        html = cache.setdefault(pid, live(page(pid)))
        n = html.count("fusion-image-carousel")
        print("OK " if n == 0 else "NO ", page(pid), "caroselli rimasti:", n)
        ok &= n == 0
    for pid, m in INTEXT.items():
        url = wp.rest("GET", f"/wp/v2/posts/{pid}?_fields=link")[2]["link"]
        h = live(url)
        for img, line in m.items():
            got = [H.unescape(a or "") for a in alts(h, img)]
            good = bool(got) and all(a == mc(line) for a in got)
            print("OK " if good else "NO ", url, img, f"{len(got)} img", "" if good else got)
            ok &= good
    for pid, o in SEO.items():
        if "yoast_wpseo_title" in o:
            t = H.unescape(re.search(r"<title>(.*?)</title>", live(page(pid)), re.S).group(1))
            print("OK " if t == o["yoast_wpseo_title"] else "NO ", page(pid), "title:", t)
            ok &= t == o["yoast_wpseo_title"]
        else:
            v = dict(wp.read_form(pid)[0]).get("yoast_wpseo_focuskw")
            print("OK " if v == o["yoast_wpseo_focuskw"] else "NO ", page(pid), "frase chiave:", v)
            ok &= v == o["yoast_wpseo_focuskw"]
    print("TUTTO OK" if ok else "CI SONO ERRORI")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    cmd = sys.argv[1]
    only = {int(x) for x in sys.argv[2].split(",")} if len(sys.argv) > 2 else set()
    {"content": lambda: do_content(only), "intext": do_intext, "media": do_media, "seo": do_seo, "check": do_check}[cmd]()
