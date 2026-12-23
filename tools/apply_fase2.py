"""Fase 2, struttura delle pagine (M-11, 23/12): testi allineati fra copia computer e copia cellulare, titoli H2,
link interni, nome dei riquadri cliccabili, dati strutturati B2B (JSON-LD), sfondi 404 tolti.
Uso dalla cartella del progetto, con WP_COOKIES di una sessione aperta da `wp.py login`:
  python tools/apply_fase2.py plan  [id ...]   cosa cambierebbe (non salva nulla)
  python tools/apply_fase2.py apply [id ...]   backup in scans/, salvataggio, rilettura
  python tools/apply_fase2.py check            verifica sul sito pubblicato
Lo script e' ripetibile: su una pagina gia' sistemata non cambia nulla.
Nessun testo nuovo: i link usano parole gia' presenti, le differenze fra le due copie si risolvono con la copia corretta."""
import base64, csv, html as H, json, os, re, sys, time, urllib.error, urllib.request
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import wp

OUT = "scans/2026-12-23_fase2-struttura"
S = wp.SITE
ORG = S + "/#organization"
DEMO = {1577, 1535, 2180, 3635}  # demo e cookie policy: serve il cliente
T, E = "/trattamenti/", "/en/treatments/"

# ---- 1. testi: pagina -> [(vecchio, nuovo, quante volte)]
TEXT = {
    1527: [("Post-Tattamenti", "Post-Trattamenti", 2), ("coefficente", "coefficiente", 2)],
    7: [("ISO 9001e e soprattutto", "ISO 9001 e soprattutto", 1), ("del settore Auto, evidenziano", "del settore Auto evidenziano", 1),
        ("Zincoplating srl, nella costante", "Zincoplating S.r.l. nella costante", 1),
        ("fiore all'occhiello Zincoplating", "fiore all'occhiello della Zincoplating", 1)],
    2554: [("protezione aziendale", "protezione ambientale", 1), ("pratiche precauzionali per", "pratiche per", 1)],
    2602: [("sensitive to corporate protection", "sensitive to environmental protection", 2)],
    2384: [("\r\no a base d’acqua esente da cromo", "\r\nMagni 504 è un rivestimento a base d’acqua esente da cromo", 1)],
    2382: [("\r\nProtezione Alluminio\r\n", "\r\nProtezione per Alluminio\r\n", 1)],
    2378: [("\r\nProtezione Zama\r\n", "\r\nTrattamento di Protezione per la Zama\r\n", 1)],
    1514: [("è un processo studiato per", "è un processo senza cianuro studiato per", 1), ("altamente resistenza all", "altamente resistente all", 1),
           ("contempo,sicure", "contempo, sicure", 1), ("in particolari modo", "in particolar modo", 2)],
    1529: [("automatica o elettrostatica[/fusion_text]", "automatica o elettrostatica.[/fusion_text]", 1)],
    1525: [("settore dei trattamenti galvanici, Zincoplating", "settore dei trattamenti superficiali, Zincoplating", 1),
           ("vasta gamma di trattamenti galvanici", "vasta gamma di trattamenti superficiali", 1),
           ("Trattamenti galvanici metalli", "Trattamenti superficiali e ambiente", 1),
           ("molykote;", "Molykote;", 1), ("berucoat;", "Berucoat;", 1), ("istallazione", "installazione", 2)],
    1591: [("Galvanic Treatments for Metals", "Surface treatments and environment", 1)],
    1493: [("<b>Coventya, Atotech, Magni, Bechem e Mascherpa</b>,", "<b>MacDermid Enthone, Coventya, Atotech, Magni, Ecomet2</b> e <b>Glomax</b>", 1)],
    1566: [("in the sector, IMacDermid Enthone, Coventya, Atotech, Magni, Ecomet2 and Glomax,,", "in the sector, including MacDermid Enthone, Coventya, Atotech, Magni, Ecomet2 and Glomax,", 1)],
    1571: [(">Cataforesis<", ">Cataphoresis<", 2)],  # MC riga 465
    9: [("trattamento innovativo che nasce per soddisfare le elevate richieste di protezione superficiale della zama",
         "È un trattamento innovativo che nasce per soddisfare le elevate richieste di protezione superficiale della zama", 1)],
}
# frase presente in una sola delle due copie: (inizio frase, fine frase, punto della copia incompleta prima del quale metterla)
SOLO = {2554: ("Un nuovo impianto di depurazione", "difesa dell’Ambiente.", "Zincoplating è in possesso delle certificazioni:"),
        2602: ("A new purification plant", "protecting the Environment.", "The company holds the following certifications:")}

