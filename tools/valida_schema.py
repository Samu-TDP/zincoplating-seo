"""Valida i dati strutturati (JSON-LD) di tutte le pagine pubblicate con il vocabolario ufficiale di schema.org.
Uso: python tools/valida_schema.py CARTELLA_OUTPUT   -> validazione_schema.csv (WP_COOKIES serve solo per l'elenco pagine)
Per ogni nodo controlla che il tipo esista e che ogni proprieta' sia ammessa per quel tipo. Esce con errore se trova problemi.
Il validatore online (validator.schema.org) va bene per provare una pagina a mano: dopo una trentina di richieste risponde 429."""
import csv, json, os, re, sys, urllib.request
from concurrent.futures import ThreadPoolExecutor
import wp
from apply_dubbi_a import live
from apply_fase2 import SERVIZI, AGGIUNTIVI, HUB, CONTATTI

VOC = "https://schema.org/version/latest/schemaorg-current-https.jsonld"


def lista(x): return x if isinstance(x, list) else [] if x is None else [x]


def vocabolario():
    g = json.load(urllib.request.urlopen(urllib.request.Request(VOC, headers={"User-Agent": "Mozilla/5.0"}), timeout=60))["@graph"]
    nome = lambda r: r["@id"].split(":")[-1]
    padri = {nome(n): [nome(p) for p in lista(n.get("rdfs:subClassOf"))] for n in g if "rdfs:Class" in lista(n["@type"])}
    prop = {nome(n): {nome(d) for d in lista(n.get("schema:domainIncludes"))} for n in g if "rdf:Property" in lista(n["@type"])}
    return padri, prop


def antenati(t, padri): return {t}.union(*(antenati(p, padri) for p in padri.get(t, [])))


def problemi(nodo, padri, prop):
    if isinstance(nodo, list): return [e for n in nodo for e in problemi(n, padri, prop)]
    if not isinstance(nodo, dict): return []
    if "@graph" in nodo: return problemi(nodo["@graph"], padri, prop)
    tipi = lista(nodo.get("@type")); out = [f"tipo inesistente: {t}" for t in tipi if t not in padri]
    amm = set().union(*(antenati(t, padri) for t in tipi)) if tipi else set()
    for k, v in nodo.items():
        if k.startswith("@"): continue
        k = k.removesuffix("-input")  # query-input di SearchAction: annotazione ammessa da schema.org
        if k not in prop and k != "query": out.append(f"proprieta' inesistente: {k}")
        elif tipi and k in prop and not prop[k] & amm: out.append(f"{k} non ammessa in {'/'.join(tipi)}")
        out += problemi(v, padri, prop)
    return out


if __name__ == "__main__":
    padri, prop = vocabolario()
    # autoverifica: il controllo deve accorgersi di un tipo e di una proprieta' sbagliati
    assert problemi({"@type": "Servizio"}, padri, prop) and problemi({"@type": "Service", "vatID": "x"}, padri, prop) and not problemi({"@type": "Service", "name": "x"}, padri, prop)
    pp = [p for t in ("pages", "posts") for p in wp.get_all(f"/wp/v2/{t}?status=publish&_fields=id,link")]
    with ThreadPoolExecutor(5) as ex: H = list(ex.map(lambda p: live(p["link"]), pp))
    righe, male = [], 0
    for p, h in zip(pp, H):
        blocchi = [json.loads(b) for b in re.findall(r'<script[^>]*type="application/ld\+json"[^>]*>(.*?)</script>', h, re.S)]
        t = json.dumps(blocchi); i = p["id"]
        atteso = ["PostalAddress", "telephone", "vatID"] if i in CONTATTI else ["OfferCatalog"] if i in HUB else ["Service", "provider"] if i in {*SERVIZI, *AGGIUNTIVI} else []
        err = sorted(set(problemi(blocchi, padri, prop))) + [f"manca {a}" for a in atteso if f'"{a}"' not in t]
        righe.append([p["link"], "si" if atteso else "no", " ".join(sorted(set(re.findall(r'"@type": "(\w+)"', t)))), " | ".join(err)])
        male += bool(err)
        if err: print("NO ", p["link"], err)
    os.makedirs(sys.argv[1], exist_ok=True)
    with open(f"{sys.argv[1]}/validazione_schema.csv", "w", encoding="utf-8-sig", newline="") as f:
        csv.writer(f, delimiter=";").writerows([["pagina", "dati aggiunti il 23/12", "tipi presenti", "problemi"], *righe])
    print(f"pagine {len(righe)} (di cui {sum(r[1] == 'si' for r in righe)} con dati nostri), con problemi: {male}")
    sys.exit(bool(male))
