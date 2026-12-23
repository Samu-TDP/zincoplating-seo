"""Dubbi B1, B2, B3, B5 sul documento di MC, decisi il 23/12 (docs/fase2/dubbi-mc.md), piu' gli alt di MC
non ancora applicati, i titoli dei video e tre correzioni tecniche trovate nel controllo del 23/12.
Uso dalla cartella del progetto, con WP_COOKIES di una sessione aperta da `wp.py login`:
  python tools/apply_dubbi_b.py plan      cosa cambierebbe (non salva nulla)
  python tools/apply_dubbi_b.py media     alt della Libreria Media (uno per foto)
  python tools/apply_dubbi_b.py content   alt propri di pagina, titoli dei video, elementi rotti tolti
  python tools/apply_dubbi_b.py intext    alt delle foto inserite nel testo degli articoli
  python tools/apply_dubbi_b.py fallback  opzione "immagine di riserva" dello slider (src="Array")
  python tools/apply_dubbi_b.py cats      B5: categorie degli articoli + filtri degli elenchi
  python tools/apply_dubbi_b.py check     verifica sul sito pubblicato
Ogni modifica salva prima un backup in scans/2026-12-23_fase2-dubbiB/ e poi rilegge il valore salvato.
Abbinamento foto-testo fatto guardando le foto (tabella B1 di dubbi-mc.md), non per posizione."""
import html as H
import json, os, re, sys, time, urllib.error, urllib.request
import wp
from apply_dubbi_a import mc, set_alt, alts, ids, MEDIA as MEDIA_A

OUT = "scans/2026-12-23_fase2-dubbiB"
SITE = wp.SITE

# B2: foto inglesi senza testo di MC, tradotte dai testi italiani di MC della stessa foto (riga IT nel nome)
EN = {"en703": "Metal plates with ductile zinc-nickel coating resistant to corrosion and bending",
      "en709": "Mechanical screws and bolts with black zinc-nickel trivalent passivation",
      "en711": "Threaded bushings and cylinders treated with alkaline zinc-nickel anti-corrosion coating",
      "en791": "Metal components hanging on an industrial rack after zinc flake treatment",
      "en795": "Zinc flake coating applied with an electrostatic spray system",
      "en797": "Detail of a metal bracket and small parts coated in zinc flake with a uniform finish"}


def txt(ref):
    return EN[ref] if isinstance(ref, str) else mc(ref)


# Alt della Libreria (copertine, elenchi articoli, e ogni foto senza alt proprio di pagina): foto -> riga MC
LIB = {**MEDIA_A,
       # B1
       3321: 61, 3419: 135, 3341: 1683, 3420: 1711, 3343: 1195, 3399: 1247, 3325: 641, 3401: 671, 3361: 1197,
       3327: 1887, 3357: 1199, 3360: 795, 3318: 1499, 3426: 1961,
       # B3: copertine = testo "Articolo" di MC (3838: 1077 = 1105)
       3838: 1077, 3862: 1991, 3349: 1937, 3397: 1911, 3698: 1835, 2099: 1017,
       # foto usate in una sola pagina
       3346: 371, 3409: 403, 3407: 405, 3408: 407, 3366: 441, 3367: 443, 3424: 481, 3425: 483,
       3356: 571, 3395: 605, 3324: 643, 3400: 673, 3326: 703, 3314: 711, 3328: 709, 3359: 791, 3358: 797,
       3352: 1685, 3353: 1687, 3421: 1713, 3422: 1715, 3322: 1743, 3323: 1737, 3354: 1739,
       3404: 1781, 3405: 1775, 3406: 1777, 3431: "en795", 3335: 1497, 3334: 1501, 3427: 1525, 3428: 1521,
       3338: 1593, 3430: 1617, 3350: 1639, 3418: 1659, 3319: 1207,
       3333: 179, 3316: 177, 3317: 181, 3398: 245, 3396: 243,
       3340: 299, 3339: 301, 3320: 303, 3417: 337, 3416: 339, 3413: 335, 3414: 333,
       3436: "en709", 3435: 747, 3434: "en703", 3433: "en711", 3411: "en797", 3412: "en791",
       2565: 1437, 2564: 1439, 2563: 1441, 2560: 1443,
       # logo dell'intestazione e del piè di pagina (Layout Avada senza alt proprio: vale quello della Libreria);
       # 2199 compare anche nelle pagine inglesi: l'alt inglese (riga 113) richiede il Layout, quindi l'Amministratore
       2199: 39, 1605: 39}

