"""Fase 2, immagini: versioni leggere delle foto piu' pesanti del contenuto (M-12, 23/12).
Uso dalla cartella del progetto, con WP_COOKIES di una sessione aperta da `wp.py login`:
  python tools/apply_immagini.py crea CARTELLA   scarica gli originali e crea i file leggeri (serve Pillow)
  python tools/apply_immagini.py carica CARTELLA li carica nella Libreria con lo stesso alt e titolo -> mappa.json
  python tools/apply_immagini.py plan | apply    sostituisce le foto nelle pagine (backup e rilettura)
  python tools/apply_immagini.py social          immagine per i social dove mancava
  python tools/apply_immagini.py sfondo CARTELLA  rimette lo sfondo cancellato del pie' di pagina inglese (telefono)
  python tools/apply_immagini.py check           verifica sul sito pubblicato
Gli originali restano nella Libreria: per tornare indietro basta il backup contenuto_prima_*.json.
Il nome nuovo e' <nome vecchio>-web.webp: cosi' i controlli di apply_dubbi_a/b trovano ancora le foto."""
import html as H
import io, json, os, re, sys, time, urllib.request
import wp
from apply_dubbi_a import alts, live

OUT = "scans/2026-12-23_fase2-immagini"
MAPPA = f"{OUT}/mappa.json"
Q = 62  # confronto visivo del 23/12: indistinguibile dall'originale
# larghezza = quella mostrata: 545 px al massimo su computer e 356 (x2 sugli schermi densi) su telefono -> 768;
# foto degli articoli mostrate a 819 px nell'Archivio -> 820; loghi dei partner: stessa misura, solo WebP
FOTO = {**{i: 768 for i in (3402, 3347, 3343, 3399, 3397, 3316, 3398, 3317, 3401, 3325, 3346, 3409)},
        2099: 820, **{i: None for i in (2560, 2563, 2564, 2565)}}
# copertine: si cambia solo dove la foto si vede (elenco articoli). Le copertine delle pagine servono ai social: restano grandi.
# 9 (/trattamenti/) aveva come copertina la copia inglese della stessa foto: va quella italiana.
# 1566 non ne aveva una: stessa di /capitolati/ (il suo modello non la mostra nella pagina)
COPERTINE = {("posts", 2111): 2099, ("pages", 9): "3325", ("pages", 1566): "3294"}
# Senza copertina Avada dichiara ai social un logo demo inesistente (avada-construction.svg). Qui la copertina si vedrebbe
# in cima alla pagina, quindi si usa il campo "immagine social" di Avada e di Yoast, con il logo come in home e contatti.
SOCIAL = {13: 1605, 3800: 1605, 3804: 1605}
# 3698 (Trattamento-superficiale-4.0) provata e rimessa com'era: a 600 px, la misura usata, la nuova pesava di piu' (54 KB contro 41)


# Il Layout inglese (solo Amministratore) cerca questo file, cancellato dalla Libreria. Si ricarica allo stesso
# indirizzo: il caricamento usa la cartella anno/mese dell'articolo collegato, quindi serve una bozza del 2024-09.
SFONDO = "/wp-content/uploads/2024/09/Striscia-banner_piede_bluette.jpg"
SFONDO_IT = 3284  # stessa foto del cliente, usata nel pie' di pagina italiano


def media(i):
    st, _, m = wp.rest("GET", f"/wp/v2/media/{i}?context=edit&_fields=id,source_url,alt_text,title,media_details")
    assert st == 200, (i, st)
    return m


def nome(m): return m["source_url"].rsplit("/", 1)[1].rsplit(".", 1)[0]


def crea(cart):
    from PIL import Image
    os.makedirs(cart, exist_ok=True)
    for i, larg in FOTO.items():
        m = media(i)
        dati = urllib.request.urlopen(urllib.request.Request(m["source_url"], headers={"User-Agent": wp.UA}), timeout=60).read()
        im = Image.open(io.BytesIO(dati)).convert("RGB")
        if larg: im = im.resize((larg, round(im.height * larg / im.width)), Image.LANCZOS)
        f = f"{cart}/{nome(m)}-web.webp"
        im.save(f, "WEBP", quality=Q if larg else 80, method=6)
        print(i, f"{len(dati)/1024:.0f} KB -> {os.path.getsize(f)/1024:.0f} KB", im.size, f)


def invia(dati, f, tipo, post=0):
    op, _ = wp._opener()
    req = urllib.request.Request(wp.SITE + "/wp-json/wp/v2/media" + (f"?post={post}" if post else ""), method="POST", data=dati, headers={
        "X-WP-Nonce": wp.nonce(op), "Content-Type": tipo, "Content-Disposition": f'attachment; filename="{f}"'})
    return json.loads(op.open(req, timeout=120).read())


