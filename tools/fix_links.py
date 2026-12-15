"""Correzione dei link interni rotti/errati nelle card dei trattamenti (fase 1).

La destinazione di ogni link si ricava dal titolo della card in cui si trova
(es. card "SIGILLATURA" -> /trattamenti/sigillatura/), non dall'URL sbagliato.
Prima di scrivere salva il contenuto originale in scans/.../backup_contenuti/<id>.txt;
WordPress crea comunque una revisione ad ogni aggiornamento.

Uso: WP_COOKIES=... python fix_links.py            (prova: mostra le modifiche)
     WP_COOKIES=... python fix_links.py --apply    (applica)
"""
import html
import os
import re
import sys

import wp

S = "https://www.zincoplating.eu"
BACKUP = os.path.join(os.path.dirname(__file__), "..", "scans", "2026-12-13_baseline", "backup_contenuti")

IT = {"TRATTAMENTISUPERFICIALI": "/trattamenti/trattamenti-superficiali/", "ZINCATURAELETTROLITICA": "/trattamenti/zincatura-elettrolitica/",
      "ZINCONICHEL": "/trattamenti/zinco-nichel/", "ZINCOLAMELLARE": "/trattamenti/zinco-lamellare/",
      "TOPCOAT": "/trattamenti/top-coat/", "SIGILLATURA": "/trattamenti/sigillatura/",
      "PROTEZIONEPERLAZAMA": "/trattamenti/protezione-zama/", "PROTEZIONEPERLALLUMINIO": "/trattamenti/protezione-alluminio/",
      "PROTEZIONEPERLACCIAIOINOX": "/trattamenti/protezione-acciaio-inox/", "ANTIFRICTIONCOATING": "/trattamenti/antifriction-coatings/",
      "SABBIATURADEIDROGENAZIONE": "/trattamenti/sabbiatura-deidrogenazione/", "SERVIZIAGGIUNTIVI": "/servizi-aggiuntivi/"}
EN = {"SURFACETREATMENTS": "/en/treatments/galvanising-treatments/", "ZINCELECTROPLATING": "/en/treatments/zinc-electroplating/",
      "ZINCNICHEL": "/en/treatments/zinc-nickel/", "ZINCFLAKE": "/en/treatments/zinc-flake/",
      "TOPCOATS": "/en/treatments/top-coats/", "SEALING": "/en/treatments/sealing/",
      "ZAMAKPROTECTION": "/en/treatments/zamak-protection/", "ALUMINIUMPROTECTION": "/en/treatments/aluminum-protection/",
      "STAINLESSSTEELPROTECTION": "/en/treatments/stainless-steel-protection/", "ANTIFRICTIONCOATING": "/en/treatments/anti-friction-coatings/",
      "SANDBLASTINGDEHYDROGENATION": "/en/treatments/dehydrogenation-sandblasting/", "ADDITIONALSERVICES": "/en/services/"}
CARD_PAGES = {1470: IT, 9: IT, 1556: EN, 1564: EN}  # home IT, /trattamenti/, home EN, /en/treatments/
MORE = re.compile(r"^(APPROFONDISCI|LEARNMORE|LRARNMORE)")
LINK = re.compile(r'\[(fusion_title|fusion_imageframe)\b[^\]]*?\b(?:link_url|link)="(https?://[^"]*zincoplating\.eu[^"]*)"')

# sostituzioni puntuali (testo esatto, n. occorrenze attese) fuori dalle card
EXACT = {
    1470: [('[fusion_button link="https://www.zincoplating.eu/azienda/"', '[fusion_button link="https://www.zincoplating.eu/zincoplating-chi-siamo/"', 1)],
    9: [('link="https://www.zincoplating.eu/chi-siamo/"', 'link="https://www.zincoplating.eu/zincoplating-chi-siamo/"', 1)],
    1497: [('link="https://www.zincoplating.eu/chi-siamo/"', 'link="https://www.zincoplating.eu/zincoplating-chi-siamo/"', 1)],
    1519: [('href="top"', 'href="https://www.zincoplating.eu/trattamenti/top-coat/"', 1)],
    1556: [('[fusion_button link="<a href="https://www.zincoplating.eu/en/company/">https://www.zincoplating.eu/azienda/</a>"',
            '[fusion_button link="https://www.zincoplating.eu/en/company/"', 1),
           ('[fusion_button link="https://www.zincoplating.eu/trattamenti/"', '[fusion_button link="https://www.zincoplating.eu/en/treatments/"', 1),
           # i due pulsanti /qualita/ sono, nell'ordine, "Quality" e "Environment"
           ('[fusion_button link="https://www.zincoplating.eu/qualita/"', '[fusion_button link="https://www.zincoplating.eu/en/quality/"', "first"),
           ('[fusion_button link="https://www.zincoplating.eu/qualita/"', '[fusion_button link="https://www.zincoplating.eu/en/environment-and-sustainability/"', 1)],
}


def key(text):
    return re.sub(r"[^A-Z]", "", html.unescape(text).upper())


def fix_cards(content, mapping):
    """-> (nuovo contenuto, [(vecchio, nuovo, card)])"""
    out, changes, card, last = [], [], None, 0
    for m in LINK.finditer(content):
        body = content.index("]", m.end()) + 1  # testo mostrato: dopo la fine del tag di apertura
        shown = key(re.sub(r"<[^>]+>", "", content[body:content.index("[", body)]))
        if m.group(1) == "fusion_title" and not MORE.match(shown):
            card = shown
        want = mapping.get(card)
        assert want, f"card non riconosciuta: {card!r}"
        if m.group(2) != S + want:
            out.append(content[last:m.start(2)] + S + want)
            last = m.end(2)
            changes.append((m.group(2).replace(S, ""), want, card))
    return "".join(out) + content[last:], changes


def fix_exact(content, rules):
    changes = []
    for old, new, n in rules:
        found = content.count(old)
        assert found == (found if n == "first" else n) and found, f"attese {n} occorrenze di {old[:60]!r}, trovate {found}"
        content = content.replace(old, new, 1 if n == "first" else n)
        changes.append((old[-70:], new[-70:], "puntuale"))
    return content, changes


def main(apply):
    os.makedirs(BACKUP, exist_ok=True)
    for pid in sorted(set(CARD_PAGES) | set(EXACT)):
        st, _, page = wp.rest("GET", f"/wp/v2/pages/{pid}?context=edit")
        assert st == 200, (pid, st)
        old = page["content"]["raw"]
        new, ch = fix_cards(old, CARD_PAGES[pid]) if pid in CARD_PAGES else (old, [])
        new, ch2 = fix_exact(new, EXACT.get(pid, []))
        print(f"\n== {pid} {page['link'].replace(S, '')}  ({len(ch) + len(ch2)} modifiche)")
        for a, b, c in ch + ch2:
            print(f"   [{c}] {a}  ->  {b}")
        visible = lambda s: re.sub(r"\[[^\]]*\]|<[^>]+>", "", s)
        assert visible(new) == visible(old), f"{pid}: cambierebbe del testo visibile, interrompo"  # tocchiamo solo i link
        if apply and new != old:
            open(os.path.join(BACKUP, f"{pid}.txt"), "w", encoding="utf-8").write(old)
            st, _, res = wp.rest("POST", f"/wp/v2/pages/{pid}", {"content": new})
            assert st == 200 and res["content"]["raw"] == new, (pid, st, str(res)[:300])
            print("   -> salvato (backup + revisione WordPress)")


if __name__ == "__main__":
    main("--apply" in sys.argv)