# Testo voluto per ogni foto del contenuto di ogni pagina (pagina -> {foto: riga MC}).
# Dove differisce dalla Libreria, lo script mette un alt proprio nell'elemento Avada.
# 3348/3415 (Qualita', foto 2): nessun testo di MC, resta l'alt attuale (B2).
PAGE = {
    1470: {3355: 51, 3343: 53, 3361: 55, 3357: 57, 3342: 59, 3321: 61},
    1556: {3429: 125, 3399: 127, 3432: 129, 3410: 131, 3403: 133, 3419: 135},
    7: {3316: 177, 3333: 179, 3317: 181, 2563: 199, 2560: 201, 2565: 203, 2564: 205},
    1562: {3397: 241, 3396: 243, 3398: 245, 2563: 263, 2560: 265, 2565: 267, 2564: 269},
    1495: {3340: 299, 3339: 301, 3320: 303, 3349: 305},
    1569: {3414: 333, 3413: 335, 3417: 337, 3416: 339},
    2554: {3346: 371, 3331: 373, 3332: 375},
    2602: {3409: 403, 3407: 405, 3408: 407},
    1497: {3351: 439, 3366: 441, 3367: 443},
    1571: {3423: 479, 3424: 481, 3425: 483},
    1525: {3341: 567, 3325: 569, 3356: 571},
    1591: {3420: 601, 3401: 603, 3395: 605},
    1512: {3343: 639, 3325: 641, 3324: 643},
    1581: {3399: 669, 3401: 671, 3400: 673},
    1514: {3326: 703, 3327: 705, 3361: 707, 3328: 709, 3314: 711},
    1583: {3435: 747, 3436: "en709", 3434: "en703", 3433: "en711", 3432: 1249},
    1519: {3359: 791, 3357: 793, 3360: 795, 3358: 797},
    1587: {3410: 843, 3431: "en795", 3411: "en797", 3412: "en791"},
    1529: {3347: 871},
    1597: {3402: 901},
    9: {3355: 1193, 3343: 1195, 3361: 1197, 3357: 1199, 3342: 1201, 3321: 61, 3338: 1205, 3319: 1207,
        3318: 1209, 3347: 1211, 3350: 1213, 3351: 1215},  # scheda 6: riga 1203 sbagliata (B1) -> 61
    1564: {3429: 1245, 3399: 1247, 3432: 1249, 3410: 1251, 3403: 1253, 3419: 135, 3430: 1257, 3392: 1259,
           3426: 1261, 3402: 1263, 3418: 1265, 3423: 1267},  # scheda 6: riga 1255 sbagliata (B1) -> 135
    1493: {2565: 1437, 2564: 1439, 2563: 1441, 2560: 1443},
    1566: {2565: 1469, 2564: 1471, 2563: 1473, 2560: 1475},
    2384: {3335: 1497, 3318: 1499, 3334: 1501},
    1579: {3428: 1521, 3426: 1523, 3427: 1525},
    2382: {3392: 1547, 3394: 1549, 3393: 1551},
    1589: {3392: 1571, 3394: 1573, 3393: 1575},
    2378: {3338: 1593}, 1585: {3430: 1617},
    1533: {3350: 1639}, 1599: {3418: 1659},
    1527: {3341: 1683, 3352: 1685, 3353: 1687},
    1593: {3420: 1711, 3421: 1713, 3422: 1715},
    1530: {3323: 1737, 3354: 1739, 3360: 1741, 3322: 1743},
    1595: {3405: 1775, 3406: 1777, 3431: 1779, 3404: 1781},
}