# ---- 2. titoli di sezione oggi scritti solo in grassetto -> H2 come nelle pagine sorelle
SEZIONI = ["Le proprietà di questo processo sono:", "Colori a disposizione:", "Top Coat lubrificanti a lunga durata",
           "Key Properties of This Process", "Available Colors", "Long-Lasting Lubricating Top Coats",
           "Tra gli strumenti principali di controllo:", "Main Control Instruments",
           "Zincoplating è in possesso delle certificazioni:", "The company holds the following certifications:",
           "Trattamenti termici", "Vantaggi e applicazioni dei rivestimenti antiattrito e antiusura",
           "Benefits and Applications of Antifriction and Wear-Resistant Coatings", "Brands Used",
           # sottotitolo di apertura degli articoli
           "Partner tecnico, non solo fornitore: supportare i clienti sin dalla fase progettuale",
           "Zincoplating adotta il Modello Organizzativo 231: trasparenza, etica e prevenzione al centro dell’impresa",
           "Zincoplating e l'impegno ambientale: un’eccellenza certificata nel trattamento dei metalli",
           "Acciaio Inox Protetto, Performance Garantita: Zincoplating punta su Magni 504",
           "Energia pulita in azienda: Zincoplating attiva il suo primo impianto fotovoltaico",
           "Competenza, controllo, conformità: il metodo Zincoplating per la Qualità Totale"]

