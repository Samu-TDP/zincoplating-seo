"""M-06: H1 pulito e col testo di MC. Uso (dalla radice): python tools/apply_h1.py <cartella_backup> <id|all> [--dry]
Le pagine Avada hanno una testata solo-desktop e una copia solo-mobile: entrambe restano H1 (una visibile per dispositivo)
e prendono il testo di MC; gli altri Titoli size 1 diventano size 2; i <h1> annidati dentro i Titoli vengono tolti."""
import json, os, re, sys
sys.path.insert(0, "tools")
import wp

out_dir, which, dry = sys.argv[1], sys.argv[2], "--dry" in sys.argv
H1 = {s["url"].rstrip("/"): s["h1"] for s in json.load(open("docs/fase2/mc_seo_strutturato.json", encoding="utf-8")) if s.get("h1")}
# pagine in cui su mobile la copia della testata e' un Titolo size 2 (va promossa a H1): id -> parola che la identifica
MOBILE_TESTATA = {7: "storia", 1562: "History", 1470: "Qualità"}
TAG = re.compile(r'\[(/?)(fusion_builder_container|fusion_builder_column_inner|fusion_builder_column|fusion_title)\b([^\]]*)\]')
INNER_H1 = re.compile(r"<h1[^>]*>(.*?)</h1>", re.S)


def vis(a):
    m = re.search(r'hide_on_mobile="([^"]*)"', a or "")
    v = m.group(1) if m else ""
    return {"s", "m", "l"} if v in ("", "no") else {x[0] for x in v.split(",") if x}


def titles(raw):
    stack, out = {}, []
    for m in TAG.finditer(raw):
        close, tag, attrs = m.groups()
        if tag != "fusion_title":
            stack[tag] = None if close else attrs
            continue
        if close:
            continue
        end = raw.find("[/fusion_title]", m.end())
        v = {"s", "m", "l"}
        for a in list(stack.values()) + [attrs]:
            if a is not None:
                v &= vis(a)
        size = re.search(r'\bsize="(\d)"', attrs)
        out.append({"start": m.start(), "open_end": m.end(), "end": end, "attrs": attrs, "inner": raw[m.end():end],
                    "size": size.group(1) if size else None, "vis": v})
    return out


def plain(s):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s)).strip()


def transform(pid, raw, h1):
    ts = titles(raw)
    ones = [t for t in ts if t["size"] == "1"]
    desk = next((t for t in ones if "l" in t["vis"]), None)
    mob = next((t for t in ones if "s" in t["vis"]), None)
    if pid in MOBILE_TESTATA:
        mob = next(t for t in ts if "s" in t["vis"] and "l" not in t["vis"] and MOBILE_TESTATA[pid] in plain(t["inner"]))
    keep = [t for t in (desk, mob) if t]
    new = raw
    for t in sorted(ts, key=lambda t: -t["start"]):
        inner = INNER_H1.sub(r"\1", t["inner"])
        attrs = t["attrs"]
        if t in keep:
            if h1:
                inner = h1.replace(": ", ":<br />\n", 1) if ("<br" in inner and ": " in h1) else h1
            attrs = re.sub(r'\bsize="\d"', 'size="1"', attrs)
        elif t["size"] == "1":
            attrs = re.sub(r'\bsize="1"', 'size="2"', attrs)
        if inner == t["inner"] and attrs == t["attrs"]:
            continue
        new = new[:t["start"]] + "[fusion_title" + attrs + "]" + inner + new[t["end"]:]
    return new


def summary(raw):
    return [(t["size"], "".join(sorted(t["vis"])), ("[h1]" if "<h1" in t["inner"] else "") + plain(t["inner"])[:45])
            for t in titles(raw) if t["size"] == "1" or "<h1" in t["inner"]]


for t in ("pages",):
    for p in wp.get_all(f"/wp/v2/{t}?context=edit&status=publish"):
        if which != "all" and str(p["id"]) != which:
            continue
        bk = f"{out_dir}/h1_prima_{p['id']}.json"
        raw = json.load(open(bk, encoding="utf-8"))["content_raw"] if os.path.exists(bk) else p["content"]["raw"]
        if not titles(raw):
            continue
        new = transform(p["id"], raw, H1.get(p["link"].rstrip("/")))
        if new == p["content"]["raw"]:
            continue
        print(p["id"], p["link"].replace("https://www.zincoplating.eu", ""), "\n   prima:", summary(raw), "\n   dopo :", summary(new))
        if dry:
            continue
        if not os.path.exists(bk):
            json.dump({"id": p["id"], "content_raw": raw}, open(bk, "w", encoding="utf-8"), ensure_ascii=False)
        st, _, _ = wp.rest("POST", f"/wp/v2/{t}/{p['id']}", {"content": new})
        _, _, chk = wp.rest("GET", f"/wp/v2/{t}/{p['id']}?context=edit")
        print("   salvata:", st, "verifica contenuto:", chk["content"]["raw"] == new)