# B3: foto inserite nel testo degli articoli (alt fisso nel testo): articolo -> {foto: riga MC}
# 2112: la riga 1863 dice "componente cilindrico", la foto e' un ugello spray -> 795 (come B1)
INTEXT = {3849: {3331: 1049}, 3819: {3838: 1077}, 3855: {3838: 1105}, 3842: {3408: 1133}, 2111: {2099: 1017},
          2115: {3698: 1835}, 2112: {3360: 795}, 2089: {3327: 1887}, 3814: {3698: 1911}, 3830: {3349: 1937},
          3841: {3318: 1961}, 3858: {3862: 1991}}

# Video YouTube: il "titolo" dell'elemento Avada e' l'equivalente dell'alt (l'anteprima e' uno sfondo)
VID = ("7dslBoOGG3U", "WbO6r3fymPI", "3RqlYKND5ac")  # qualita', presentazione, produzione (miniature viste)
VIDEO = {1470: (45, 47, 49), 1556: (119, 121, 123), 7: (183, 185, 187), 1562: (247, 249, 251),
         1499: (1373, 1375, 1377), 1573: (1409, 1411, 1413)}

# Elementi che mostrano foto cancellate dalla Libreria (file 404): pagina -> (regex, quanti)
DEAD = {15: (r'\[fusion_imageframe image_id="2246\|[^\]]*\][^\[]*\[/fusion_imageframe\]', 2),
        1575: (r'\[fusion_imageframe image_id="2246\|[^\]]*\][^\[]*\[/fusion_imageframe\]', 1),
        1493: (r'\[fusion_images\b[^\]]*\]\[fusion_image\b[^\]]*image_id="2044\|full" /\]\[/fusion_images\]', 1),
        1566: (r'\[fusion_images\b[^\]]*\]\[fusion_image\b[^\]]*image_id="2044\|full" /\]\[/fusion_images\]', 1)}
DEAD_FILES = ("mappa1-600x395.jpg", "Montaggio-Capitolati_quadrotta.jpg")

FALLBACK = (9, 1564)  # _fusion[fallback][url] = "Array" -> <img src="http://Array">

# B5
CATS = {"amb": ("Ambiente e sostenibilità", "ambiente-e-sostenibilita"), "az": ("Azienda", "azienda"),
        "qual": ("Qualità", "qualita"), "tratt": ("trattamenti", "trattamenti")}
# gli ultimi 3 non erano citati da MC: categoria decisa da IT il 23/12 (M-13)
MOVE = {3849: "amb", 3842: "amb", 3819: "az", 3855: "az", 3858: "qual", 3830: "qual", 3841: "tratt"}
LISTINGS = (1470, 1499, 13)  # elenchi articoli filtrati per categoria (include_category="1,56")


def lib(img):
    return txt(LIB[img])


def tags(raw, img):
    """Tag Avada (immagine fissa o voce di carosello) che mostrano la foto `img`."""
    return re.findall(r'\[(?:fusion_imageframe|fusion_image)\b[^\]]*image_id="' + ids(img) + r'(?:\|[^"]*)?"[^\]]*\]', raw)