# ---- 3. link interni: pagina -> [(parole gia' nel testo, destinazione, quante copie)]
LINKS = {
    7: [("trattamenti galvanici e superficiali dei metalli", T, 2), ("Certificazione Ambientale ISO 14001", "/ambiente-e-sostenibilita/", 2),
        ("Certificazione del Sistema Qualità ISO 9001", "/qualita/", 2)],
    1512: [("trattamenti galvanici", T + "trattamenti-superficiali/", 2)],
    1514: [("alta resistenza alla corrosione dei rivestimenti metallici", T + "zinco-nichel-protezione-infallibile-per-i-metalli-nel-futuro-dellindustria/", 2)],
    1519: [("settore automobilistico", T + "zinco-lamellare-levoluzione-dei-trattamenti-superficiali-nel-settore-automotive/", 2)],
    1525: [("tecnologie produttive all’avanguardia", T + "zincoplating-investe-nel-futuro-la-nuova-linea-galvanica-tra-innovazione-4-0-sostenibilita-e-sicurezza/", 2),
           ("zincatura elettrolitica", T + "zincatura-elettrolitica/", 2), ("sigillatura", T + "sigillatura/", 2),
           ("zinco-nichel", T + "zinco-nichel/", 2), ("zinco lamellare", T + "zinco-lamellare/", 2), ("top coats", T + "top-coat/", 2),
           ("Molykote", T + "antifriction-coatings/", 2), ("sabbiatura", T + "sabbiatura-deidrogenazione/", 2),
           ("UNI EN ISO 14001", "/ambiente-e-sostenibilita/", 2)],
    1527: [("in aggiunta alla Zincatura", T + "zincatura-elettrolitica/", 2), ("in aggiunta allo Zinco-Nichel", T + "zinco-nichel/", 2)],
    1529: [("infragilimento da idrogeno", T + "sabbiatura-deidrogenazione/", 2), ("MAGNI 504", T + "protezione-acciaio-inox/", 2)],
    1530: [("ZINCATURA", T + "zincatura-elettrolitica/", 2), ("ZINCO-NICHEL", T + "zinco-nichel/", 2), ("ZINCO LAMELLARE", T + "zinco-lamellare/", 2)],
    1533: [("sabbiatura in microsfere d’acciaio", T + "sabbiatura-e-innovazione-come-la-pulizia-dei-metalli-sta-cambiando-il-gioco/", 2),
           ("trattamento galvanico", T + "trattamenti-superficiali/", 2)],
    2378: [("zincatura passivata", T + "zincatura-elettrolitica/", 2), ("deposito organico detto anche TOP COAT", T + "top-coat/", 2)],
    2382: [("deposito organico detto anche TOP COAT", T + "top-coat/", 2)],
    2384: [("top coat privi di cromo", T + "top-coat/", 2), ("Magni 504", "/senza-categoria/rivestimento-acciaio-inox/", 2)],
    1497: [("trattamento galvanico", T + "trattamenti-superficiali/", 2), ("FASE DI PROGETTAZIONE", "/senza-categoria/supporto-tecnico-importanza-in-fase-progettuale/", 2)],
    1495: [("rispetto dell’ambiente", "/ambiente-e-sostenibilita/", 2), ("sistema di Qualità", "/politica-aziendale/", 2),
           ("controllo dei processi produttivi", "/senza-categoria/qualita-documentazione-ppap-approccio-alla-metodologia/", 2)],
    2554: [("pannelli fotovoltaici", "/ambiente-e-sostenibilita/zincoplating-attiva-il-suo-primo-impianto-fotovoltaico/", 2),
           ("UNI EN ISO 14001", "/ambiente-e-sostenibilita/certificazioni-di-sistema-ambiente/", 2)],
    1493: [("zincatura", T + "zincatura-elettrolitica/", 2), ("trattamenti galvanici", T + "trattamenti-superficiali/", 2)],
    # inglese
    1562: [("galvanic and surface treatments for metals", E, 2), ("ISO 14001 Environmental Certification", "/en/environment-and-sustainability/", 2),
           ("ISO 9001 Quality System Certification", "/en/quality/", 2)],
    1581: [("galvanic treatment sector", E + "galvanising-treatments/", 2)],
    1583: [("corrosion resistance of metal coatings", E + "galvanising-treatments/", 2)],
    1587: [("Top coats", E + "top-coats/", 2)],
    1591: [("Electrolytic zinc plating", E + "zinc-electroplating/", 2), ("Sealing", E + "sealing/", 2), ("Zinc-nickel plating", E + "zinc-nickel/", 2),
           ("Zinc flake coating", E + "zinc-flake/", 2), ("Top coats", E + "top-coats/", 2), ("Molykote", E + "anti-friction-coatings/", 2),
           ("Sandblasting", E + "dehydrogenation-sandblasting/", 2), ("environmental sustainability", "/en/environment-and-sustainability/", 2)],
    1593: [("wide range of galvanic treatments", E + "galvanising-treatments/", 2), ("red rust protection for zinc plating", E + "zinc-electroplating/", 2), ("sandblasting", E + "dehydrogenation-sandblasting/", 2), ("top coats", E + "top-coats/", 2),
           ("zinc-nickel coatings", E + "zinc-nickel/", 2)],
    1595: [("zinc plating", E + "zinc-electroplating/", 2), ("zinc-nickel plating", E + "zinc-nickel/", 2), ("zinc flake coating", E + "zinc-flake/", 2)],
    1597: [("hydrogen embrittlement", E + "dehydrogenation-sandblasting/", 2), ("MAGNI 504", E + "stainless-steel-protection/", 2)],
    1599: [("galvanic process", E + "galvanising-treatments/", 2)],
    1585: [("passivated zinc plating process", E + "zinc-electroplating/", 2), ("organic deposit, also known as TOP COAT", E + "top-coats/", 2)],
    1589: [("organic deposit, also known as TOP COAT", E + "top-coats/", 2)],
    1579: [("chromium-free top coats", E + "top-coats/", 2)],
    1571: [("galvanic processes", E + "galvanising-treatments/", 2)],
    1569: [("respecting the environment", "/en/environment-and-sustainability/", 2), ("Quality Management System", "/en/company-policy/", 2)],
    2602: [("UNI EN ISO 14001", "/en/company-policy/", 2)],
    1566: [("zinc plating", E + "zinc-electroplating/", 2), ("galvanic treatments", E + "galvanising-treatments/", 2)],
    # articoli
    2089: [("rivestimento in lega Zinco-Nichel", T + "zinco-nichel/", 1)],
    2111: [("trattamento di sabbiatura", T + "sabbiatura-deidrogenazione/", 1), ("zincatura", T + "zincatura-elettrolitica/", 1),
           ("zinco lamellare", T + "zinco-lamellare/", 1)],
    2112: [("rivestimento zinco lamellare", T + "zinco-lamellare/", 1), ("zincatura tradizionale", T + "zincatura-elettrolitica/", 1)],
    2115: [("trattamenti superficiali dei metalli", T + "trattamenti-superficiali/", 1)],
    3814: [("trattamento galvanico", T + "trattamenti-superficiali/", 1), ("sistema di gestione ambientale certificato ISO 14001", "/ambiente-e-sostenibilita/", 1)],
    3819: [("Modello Organizzativo 231", "/azienda/modello-organizzativo-231/", 1)],
    3830: [("sistema qualità strutturato", "/qualita/", 1), ("trattamenti superficiali", T + "trattamenti-superficiali/", 1)],
    3841: [("protezione anche su substrati nobili come gli acciai inossidabili", T + "protezione-acciaio-inox/", 1)],
    3842: [("trattamenti galvanici", T + "trattamenti-superficiali/", 1), ("responsabilità ambientale", "/ambiente-e-sostenibilita/", 1)],
    3849: [("rispetto ambientale", "/ambiente-e-sostenibilita/", 1)],
    3855: [("trattamento galvanico dei metalli", T + "trattamenti-superficiali/", 1), ("certificazione ambientale ISO 14001", "/ambiente-e-sostenibilita/certificazioni-di-sistema-ambiente/", 1),
           ("cultura della legalità", "/azienda/il-codice-etico-di-zincoplating/", 1)],
    3858: [("trattamenti superficiali", T, 1)],
}