def sfondo(cart):
    from PIL import Image
    f = SFONDO.rsplit("/", 1)[1]
    m = media(SFONDO_IT)
    dati = urllib.request.urlopen(urllib.request.Request(m["source_url"], headers={"User-Agent": wp.UA}), timeout=60).read()
    # fondo scuro dietro al testo, visibile solo su telefono: 1440 px bastano
    Image.open(io.BytesIO(dati)).convert("RGB").resize((1440, 262), Image.LANCZOS).save(f"{cart}/{f}", "JPEG", quality=45, optimize=True, progressive=True)
    st, _, b = wp.rest("POST", "/wp/v2/posts", {"title": "bozza tecnica JEToP", "status": "draft", "date": "2024-09-15T12:00:00"})
    assert st == 201 and b["status"] == "draft", (st, b)
    try:
        n = invia(open(f"{cart}/{f}", "rb").read(), f, "image/jpeg", b["id"])
        print(n["id"], n["source_url"], f"{len(dati)/1024:.0f} KB -> {os.path.getsize(f'{cart}/{f}')/1024:.0f} KB")
        assert n["source_url"] == wp.SITE + SFONDO, n["source_url"]
        wp.rest("POST", f"/wp/v2/media/{n['id']}", {"title": "Sfondo del piè di pagina inglese (telefono) - non eliminare"})
    finally:
        st, _, _ = wp.rest("DELETE", f"/wp/v2/posts/{b['id']}?force=true")
        print("bozza", b["id"], "eliminata", st)


def carica(cart):
    os.makedirs(OUT, exist_ok=True)
    fatte = json.load(open(MAPPA, encoding="utf-8")) if os.path.exists(MAPPA) else {}
    for i in FOTO:
        if str(i) in fatte: continue
        m = media(i)
        f = f"{nome(m)}-web.webp"
        n = invia(open(f"{cart}/{f}", "rb").read(), f, "image/webp")
        assert n["source_url"].endswith("/" + f), n["source_url"]  # niente suffisso -1: il nome non esisteva gia'
        fatte[str(i)] = {"id": n["id"], "vecchio": m["source_url"], "nuovo": n["source_url"],
                         "misure": {k: v["source_url"] for k, v in n["media_details"]["sizes"].items()}}
        json.dump(fatte, open(MAPPA, "w", encoding="utf-8"), indent=1)
        st, _, _ = wp.rest("POST", f"/wp/v2/media/{n['id']}", {"alt_text": m["alt_text"], "title": m["title"]["raw"]})
        r = media(n["id"])
        assert st == 200 and r["alt_text"] == m["alt_text"], (i, r)
        print(i, "->", n["id"], n["source_url"])


def nuovo(raw, mappa):
    """Contenuto con le foto sostituite. Cambia solo dove id e indirizzo stanno nello stesso elemento."""
    for i, n in mappa.items():
        v = n["vecchio"]
        base, est = v.rsplit(".", 1)
        nb = n["nuovo"].rsplit(".", 1)[0]
        pat = re.escape(base) + r"(-\d+x\d+)?\." + est

        def url(m):
            u = nb + (m.group(1) or "") + ".webp"
            assert u == n["nuovo"] or u in n["misure"].values(), u  # la misura deve esistere davvero
            return u

        def elemento(m):
            t, k = re.subn(pat, url, m.group(0))
            assert k, m.group(0)[:200]
            return re.sub(r'(\simage_id=")' + i + r'(?=["|])', rf'\g<1>{n["id"]}', t).replace(f"wp-image-{i}", f"wp-image-{n['id']}")
        raw = re.sub(r'\[fusion_imageframe\b[^\]]*\simage_id="' + i + r'(?:\|\w*)?"[^\]]*\][^\[]*(?=\[/fusion_imageframe\])'
                     r'|\[fusion_image\b[^\]]*\simage_id="' + i + r'(?:\|\w*)?"[^\]]*\]'
                     r'|<img\b[^>]*\bwp-image-' + i + r'\b[^>]*>', elemento, raw)
        assert not re.search(pat, raw), (i, "foto usata in un punto non previsto")
    return raw


def social():
    for pid, i in SOCIAL.items():
        u = media(i)["source_url"]
        campi = {"_fusion[meta_og_image][url]": u, "_fusion[meta_og_image][id]": str(i),
                 "yoast_wpseo_opengraph-image": u, "yoast_wpseo_opengraph-image-id": str(i)}
        raw = wp.rest("GET", f"/wp/v2/pages/{pid}?context=edit&_fields=content")[2]["content"]["raw"]
        wp.save_form(pid, raw, campi)
        d = dict(wp.read_form(pid)[0])
        assert all(d.get(k) == v for k, v in campi.items()), (pid, {k: d.get(k) for k in campi})
        assert wp.rest("GET", f"/wp/v2/pages/{pid}?context=edit&_fields=content")[2]["content"]["raw"] == raw, pid
        print("immagine social impostata, contenuto invariato:", pid)


