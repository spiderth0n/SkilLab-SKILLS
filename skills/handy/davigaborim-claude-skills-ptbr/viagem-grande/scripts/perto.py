"""Do hostel até o centro: minutos a pé e a parada de metrô, bonde ou trem mais
perto (OpenStreetMap, pela Overpass).

Uso: python perto.py LAT,LON CENTRO_LAT,CENTRO_LON
     python perto.py --json arquivo.json   (preenche km_centro e
     transporte_perto de toda opção que tem "coord" e noite com "centro")
"""
import json
import sys
import time
import urllib.parse
import urllib.request
from math import asin, cos, radians, sin, sqrt

OVERPASS = ["https://overpass.kumi.systems/api/interpreter", "https://overpass.private.coffee/api/interpreter", "https://overpass-api.de/api/interpreter"]
DESVIO = 1.3          # ruas não são linha reta
MIN_POR_KM = 12       # 5 km/h


def km(a, b):
    la, lb = radians(a[0]), radians(b[0])
    d = sin((lb - la) / 2) ** 2 + cos(la) * cos(lb) * sin(radians(b[1] - a[1]) / 2) ** 2
    return 2 * 6371 * asin(sqrt(d))


def buscar(pontos, raio=600):
    """Uma consulta só para todos os pontos de uma cidade (a Overpass cai fácil)."""
    blocos = "".join(
        f"node(around:{raio},{la},{lo})[railway=station];"
        f"node(around:{raio},{la},{lo})[station=subway];"
        f"node(around:{raio},{la},{lo})[railway=tram_stop];"
        f"node(around:{raio},{la},{lo})[public_transport=station];"
        for la, lo in pontos)
    q = f"[out:json][timeout:40];({blocos});out body;"
    erro = None
    for tentativa in range(6):
        url = OVERPASS[tentativa % len(OVERPASS)]
        req = urllib.request.Request(url, data=urllib.parse.urlencode({"data": q}).encode(),
                                     headers={"User-Agent": "viagem-grande-skill/1.0"})
        try:
            return json.load(urllib.request.urlopen(req, timeout=50)).get("elements", [])
        except Exception as e:  # 502/429/timeout: espera e tenta outro servidor
            erro = e
            time.sleep(5 * (tentativa + 1))
    raise erro


def resumir(lat, lon, elementos, raio=600):
    melhores = {}
    for e in elementos:
        t = e.get("tags", {})
        nome = t.get("name")
        if not nome:
            continue
        tipo = ("metrô" if t.get("station") == "subway" or t.get("subway") == "yes"
                else "bonde" if t.get("railway") == "tram_stop" or t.get("tram") == "yes"
                else "barco" if t.get("ferry") == "yes" or t.get("amenity") == "ferry_terminal"
                else "trem")
        dist = km((lat, lon), (e["lat"], e["lon"])) * 1000
        if dist > raio:
            continue
        chave = (tipo, nome)
        if chave not in melhores or dist < melhores[chave]:
            melhores[chave] = dist
    ordem = {"metrô": 0, "trem": 1, "bonde": 2, "barco": 3}
    lista = sorted(melhores.items(), key=lambda x: (ordem[x[0][0]], x[1]))
    vistos, saida = set(), []
    for (tipo, nome), dist in lista:
        if tipo in vistos:
            continue
        vistos.add(tipo)
        saida.append(f"{tipo} {nome} a {dist:.0f} m")
    return "; ".join(saida)


def parada(lat, lon):
    return resumir(lat, lon, buscar([(lat, lon)]))


def a_pe(hostel, centro):
    return km(hostel, centro) * DESVIO


def par(txt):
    a, b = txt.split(",")
    return float(a), float(b)


def main():
    if sys.argv[1] == "--json":
        caminho = sys.argv[2]
        dados = json.load(open(caminho, encoding="utf-8"))
        for noite in dados.get("noites", []):
            if not noite.get("centro"):
                continue
            centro = par(noite["centro"])
            ops = [op for op in noite.get("opcoes", []) if op.get("coord")]
            for op in ops:
                op["km_centro"] = round(a_pe(par(op["coord"]), centro), 2)
            faltam = [op for op in ops if "transporte_perto" not in op]
            if faltam:
                try:
                    elementos = buscar([par(op["coord"]) for op in faltam])
                    for op in faltam:
                        op["transporte_perto"] = resumir(*par(op["coord"]), elementos)
                except Exception as erro:
                    print("  Overpass falhou em", noite["cidade"], "-", erro, "(rode de novo depois)")
                # grava a cada cidade: se cair no meio, não perde o que já veio
                json.dump(dados, open(caminho, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
            for op in ops:
                print(noite["cidade"], op["nome"], op["km_centro"], "km a pé |", op.get("transporte_perto", "?"))
        json.dump(dados, open(caminho, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        return
    h, c = par(sys.argv[1]), par(sys.argv[2])
    d = a_pe(h, c)
    try:
        perto = parada(*h) or "nada a 600 m"
    except Exception as erro:
        perto = f"Overpass falhou ({erro}); rode de novo depois"
    print(f"{d:.1f} km a pé (~{d * MIN_POR_KM:.0f} min) | {perto}")


if __name__ == "__main__":
    for _s in (sys.stdout, sys.stderr):
        if hasattr(_s, "reconfigure"):
            _s.reconfigure(encoding="utf-8")
    main()