# ---- 4. servizi (dati strutturati): pagina -> (nome, tipo di servizio)
SERVIZI = {
    1512: ("Zincatura elettrolitica", "Zincatura elettrolitica"), 1514: ("Zinco-nichel", "Rivestimento in zinco-nichel"),
    1519: ("Zinco lamellare", "Rivestimento in zinco lamellare"), 1525: ("Trattamenti superficiali", "Trattamenti galvanici e superficiali dei metalli"),
    1527: ("Sigillatura", "Sigillatura post-trattamento galvanico"), 1529: ("Antifriction coating", "Rivestimenti antiattrito e antiusura a lubrificazione secca"),
    1530: ("Top coat", "Applicazione di top coat protettivi"), 1533: ("Sabbiatura e deidrogenazione", "Sabbiatura e deidrogenazione dei metalli"),
    2378: ("Protezione per la zama", "Trattamento di protezione della zama"), 2382: ("Protezione per l'alluminio", "Trattamento di protezione dell'alluminio"),
    2384: ("Protezione per l'acciaio inox", "Trattamento di protezione dell'acciaio inox"),
    1581: ("Zinc electroplating", "Zinc electroplating"), 1583: ("Zinc-nickel", "Zinc-nickel plating"), 1587: ("Zinc flake", "Zinc flake coating"),
    1591: ("Surface treatments", "Galvanic and surface treatments for metals"), 1593: ("Sealing", "Post-galvanic sealing"),
    1597: ("Anti-friction coating", "Dry-lubricated wear-resistant and low-friction coatings"), 1595: ("Top coats", "Protective top coat application"),
    1599: ("Sandblasting and hydrogen de-embrittlement", "Sandblasting and hydrogen de-embrittlement"),
    1585: ("Zamak protection", "Zamak protection treatment"), 1589: ("Aluminium protection", "Aluminium protection treatment"),
    1579: ("Stainless steel protection", "Stainless steel protection treatment"),
}
AGGIUNTIVI = {1497: ("Servizi aggiuntivi", ["Trattamenti termici", "Cataforesi", "Imballaggi specifici", "Trasporti per ordine e conto del cliente e trasporti diretti",
                                            "Selezione e collaudo al 100% di particolari torniti o stampati", "Consulenze tecniche riguardanti le finiture dei metalli in fase di progettazione"]),
              1571: ("Additional services", ["Heat Treatments", "Cataphoresis", "Specialized Packaging", "Order and Contract Transport Services & Direct Deliveries",
                                             "100% Selection and Testing of Turned or Stamped Parts", "Technical consulting on metal finishing during the design phase"])}
HUB = {9: ("Trattamenti superficiali per i metalli", T, "/servizi-aggiuntivi/", 1497), 1564: ("Surface Treatments for Metals", E, "/en/services/", 1571)}
CONTATTI = (15, 1575)

TOK = re.compile(r"\[(fusion_text|fusion_title)((?:\s+[\w-]+=\"[^\"]*\")*)\s*\]")


def pulito(t): return re.sub(r"\s+", " ", H.unescape(re.sub(r"<[^>]+>", " ", t)).replace("\xa0", " ")).strip()
def compatto(t): return re.sub(r"\s", "", pulito(t))
def attrs(s): return dict(re.findall(r'([\w-]+)="([^"]*)"', s))


def con_attr(tag, **kv):
    """Imposta attributi in un tag Avada; quelli con '_se_manca' solo se non ci sono gia'."""
    for k, v in kv.items():
        se_manca, k = k.endswith("_se_manca"), k.removesuffix("_se_manca")
        if re.search(rf'\s{k}="[^"]+"', tag):
            if not se_manca: tag = re.sub(rf'(\s{k}=)"[^"]*"', rf'\1"{v}"', tag, count=1)
        else:
            tag = re.sub(rf'\s{k}=""', "", tag)[:-1].rstrip() + f' {k}="{v}"]'
    return tag