def page_changes(pid, raw):
    new, log = raw, []
    for img, ref in PAGE.get(pid, {}).items():
        want = txt(ref)
        ts = tags(new, img)
        assert ts, (pid, img, "foto non trovata nel contenuto")
        cur = [re.search(r'\salt="([^"]*)"', t).group(1) if re.search(r'\salt="', t) else None for t in ts]
        if all((c == want) or (c is None and want == lib(img)) for c in cur):
            continue
        n = 0
        for tag in ("fusion_imageframe", "fusion_image"):
            new, k = set_alt(new, tag, img, want)
            n += k
        assert n == len(ts), (pid, img, n, len(ts))
        log.append(f"alt {img} x{n} -> riga {ref}")
    if pid in VIDEO:
        for vid, line in zip(VID, VIDEO[pid]):
            pat = r'(\[fusion_youtube\b[^\]]*id="[^"]*' + vid + r'"[^\]]*title_attribute=")([^"]*)(")'
            assert len(re.findall(pat, new)) == 1, (pid, vid)
            if re.search(pat, new).group(2) != mc(line):
                new = re.sub(pat, lambda m: m.group(1) + mc(line) + m.group(3), new)
                log.append(f"video {vid} -> riga {line}")
    if pid in DEAD:
        pat, k = DEAD[pid]
        n = len(re.findall(pat, new))
        if n:
            assert n == k, (pid, n, k)
            new = re.sub(pat, "", new)
            log.append(f"tolti {n} elementi con foto cancellata")
    return new, log