def lavora(salva):
    mappa = json.load(open(MAPPA, encoding="utf-8"))
    piano = []
    for tipo in ("pages", "posts"):
        for p in wp.get_all(f"/wp/v2/{tipo}?context=edit&status=publish&_fields=id,link,content,featured_media"):
            corpo = {}
            raw = p["content"]["raw"]
            new = nuovo(raw, mappa)
            if new != raw: corpo["content"] = new
            c = COPERTINE.get((tipo, p["id"]))
            c = int(c) if isinstance(c, str) else c and mappa[str(c)]["id"]
            if c and p["featured_media"] != c: corpo["featured_media"] = c
            if corpo:
                piano.append((tipo, p, corpo))
                ids = [f"{i}x{len(re.findall(rf'(?:image_id=.|wp-image-){n['id']}\b', new))}" for i, n in mappa.items() if re.search(rf"(?:image_id=.|wp-image-){n['id']}\b", new)]
                print(p["id"], p["link"].replace(wp.SITE, ""), ids, "copertina" if "featured_media" in corpo else "")
    print("pagine da cambiare:", len(piano))
    if not salva or not piano: return
    f = f"{OUT}/contenuto_prima_{time.strftime('%H%M%S')}.json"
    with open(f, "x", encoding="utf-8") as fh:
        json.dump({p["id"]: {"link": p["link"], "copertina": p["featured_media"], "prima": p["content"]["raw"], "dopo": c} for _, p, c in piano},
                  fh, ensure_ascii=False, indent=1)
    for tipo, p, corpo in piano:
        st, _, r = wp.rest("POST", f"/wp/v2/{tipo}/{p['id']}?context=edit", corpo)
        assert st == 200, (p["id"], st, str(r)[:300])
        assert r["content"]["raw"] == corpo.get("content", p["content"]["raw"]) and r["featured_media"] == corpo.get("featured_media", p["featured_media"]), p["id"]
        if "featured_media" in corpo:  # Yoast legge la copertina al salvataggio successivo: senza questo og:image resta quella vecchia
            wp.rest("POST", f"/wp/v2/{tipo}/{p['id']}", {"content": r["content"]["raw"]})
        print("salvata e riletta", p["id"])
    print("backup:", f)


def check():
    mappa = json.load(open(MAPPA, encoding="utf-8"))
    n = err = 0

    def esito(ok, *msg):
        nonlocal n, err
        n += 1
        if not ok: err += 1; print("NO ", *msg)
    r = urllib.request.urlopen(urllib.request.Request(wp.SITE + SFONDO, method="HEAD", headers={"User-Agent": wp.UA}), timeout=60)
    esito(r.status == 200 and r.headers["Content-Type"] == "image/jpeg", SFONDO)
    prima = {}
    for f in sorted(x for x in os.listdir(OUT) if x.startswith("contenuto_prima")):
        for k, v in json.load(open(f"{OUT}/{f}", encoding="utf-8")).items(): prima.setdefault(k, v)
    for v in mappa.values():
        for u in {v["nuovo"], *v["misure"].values()}:
            r = urllib.request.urlopen(urllib.request.Request(u, method="HEAD", headers={"User-Agent": wp.UA}), timeout=60)
            esito(r.status == 200 and r.headers["Content-Type"] == "image/webp", u)
    for pid, v in prima.items():
        h = live(v["link"])
        img = re.findall(r"<img\b[^>]*>", h)
        for i, m in mappa.items():
            if f'image_id="{i}' not in v["prima"] and f"wp-image-{i}" not in v["prima"]: continue
            nb = m["nuovo"].rsplit("/", 1)[1].rsplit(".", 1)[0]
            tag = [t for t in img if nb in t]
            esito(tag, v["link"], nb, "non compare")
            esito(all(re.search(r'\salt="[^"]+"', t) for t in tag), v["link"], nb, "senza alt")
            vb = m["vecchio"].rsplit("/", 1)[1].rsplit(".", 1)[0]
            esito(not any(re.search(re.escape(vb) + r"(?!-web)[.-]", t) for t in img), v["link"], vb, "vecchia foto ancora mostrata")
    for (tipo, pid), c in [*COPERTINE.items(), *((("pages", k), str(v)) for k, v in SOCIAL.items())]:
        atteso = media(int(c) if isinstance(c, str) else mappa[str(c)]["id"])["source_url"]
        _, _, p = wp.rest("GET", f"/wp/v2/{tipo}/{pid}?_fields=link")
        h = live(p["link"])
        og = re.findall(r'<meta property="og:image" content="([^"]*)"', h)
        esito(og and all(o == atteso for o in og), p["link"], "og:image", og, "atteso", atteso)
        esito(tipo == "posts" or not any("wp-post-image" in t and atteso.rsplit("/", 1)[1].rsplit(".", 1)[0] in t for t in re.findall(r"<img\b[^>]*>", h)), p["link"], "copertina visibile nella pagina")
    print(f"controlli: {n}, errori: {err}")
    sys.exit(bool(err))


if __name__ == "__main__":
    cmd = sys.argv[1]
    {"crea": lambda: crea(sys.argv[2]), "carica": lambda: carica(sys.argv[2]), "sfondo": lambda: sfondo(sys.argv[2]),
     "plan": lambda: lavora(False),
     "apply": lambda: lavora(True), "social": social, "check": check}[cmd]()