def per_elemento(raw, f):
    """Applica f(nome, tag, corpo) -> (tag, corpo) a ogni elemento Titolo e Testo."""
    out, i = [], 0
    for m in TOK.finditer(raw):
        end = raw.find(f"[/{m.group(1)}]", m.end())
        if m.start() < i or end < 0: continue
        tag, corpo = f(m.group(1), m.group(0), raw[m.end():end])
        out += [raw[i:m.start()], tag, corpo]
        i = end
    return "".join(out) + raw[i:]


def titoli(nome, tag, corpo):
    if nome == "fusion_title":
        if attrs(tag).get("link_url"): corpo = re.sub(r'<a href="#">\s*(.*?)\s*</a>', r"\1", corpo)  # copriva il link vero della scheda
        size, t = attrs(tag).get("size", "1"), pulito(corpo)
        blocchi = re.search(r"<(p|div|h[1-6])\b", corpo)
        if size in ("2", "3", "4", "5", "6", "div") and re.search(r"<h[1-6]\b", corpo):  # titolo dentro un titolo: resta quello interno
            return con_attr(tag, size="div", text_color_se_manca="var(--awb-color8)"), re.sub(r"(</?)h3\b", r"\1h2", corpo)
        if size == "2" and len(t) > 150:  # paragrafo di apertura marcato H2: stesso aspetto, ma paragrafo
            return con_attr(tag, size="div" if blocchi else "p", letter_spacing_se_manca="1px", text_color_se_manca="var(--awb-color8)",
                            fusion_font_family_title_font_se_manca="Raleway", fusion_font_variant_title_font_se_manca="400"), corpo
        if size in ("4", "div") and re.match(r"(APPROFONDISCI|LEARN MORE) ?>", t): return con_attr(tag, size="div", line_height_se_manca="1.52"), corpo
        if size == "5" or (size == "3" and re.match(r"Questi i capitolati|These are the main", t)): return con_attr(tag, size="2"), corpo
        return tag, corpo
    corpo = re.sub(r"<h2[^>]*>(\s|&nbsp;)*</h2>\s*", "", corpo)
    # misure fisse lasciate dall'editor visuale: su cellulare davano H2 di due grandezze nella stessa pagina
    corpo = re.sub(r"<h2\b[^>]*data-fontsize[^>]*>", lambda m: '<h2 style="text-align: center;">' if "text-align: center" in m.group(0) else "<h2>", corpo)
    for s in SEZIONI:
        parole = r"(?:\s|&nbsp;|\xa0)+".join(re.escape(w).replace("'", "(?:'|’)") for w in s.split())
        solo = rf"<strong[^>]*>\s*({parole})(?:\s|&nbsp;)*</strong>"
        corpo = re.sub(rf"<(h2|h3|p)[^>]*>\s*{solo}\s*</\1>", r"<h2><strong>\2</strong></h2>", corpo)
        corpo = re.sub(rf"(?<!<h2>){solo}", r"<h2><strong>\1</strong></h2>", corpo)
    return tag, corpo


def collega(corpo, parole, url):
    """Mette il link sulla prima occorrenza fuori da titoli e da altri link. Restituisce (corpo, 0/1)."""
    if f'href="{url}"' in corpo: return corpo, 1
    pezzi, dentro = re.split(r"(<[^>]+>)", corpo), 0
    for i, p in enumerate(pezzi):
        if re.match(r"<(a|h[1-6])\b", p): dentro += 1
        elif re.match(r"</(a|h[1-6])>", p): dentro -= 1
        elif not dentro and not p.startswith("<"):
            m = re.search(rf"(?<![\w-]){re.escape(parole)}(?![\w-])", p)
            if m:
                pezzi[i] = f'{p[:m.start()]}<a style="text-decoration: underline;" href="{url}">{parole}</a>{p[m.end():]}'
                return "".join(pezzi), 1
    return corpo, 0