def save_json(name, data):
    path = f"{OUT}/{name}"
    if os.path.exists(path):  # script ripetuto: il primo backup resta intatto
        path = path.replace(".json", f"_{time.strftime('%H%M%S')}.json")
    assert not os.path.exists(path), f"backup gia' presente, non lo sovrascrivo: {path}"
    json.dump(data, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def do_media(dry):
    prima = {}
    for img in sorted(LIB):
        _, _, m = wp.rest("GET", f"/wp/v2/media/{img}?context=edit&_fields=alt_text")
        if m["alt_text"] != lib(img):
            prima[img] = m["alt_text"]
            print(img, "->", LIB[img], "| prima:", m["alt_text"][:70])
    print("foto da cambiare:", len(prima))
    if dry or not prima:
        return
    first = not os.path.exists(f"{OUT}/media_prima.json")
    save_json("media_prima.json" if first else f"media_prima_{time.strftime('%H%M%S')}.json", prima)
    for img in prima:
        wp.rest("POST", f"/wp/v2/media/{img}", {"alt_text": lib(img)})
        _, _, m2 = wp.rest("GET", f"/wp/v2/media/{img}?context=edit&_fields=alt_text")
        assert m2["alt_text"] == lib(img), (img, m2)
    print("salvate e rilette:", len(prima))


def do_content(dry):
    for pid in sorted(set(PAGE) | set(VIDEO) | set(DEAD)):
        _, _, p = wp.rest("GET", f"/wp/v2/pages/{pid}?context=edit&_fields=content")
        raw = p["content"]["raw"]
        new, log = page_changes(pid, raw)
        if new == raw:
            continue
        print(pid, log)
        if dry:
            continue
        save_json(f"contenuto_prima_{pid}.json", {"id": pid, "content_raw": raw})
        st, _, _ = wp.rest("POST", f"/wp/v2/pages/{pid}", {"content": new})
        _, _, p2 = wp.rest("GET", f"/wp/v2/pages/{pid}?context=edit&_fields=content")
        assert st == 200 and p2["content"]["raw"] == new, (pid, st)
        print("   salvato e riletto")


def do_intext(dry):
    for pid, m in INTEXT.items():
        _, _, p = wp.rest("GET", f"/wp/v2/posts/{pid}?context=edit&_fields=content")
        raw = new = p["content"]["raw"]
        for img, line in m.items():
            new, n = re.subn(r'(<img\b[^>]*\bwp-image-' + ids(img) + r'\b[^>]*\salt=")[^"]*(")',
                             lambda x: x.group(1) + mc(line) + x.group(2), new)
            assert n == 1, (pid, img, n)
        if new == raw:
            continue
        print(pid, m)
        if dry:
            continue
        save_json(f"articolo_prima_{pid}.json", {"id": pid, "content_raw": raw})
        st, _, _ = wp.rest("POST", f"/wp/v2/posts/{pid}", {"content": new})
        _, _, p2 = wp.rest("GET", f"/wp/v2/posts/{pid}?context=edit&_fields=content")
        assert st == 200 and p2["content"]["raw"] == new, (pid, st)


def do_fallback(dry):
    for pid in FALLBACK:
        d = dict(wp.read_form(pid)[0])
        v = d.get("_fusion[fallback][url]")
        print(pid, "fallback url:", repr(v))
        if v != "Array" or dry:
            continue
        save_json(f"opzioni_prima_{pid}.json", {"id": pid, "_fusion[fallback][url]": v})
        _, _, p = wp.rest("GET", f"/wp/v2/pages/{pid}?context=edit&_fields=content")
        wp.save_form(pid, p["content"]["raw"], {"_fusion[fallback][url]": ""})
        after = dict(wp.read_form(pid)[0])
        _, _, p2 = wp.rest("GET", f"/wp/v2/pages/{pid}?context=edit&_fields=content")
        assert after.get("_fusion[fallback][url]") == "" and p2["content"]["raw"] == p["content"]["raw"], pid
        print("   salvato, contenuto invariato")


def cat_ids(dry):
    ids = {}
    for k, (name, slug) in CATS.items():
        _, _, d = wp.rest("GET", f"/wp/v2/categories?slug={slug}&_fields=id,name,slug")
        if d:
            ids[k] = d[0]["id"]
        elif not dry:
            st, _, c = wp.rest("POST", "/wp/v2/categories", {"name": name, "slug": slug})
            assert st == 201 and c["slug"] == slug, (st, c)
            ids[k] = c["id"]
            print("creata categoria", name, c["id"], c["link"])
        else:
            print("da creare:", name, slug)
    return ids


def risalva(pid):
    """Yoast aggiorna canonical e og:url solo al salvataggio successivo al cambio di categoria: si risalva il testo identico."""
    raw = wp.rest("GET", f"/wp/v2/posts/{pid}?context=edit&_fields=content")[2]["content"]["raw"]
    st, _, r = wp.rest("POST", f"/wp/v2/posts/{pid}?context=edit", {"content": raw})
    assert st == 200 and r["content"]["raw"] == raw, pid


def do_cats(dry):
    ids = cat_ids(dry)
    # 1) filtri degli elenchi: prima si aggiungono le nuove categorie, cosi' gli articoli non spariscono mai
    for pid in LISTINGS:
        _, _, p = wp.rest("GET", f"/wp/v2/pages/{pid}?context=edit&_fields=content")
        raw = p["content"]["raw"]
        cur = re.findall(r'\[fusion_post_cards\b[^\]]*?include_category="([^"]*)"', raw)
        assert len(cur) == 1 and {"1", "56"} <= set(cur[0].split(",")), (pid, cur)
        want = ",".join(["1", "56"] + [str(ids[k]) for k in ("amb", "az", "qual") if k in ids])
        new = re.sub(r'(\[fusion_post_cards\b[^\]]*?include_category=")[^"]*(")', lambda m: m.group(1) + want + m.group(2), raw)
        if new == raw:
            continue
        print(pid, "include_category", cur, "->", want)
        if dry:
            continue
        save_json(f"elenco_prima_{pid}.json", {"id": pid, "content_raw": raw})
        st, _, _ = wp.rest("POST", f"/wp/v2/pages/{pid}", {"content": new})
        _, _, p2 = wp.rest("GET", f"/wp/v2/pages/{pid}?context=edit&_fields=content")
        assert st == 200 and p2["content"]["raw"] == new, pid
    # 2) articoli nella nuova categoria
    prima = {pid: wp.rest("GET", f"/wp/v2/posts/{pid}?_fields=id,categories,link")[2] for pid in MOVE}
    todo = {pid: k for pid, k in MOVE.items() if not (k in ids and prima[pid]["categories"] == [ids[k]])}
    for pid, k in MOVE.items():
        print(pid, prima[pid]["link"], prima[pid]["categories"], "->", CATS[k][0], "" if pid in todo else "(gia' fatto)")
    if todo and not dry:
        save_json("articoli_prima.json", prima)
        for pid, k in todo.items():
            st, _, q = wp.rest("POST", f"/wp/v2/posts/{pid}", {"categories": [ids[k]]})
            assert st == 200 and q["categories"] == [ids[k]], (pid, st)
            print("   ", pid, "->", q["link"])
            risalva(pid)
    # 3) link interni ai vecchi indirizzi: puntano subito al nuovo, senza passare dal redirect
    nuovi = {f"/senza-categoria/{prima[pid]['link'].rstrip('/').rsplit('/', 1)[1]}/": f"/{CATS[k][1]}/{prima[pid]['link'].rstrip('/').rsplit('/', 1)[1]}/" for pid, k in MOVE.items()}
    for tipo in ("pages", "posts"):
        for p in wp.get_all(f"/wp/v2/{tipo}?context=edit&status=publish&_fields=id,link,content"):
            raw = new = p["content"]["raw"]
            for a, b in nuovi.items():
                new = new.replace(a, b)
            if new == raw:
                continue
            print(p["id"], p["link"], "link aggiornati:", sum(raw.count(a) for a in nuovi))
            if dry:
                continue
            save_json(f"link_prima_{p['id']}.json", {"id": p["id"], "content_raw": raw})
            st, _, r = wp.rest("POST", f"/wp/v2/{tipo}/{p['id']}?context=edit", {"content": new})
            assert st == 200 and r["content"]["raw"] == new, p["id"]


def http(url):
    """(codice, Location, X-Redirect-By) senza seguire i redirect."""
    class NoRedirect(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, *a, **k):
            return None
    op = urllib.request.build_opener(NoRedirect)
    try:
        r = op.open(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=60)
        return r.status, None, None
    except urllib.error.HTTPError as e:
        return e.code, e.headers.get("Location"), e.headers.get("X-Redirect-By")


def live(url):
    req = urllib.request.Request(f"{url}{'&' if '?' in url else '?'}v={int(time.time())}", headers={"User-Agent": "Mozilla/5.0"})
    return urllib.request.urlopen(req, timeout=60).read().decode("utf-8", "replace")


def do_check():
    ok, n = True, 0
    cache = {}

    def page(pid, kind="pages"):
        if (kind, pid) not in cache:
            link = wp.rest("GET", f"/wp/v2/{kind}/{pid}?_fields=link")[2]["link"]
            cache[(kind, pid)] = (link, live(link))
        return cache[(kind, pid)]

    def report(good, *msg):
        nonlocal ok, n
        n += 1
        ok &= good
        if not good:
            print("NO ", *msg)

    # 1) alt di ogni foto di ogni pagina, sul sito pubblicato
    for pid, m in PAGE.items():
        link, h = page(pid)
        for img, ref in m.items():
            got = [H.unescape(a) if a is not None else None for a in alts(h, img)]
            report(bool(got) and all(a == txt(ref) for a in got), link, img, got[:2], "atteso:", txt(ref)[:60])
    # 2) foto nel testo degli articoli e copertine negli elenchi (home, News, Archivio)
    for pid, m in INTEXT.items():
        link, h = page(pid, "posts")
        for img, line in m.items():
            got = [H.unescape(a or "") for a in alts(h, img)]
            report(bool(got) and all(a == mc(line) for a in got), link, img, got)
    for pid in (1470, 1499, 13):
        link, h = page(pid)
        for img in (3838, 3862, 3331, 3349, 3426, 3332, 3397, 3327, 2099, 3698, 3360):
            got = [H.unescape(a or "") for a in alts(h, img)]
            if got or pid == 13:  # l'Archivio mostra tutte le 11 copertine
                report(bool(got) and all(a == lib(img) for a in got), link, "copertina", img, got)
    # 2b) logo nell'intestazione e nel piè di pagina: 3 nelle pagine italiane, 2 in quelle inglesi
    for pid, k in ((1470, 3), (1556, 2)):
        link, h = page(pid)
        got = [H.unescape(a or "") for a in alts(h, 2199)]  # stesso nome file per 2199 e 1605: li prende entrambi
        report(len(got) == k and all(a == mc(39) for a in got), link, "logo", got)
    # 3) video
    for pid, lines in VIDEO.items():
        link, h = page(pid)
        for vid, line in zip(VID, lines):
            got = [H.unescape(t) for t in re.findall(r'<lite-youtube videoid="' + vid + r'"[^>]*\stitle="([^"]*)"', h)]
            report(got == [mc(line)], link, vid, got)
    # 4) correzioni tecniche
    for pid in FALLBACK:
        link, h = page(pid)
        report('src="http://Array"' not in h, link, "src=Array ancora presente")
    for pid in DEAD:
        link, h = page(pid)
        report(not any(f in h for f in DEAD_FILES), link, "foto cancellata ancora richiamata")
    # 5) Libreria
    for img in sorted(LIB):
        a = wp.rest("GET", f"/wp/v2/media/{img}?context=edit&_fields=alt_text")[2]["alt_text"]
        report(a == lib(img), "Libreria", img, a[:60])
    # 6) B5
    _, _, cats = wp.rest("GET", "/wp/v2/categories?per_page=100&_fields=id,slug,count")
    byslug = {c["slug"]: c for c in cats}
    for pid, k in MOVE.items():
        _, _, p = wp.rest("GET", f"/wp/v2/posts/{pid}?_fields=link,slug,categories")
        slug = CATS[k][1]
        report(slug in byslug and p["categories"] == [byslug[slug]["id"]], pid, "categoria", p["categories"])
        new = f"{SITE}/{slug}/{p['slug']}/"
        report(p["link"] == new and http(new)[0] == 200, pid, "nuovo URL", p["link"], http(new))
        h = live(p["link"])
        dich = re.findall(r'rel="canonical" href="([^"]*)"', h) + re.findall(r'property="og:url" content="([^"]*)"', h)
        report(set(dich) == {new}, pid, "canonical / og:url", dich)
        old = http(f"{SITE}/senza-categoria/{p['slug']}/")
        report(old[0] == 301 and old[1] == new, pid, "vecchio URL", old)
        print("   ", f"/senza-categoria/{p['slug']}/", "->", old[0], old[1], "redirect di:", old[2])
    vecchi = [p["link"] for t in ("pages", "posts") for p in wp.get_all(f"/wp/v2/{t}?context=edit&status=publish&_fields=link,content") if "/senza-categoria/" in p["content"]["raw"]]
    report(not vecchi, "link a /senza-categoria/ ancora nel contenuto:", vecchi)
    posts = [p["link"] for p in wp.get_all("/wp/v2/posts?_fields=link&orderby=date&order=desc")]
    for pid, want in ((1470, posts[:3]), (1499, posts[:3]), (13, posts)):
        link, h = page(pid)
        got = [u for u in posts if f'href="{u}"' in h]
        report(got == want, link, "articoli nell'elenco:", len(got), "attesi:", len(want), set(want) - set(got))
    print(f"controlli: {n}", "TUTTO OK" if ok else "CI SONO ERRORI")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    cmd = sys.argv[1]
    if cmd == "plan":
        for f in (do_media, do_content, do_intext, do_fallback, do_cats):
            print(f"== {f.__name__}")
            f(True)
    else:
        {"media": lambda: do_media(False), "content": lambda: do_content(False), "intext": lambda: do_intext(False),
         "fallback": lambda: do_fallback(False), "cats": lambda: do_cats(False), "check": do_check}[cmd]()