def riquadri(raw, pid):
    """Riquadri TRATTAMENTI / SERVIZI AGGIUNTIVI...: il link di colonna non ha testo, gli do il nome che si legge."""
    for m in reversed(list(re.finditer(r'<p style="text-align: center;">([A-Z ]{6,30})</p>', raw))):
        a = raw.rfind("[fusion_builder_column", 0, m.start())
        b = raw.find("]", a) + 1
        if not attrs(raw[a:b]).get("link"): continue
        tag = con_attr(raw[a:b], link_description=m.group(1).capitalize())
        if pid == 1571 and m.group(1) == "COMPANY": tag = con_attr(tag, link=S + "/en/company/")  # puntava a se stessa
        raw = raw[:a] + tag + raw[b:]
    # schede cliccabili per intero: il nome e' il titolo della scheda
    for m in reversed(list(re.finditer(r"\[fusion_builder_column(?:_inner)? [^\]]*\]", raw))):
        a = attrs(m.group(0))
        t = re.search(r"\[fusion_title [^\]]*\](.*?)\[/fusion_title\]", raw[m.end():raw.find("[/fusion_builder_column", m.end())], re.S)
        if a.get("link") and not a.get("link_description") and t:
            raw = raw[:m.start()] + con_attr(m.group(0), link_description=pulito(t.group(1)).capitalize()) + raw[m.end():]
    return raw


def azienda(**extra):
    return {"@type": "Organization", "@id": ORG, "name": "ZINCOPLATING", "legalName": "ZINCOPLATING S.r.l.", "url": S + "/", **extra}


def schema(pid, url, descr):
    if pid in SERVIZI:
        n, tipo = SERVIZI[pid]
        d = {"@type": "Service", "@id": url + "#service", "name": n, "serviceType": tipo, "description": descr, "url": url, "provider": azienda()}
    elif pid in AGGIUNTIVI:
        n, voci = AGGIUNTIVI[pid]
        d = {"@type": "Service", "@id": url + "#service", "name": n, "serviceType": n, "description": descr, "url": url, "provider": azienda(),
             "hasOfferCatalog": {"@type": "OfferCatalog", "name": n, "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": v}} for v in voci]}}
    elif pid in HUB:
        n, base, agg, agg_id = HUB[pid]
        voci = [(SERVIZI[i][0], LINK[i]) for i in SERVIZI if LINK[i].startswith(S + base)] + [(AGGIUNTIVI[agg_id][0], S + agg)]
        d = azienda(hasOfferCatalog={"@type": "OfferCatalog", "name": n, "itemListElement": [
            {"@type": "Offer", "itemOffered": {"@type": "Service", "@id": u + "#service", "name": v, "url": u}} for v, u in voci]})
    elif pid in CONTATTI:
        d = azienda(telephone="+39 011 6814947", faxNumber="+39 011 6814969", email="info@zincoplating.it", vatID="IT06508670012",
                    address={"@type": "PostalAddress", "streetAddress": "Via Vittime del Vajont, 17/19", "postalCode": "10024",
                             "addressLocality": "Moncalieri", "addressRegion": "TO", "addressCountry": "IT"})
    else:
        return None
    return {"@context": "https://schema.org", **d}


def con_schema(raw, d):
    code = base64.b64encode(('<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False).replace("</", "<\\/") + "</script>").encode()).decode()
    for m in re.finditer(r"\[fusion_code\]([A-Za-z0-9+/=]+)\[/fusion_code\]", raw):
        if "application/ld+json" in base64.b64decode(m.group(1)).decode("utf-8", "replace"):
            return raw[:m.start(1)] + code + raw[m.end(1):]
    fine = raw.rfind("[/fusion_builder_column]")
    assert fine > 0
    return raw[:fine] + f"[fusion_code]{code}[/fusion_code]" + raw[fine:]


def nuovo(p):
    pid, raw, err = p["id"], p["content"]["raw"], []
    for old, new, n in TEXT.get(pid, []):
        c = raw.count(old) - (raw.count(new) if old in new else 0)
        if c not in (0, n) or (c == 0 and new not in raw and compatto(new) not in compatto(raw)): err.append(f"testo {old[:50]!r}: trovato {c}, atteso {n}")
        elif c: raw = raw.replace(new, "\0").replace(old, new).replace("\0", new)  # la copia gia' corretta non si tocca
    if pid in SOLO:
        a, z, prima = SOLO[pid]
        if raw.count(a) == 1:
            i = raw.find(a)
            frase = pulito(raw[i:raw.find(z, i) + len(z)])
            j = next(m.start() for m in re.finditer(r"<strong[^>]*>\s*" + re.escape(prima), raw) if not (m.start() - 1500 < i < m.start()))
            raw = raw[:j] + frase + "\r\n\r\n" + raw[j:]
        elif raw.count(a) != 2: err.append("frase presente in una sola copia: non trovata")
    if pid == 15 and raw.count("chiamando il numero") == 1:
        frase = "Potete inoltre contattare l’azienda di Moncalieri, in provincia di Torino, chiamando il numero +39 011 6814947."
        m = re.search(r"posta elettronica\.(?:</span>)?</p>(?!\s*<p[^>]*>Potete)", raw)
        if m: raw = raw[:m.end()] + f"\n<p>{frase}</p>" + raw[m.end():]
        else: err.append("contatti: punto della frase sul telefono non trovato")
    raw = per_elemento(raw, titoli)
    for parole, url, n in LINKS.get(pid, []):
        conta = []

        def f(nome, tag, corpo):
            if nome == "fusion_title" and attrs(tag).get("size") not in ("p", "div"): return tag, corpo
            corpo, k = collega(corpo, parole, S + url)
            conta.append(k)
            return tag, corpo
        raw = per_elemento(raw, f)
        if sum(conta) != n: err.append(f"link {parole!r}: messi {sum(conta)}, attesi {n}")
    if pid in HUB:  # le schede dei trattamenti sono le sezioni della pagina: H2 con la grandezza che avevano da H3
        raw = per_elemento(raw, lambda nome, tag, corpo: (con_attr(tag, size="2", font_size_se_manca="30px", line_height_se_manca="1.45", letter_spacing_se_manca="1px"), corpo)
                           if nome == "fusion_title" and attrs(tag).get("size") == "3" and attrs(tag).get("link_url") else (tag, corpo))
    if p["type"] == "page": raw = riquadri(raw, pid)
    raw = re.sub(r'(\sbackground_image=)"[^"]*2024/09/45A5111_sfondo-chiaro_Stabilimento-600x338\.jpg"', r'\1""', raw)
    d = schema(pid, p["link"], DESCR.get(pid, ""))
    if d: raw = con_schema(raw, d)
    return raw, err


def prendi():
    global LINK, DESCR
    pp = [p for c in ("pages", "posts") for p in wp.get_all(f"/wp/v2/{c}?context=edit&status=publish&_fields=id,type,link,content,yoast_head_json")]
    LINK = {p["id"]: p["link"] for p in pp}
    DESCR = {p["id"]: H.unescape((p.get("yoast_head_json") or {}).get("description", "")) for p in pp}
    return [p for p in pp if p["id"] not in DEMO]


def lavora(ids, salva):
    pp = [p for p in prendi() if not ids or p["id"] in ids]
    piano, errori = [], 0
    for p in pp:
        new, err = nuovo(p)
        errori += len(err)
        if new != p["content"]["raw"] or err:
            piano.append((p, new))
            print(p["id"], p["link"].replace(S, ""), "| caratteri", len(p["content"]["raw"]), "->", len(new), *("\n   ERRORE " + e for e in err))
    print(f"pagine da cambiare: {len(piano)} di {len(pp)}, errori {errori}")
    if not salva: return piano
    assert not errori, "ci sono errori: non salvo nulla"
    if not piano: return piano
    os.makedirs(OUT, exist_ok=True)
    f = f"{OUT}/contenuto_prima_{time.strftime('%H%M%S')}.json"
    with open(f, "x", encoding="utf-8") as fh:
        json.dump({p["id"]: {"link": p["link"], "prima": p["content"]["raw"], "dopo": new} for p, new in piano}, fh, ensure_ascii=False, indent=1)
    for p, new in piano:
        st, _, r = wp.rest("POST", f"/wp/v2/{p['type']}s/{p['id']}?context=edit", {"content": new})
        assert st == 200, (p["id"], st, str(r)[:300])
        assert r["content"]["raw"].replace("\r\n", "\n") == new.replace("\r\n", "\n"), f"{p['id']}: il testo salvato e' diverso"
        print("salvata e riletta", p["id"])
    print("backup:", f)
    return piano


def leggi(url):
    req = urllib.request.Request(url, headers={"User-Agent": wp.UA, "Cache-Control": "no-cache"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r: return r.status, r.geturl(), r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e: return e.code, url, ""


def check():
    pp, righe = prendi(), []

    def ok(p, cosa, cond, det=""): righe.append((bool(cond), p, cosa, str(det)[:160]))
    with ThreadPoolExecutor(6) as ex: live = dict(zip([p["id"] for p in pp], ex.map(lambda p: leggi(p["link"] + "?v=" + str(int(time.time()))), pp)))
    dest = sorted({S + u for v in LINKS.values() for _, u, _ in v} | {S + "/en/company/"})
    with ThreadPoolExecutor(6) as ex: stato = dict(zip(dest, ex.map(leggi, dest)))
    for u in dest: ok(u.replace(S, ""), "destinazione dei link: 200 senza redirect", stato[u][0] == 200 and stato[u][1] == u, stato[u][:2])
    for p in pp:
        pid, nome = p["id"], p["link"].replace(S, "")
        st, _, h = live[pid]
        main = h[h.find("<main"):h.find("</main>")]
        tt = [(n, pulito(b)) for n, b in re.findall(r"<(h[1-6])\b[^>]*>(.*?)</\1>", main, re.S)]
        ok(nome, "pagina 200", st == 200, st)
        ok(nome, "nessun titolo vuoto", not [t for t in tt if not t[1]], tt)
        ok(nome, "nessun paragrafo marcato come titolo", not [t for t in tt if len(t[1]) > 150], [t for t in tt if len(t[1]) > 150])
        ok(nome, "APPROFONDISCI / LEARN MORE non sono titoli", not [t for t in tt if re.match("APPROFONDISCI|LEARN MORE", t[1])])
        ok(nome, "nessun titolo dentro un titolo", not re.search(r"<h([1-6])\b[^>]*>(?:(?!</h\1>).)*<h[1-6]\b", main, re.S))
        ok(nome, "nessun codice Avada visibile", "[fusion_" not in main and "[/fusion_" not in main)
        liv = [int(n[1]) for n, t in tt if n != "h1" and "Condividi" not in t]
        ok(nome, "la prima sezione dopo l'H1 e' un H2", not liv or liv[0] == 2, tt[:6])
        for old, new, n in TEXT.get(pid, []):
            vis = pulito(re.sub(r"\[/?fusion_\w+\]", "", new)).lstrip("]>").rstrip("<,")
            ok(nome, f"testo: {vis[:50]}", compatto(vis).replace("'", "’") in compatto(main).replace("'", "’"))
        for parole, url, n in LINKS.get(pid, []):
            c = len(re.findall(rf'<a [^>]*href="{re.escape(S + url)}"[^>]*>{re.escape(parole)}</a>', main))
            ok(nome, f"link '{parole}' in tutte le copie", c == n, f"{c} di {n}")
        senza = re.findall(r'<a class="fusion-column-anchor"(?![^>]*aria-label)[^>]*>', main)
        ok(nome, "riquadri cliccabili con un nome", not senza, senza[:1])
        blocchi = []
        for b in re.findall(r'<script type="application/ld\+json"[^>]*>(.*?)</script>', h, re.S):
            try: blocchi.append(json.loads(b))
            except ValueError as e: ok(nome, "JSON-LD leggibile", False, e)
        atteso = schema(pid, p["link"], DESCR[pid])
        if atteso:
            ok(nome, "dati strutturati pubblicati una volta sola", blocchi.count(atteso) == 1, blocchi.count(atteso))
            ids = [x.get("@id") for b in blocchi for x in b.get("@graph", [])]
            ok(nome, "collegati alla stessa azienda di Yoast", ORG in ids and ORG in json.dumps(atteso))
            t = pulito(re.sub(r"<(script|style)\b.*?</\1>", " ", h, flags=re.S))
            if pid in CONTATTI:
                for v in ("Via Vittime del Vajont, 17/19", "10024", "+39 011 6814947", "011.6814969", "info@zincoplating.it", "06508670012"): ok(nome, f"dato visibile in pagina: {v}", v in t)
        ok(nome, "nessuna certificazione ISO nei dati strutturati", "hasCertification" not in h and "hasCredential" not in h)
        ok(nome, "nessuna scheda con link vuoto (#)", '<a href="#">' not in main)
        ok(nome, "sfondo 404 tolto", "45A5111_sfondo-chiaro_Stabilimento-600x338" not in h)
    bad = [r for r in righe if not r[0]]
    os.makedirs(OUT, exist_ok=True)
    with open(f"{OUT}/verifica.csv", "w", encoding="utf-8", newline="") as f:
        csv.writer(f, delimiter=";").writerows([("esito", "pagina", "controllo", "dettaglio")] + [("OK" if r[0] else "ERRORE", *r[1:3], "" if r[0] else r[3]) for r in righe])
    for r in bad: print("ERRORE", *r[1:])
    print(f"controlli {len(righe)}, errori {len(bad)}", dict(Counter(r[2].split(":")[0].split("'")[0] for r in bad)))
    return not bad


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    cmd, ids = sys.argv[1], [int(x) for x in sys.argv[2:]]
    if cmd == "check": sys.exit(0 if check() else 1)
    lavora(ids, salva=cmd == "apply")
