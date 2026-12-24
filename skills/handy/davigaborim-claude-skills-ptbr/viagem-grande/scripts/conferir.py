"""Confere a hospedagem de uma viagem, escolhe por cidade e soma o que se
gasta ANTES de viajar (passagens + hospedagem + ingressos e reservas; comida
fica de fora).

Uso: python conferir.py <viagem>.json [--json]

Formato do arquivo (preços em EUR, a não ser que "moeda" diga outra):

{
  "viagem": "Dresden, Praga e Viena",
  "regras": {"limite_privativo": 10},          # opcional: muda os padrões abaixo
  "transporte": [
    {"dia": "2027-01-05", "trecho": "Flixbus Dresden -> Praga", "preco": 12.38,
     "link": "https://...", "visto_em": "2026-12-18"}
  ],
  "noites": [
    {"cidade": "Praga", "entrada": "2027-01-05", "saida": "2027-01-07",
     "chegada": "23:35",                      # hora de chegada (opcional)
     "transporte_local": {"ida": 1.44, "dia": 5.60, "link": "https://..."},
                                              # metrô em EUR; 0 se um passe já cobre
     "anfitriao": false,                      # true: dorme com anfitrião/amigo, €0
     "opcoes": [
       {"nome": "Hostel X", "fonte": "booking", "tipo": "dorm",   # dorm | privativo
        "preco_total": 30.0, "nota": 8.7, "avaliacoes": 1200,       # Airbnb: nota 0-5
        "checkin": "15:00", "rec24": true, "km_centro": 0.6,
        "transporte_perto": "metrô Florenc a 300 m",
        "link": "https://...", "visto_em": "2026-12-18"}
     ]}
  ],
  "outros": [
    {"item": "Ingresso do museu X", "preco": 20, "estimado": true,
     "link": "https://...", "visto_em": "2026-12-18"}
  ]
}

Regras padrão (cada número pode ser trocado em "regras" no arquivo da viagem):
- compara pelo custo real: preço + metrô de ida e volta por noite, quando o
  centro fica a mais de 25 min a pé. Opção pode ter "ida" própria (Mestre) e
  "ilha": true, quando só se chega de barco (Giudecca);
- dá para ir a pé ao centro por até CENTRO_VALE por noite a mais: fica ela;
- quarto privativo fica se custar até LIMITE_PRIVATIVO por noite a mais que a
  cama em dormitório. Não é regra estrita: até FOLGA_PRIVATIVO, avisa;
- Booking com nota abaixo de 8,0 ou menos de 50 avaliações sai; Airbnb abaixo
  de 4,7 ou com menos de 10 avaliações sai;
- mais de 25 min a pé do centro sem transporte perto anotado sai, e mais de
  15 km (a pé, com desvio) sai sempre;
- chegada depois das 22h sem recepção 24 h vira aviso; chegada antes do
  check-in vira aviso (deixar a mochila);
- todo preço precisa de link e de data em que foi visto.
"""
import json
import sys
from datetime import date

LIMITE_PRIVATIVO = 10.0      # € por noite
FOLGA_PRIVATIVO = 15.0       # € por noite: passou do limite, mas vale mostrar
CENTRO_VALE = 3.0            # € por noite a mais para ir a pé ao centro
NOTA_MIN = {"booking": 8.0, "hostelworld": 8.0, "airbnb": 4.7}
AVAL_MIN = {"booking": 50, "hostelworld": 50, "airbnb": 10}
MAX_MIN_A_PE = 25
MAX_KM_CENTRO = 15          # a pé, com desvio: mais longe que isso é outra cidade
MIN_POR_KM = 12              # 5 km/h
TAXA = {"EUR": 1.0, "CHF": 1.07, "CZK": 0.04, "GBP": 1.17}


def eur(item, campo="preco"):
    return float(item[campo]) * TAXA[item.get("moeda", "EUR")]


def noites(n):
    return (date.fromisoformat(n["saida"]) - date.fromisoformat(n["entrada"])).days


def sem_prova(item):
    return [c for c in ("link", "visto_em") if not item.get(c)]


def avaliar(op, noite):
    """Motivo para tirar a opção, ou None. E a lista de avisos."""
    fonte = op.get("fonte", "booking")
    avisos = []
    if op.get("nota") is None or float(op["nota"]) < NOTA_MIN.get(fonte, 8.0):
        return f"nota {op.get('nota')} abaixo de {NOTA_MIN.get(fonte, 8.0)}", avisos
    if int(op.get("avaliacoes") or 0) < AVAL_MIN.get(fonte, 50):
        return f"só {op.get('avaliacoes') or 0} avaliações", avisos
    km = op.get("km_centro")
    if km is None:
        avisos.append("local não conferido (abrir o anúncio)")
    else:
        a_pe = float(km) * MIN_POR_KM
        if float(km) > MAX_KM_CENTRO:
            return f"{float(km):.0f} km do centro: fora da cidade", avisos
        if a_pe > MAX_MIN_A_PE and not op.get("transporte_perto"):
            return f"{a_pe:.0f} min a pé do centro e sem transporte perto anotado", avisos
    chegada, checkin = noite.get("chegada"), op.get("checkin")
    if not checkin:
        avisos.append("check-in não conferido: abrir o anúncio e ver o horário")
    if chegada and checkin:
        hora_checkin = "".join(ch for ch in checkin if ch.isdigit() or ch == ":")[:5]
        if hora_checkin and chegada < hora_checkin:
            avisos.append(f"chega {chegada}, check-in {checkin}: perguntar se guarda a mochila")
    if chegada and chegada >= "22:00" and not op.get("rec24"):
        avisos.append(f"chega {chegada} e não tem recepção 24 h: confirmar o check-in tarde")
    return None, avisos


def a_pe(op):
    km = op.get("km_centro")
    if op.get("ilha"):
        return "só de barco"
    return f"{float(km) * MIN_POR_KM:.0f} min" if km is not None else "?"


def longe(op):
    """Precisa de metrô ou barco. Sem local conferido, ou em ilha, precisa."""
    if op.get("ilha") or op.get("km_centro") is None:
        return True
    return float(op["km_centro"]) * MIN_POR_KM > MAX_MIN_A_PE


def metro(op, noite, n):
    """Metrô da estadia: ida e volta ao centro por noite, ou o passe do dia."""
    if not longe(op):
        return 0.0
    tarifa = noite.get("transporte_local") or {}
    ida = float(op.get("ida", tarifa.get("ida", 0)))
    dia = float("inf") if "ida" in op else float(tarifa.get("dia", "inf"))
    return min(2 * ida, dia) * n


def melhor(lista, n):
    """A mais barata pelo custo real; a que dá para ir a pé ganha por pouco."""
    if not lista:
        return None
    barata = min(lista, key=lambda o: o["_real"])
    perto = min((o for o in lista if not longe(o)),
                key=lambda o: o["_real"], default=None)
    if perto and (perto["_real"] - barata["_real"]) / n <= CENTRO_VALE:
        return perto
    return barata


def escolher(noite, erros):
    n = noites(noite)
    validas, fora = [], []
    for op in noite.get("opcoes", []):
        falta = sem_prova(op)
        if falta:
            erros.append(f"{noite['cidade']}: '{op.get('nome')}' sem {', '.join(falta)}")
            continue
        motivo, avisos = avaliar(op, noite)
        if motivo:
            fora.append(f"{op['nome']}: {motivo}")
        else:
            op = dict(op, _avisos=avisos, _total=eur(op, "preco_total"))
            op["_metro"] = metro(op, noite, n)
            op["_real"] = op["_total"] + op["_metro"]
            if longe(op) and "ida" not in op and not noite.get("transporte_local"):
                op["_avisos"].append("preço do metrô não anotado: a conta ignora")
            validas.append(op)
    dorm = melhor([o for o in validas if o["tipo"] == "dorm"], n)
    priv = melhor([o for o in validas if o["tipo"] != "dorm"], n)
    nota_regra = ""
    if priv and dorm:
        dif = (priv["_real"] - dorm["_real"]) / n
        if dif <= LIMITE_PRIVATIVO:
            escolha, alt = priv, dorm
            nota_regra = f"privativo por +€{dif:.2f}/noite (até €{LIMITE_PRIVATIVO:.0f} vale)"
        else:
            escolha, alt = dorm, priv
            nota_regra = f"privativo custaria +€{dif:.2f}/noite, acima de €{LIMITE_PRIVATIVO:.0f}"
            if dif <= FOLGA_PRIVATIVO:
                nota_regra += " por pouco (você decide)"
    else:
        escolha = priv or dorm
        alt = None
        if escolha:
            nota_regra = "só havia " + ("privativo" if escolha is priv else "dormitório") + " que passa nas regras"
    return n, escolha, alt, nota_regra, fora


REGRAS = {"limite_privativo": "LIMITE_PRIVATIVO", "folga_privativo": "FOLGA_PRIVATIVO",
          "centro_vale": "CENTRO_VALE", "max_min_a_pe": "MAX_MIN_A_PE",
          "max_km_centro": "MAX_KM_CENTRO", "nota_min": "NOTA_MIN", "aval_min": "AVAL_MIN",
          "taxa": "TAXA"}


def aplicar_regras(regras):
    """Troca os padrões pelo que o arquivo da viagem pedir em "regras"."""
    for chave, valor in (regras or {}).items():
        nome = REGRAS.get(chave)
        if not nome:
            print(f"aviso: regra '{chave}' desconhecida (vale: {', '.join(REGRAS)})")
            continue
        atual = globals()[nome]
        globals()[nome] = {**atual, **valor} if isinstance(atual, dict) else float(valor)


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    caminho = sys.argv[1]
    dados = json.load(open(caminho, encoding="utf-8"))
    aplicar_regras(dados.get("regras"))
    erros, linhas, saida = [], [], {"viagem": dados.get("viagem")}

    transp = 0.0
    for t in dados.get("transporte", []):
        falta = sem_prova(t)
        if falta and float(t.get("preco", 0)) > 0:
            erros.append(f"transporte '{t.get('trecho')}' sem {', '.join(falta)}")
        transp += eur(t)

    hosp, por_cidade = 0.0, []
    for noite in dados.get("noites", []):
        n = noites(noite)
        if noite.get("anfitriao"):
            por_cidade.append((noite, n, None, None, "anfitrião ou amigo", []))
            continue
        n, escolha, alt, regra, fora = escolher(noite, erros)
        if not escolha:
            erros.append(f"{noite['cidade']}: nenhuma opção passou ({'; '.join(fora) or 'sem opções'})")
            continue
        hosp += escolha["_total"]
        por_cidade.append((noite, n, escolha, alt, regra, fora))

    outros = 0.0
    for o in dados.get("outros", []):
        if sem_prova(o) and not o.get("estimado"):
            erros.append(f"'{o.get('item')}' sem link ou data (ou marque estimado)")
        outros += eur(o)

    if erros:
        print("NÃO MOSTRAR AINDA. Corrigir:")
        for e in erros:
            print(" -", e)
        sys.exit(1)

    print(f"## {dados.get('viagem')}\n")
    print("| Cidade | Noites | Onde | Tipo | Total | Nota | A pé do centro | Check-in |")
    print("|---|---|---|---|---|---|---|---|")
    for noite, n, e, alt, regra, fora in por_cidade:
        if e is None:
            print(f"| {noite['cidade']} | {n} | {regra} | — | €0 | — | — | — |")
            continue
        nota = f"{e['nota']} ({e['avaliacoes']})"
        print(f"| {noite['cidade']} | {n} | [{e['nome']}]({e['link']}) | {e['tipo']} | "
              f"€{e['_total']:.2f} | {nota} | {a_pe(e)} | {e.get('checkin') or '?'} |")
    print()
    for noite, n, e, alt, regra, fora in por_cidade:
        if e is None:
            continue
        print(f"- **{noite['cidade']}**: {regra}.", end="")
        if e.get("transporte_perto"):
            print(f" Perto: {e['transporte_perto']}.", end="")
        if e["_metro"]:
            print(f" Metrô até o centro: ~€{e['_metro']:.2f} na estadia (fora do total).", end="")
        if alt:
            print(f" Alternativa: {alt['nome']} ({alt['tipo']}, €{alt['_total']:.2f}).", end="")
        print()
        for a in e["_avisos"]:
            print(f"  - aviso: {a}")
        for f in fora:
            print(f"  - saiu: {f}")
    print()
    total = transp + hosp + outros
    print("**Antes da viagem (sem comida):**")
    print(f"- passagens: €{transp:.2f}")
    print(f"- hospedagem: €{hosp:.2f}")
    if dados.get("outros"):
        est = " (com estimativa)" if any(o.get("estimado") for o in dados["outros"]) else ""
        print(f"- ingressos e reservas: €{outros:.2f}{est}")
    print(f"- **total: €{total:.2f}**")
    if "--json" in sys.argv:
        saida.update(passagens=round(transp, 2), hospedagem=round(hosp, 2), outros=round(outros, 2), total=round(total, 2))
        print(json.dumps(saida, ensure_ascii=False))


if __name__ == "__main__":
    for _s in (sys.stdout, sys.stderr):
        if hasattr(_s, "reconfigure"):
            _s.reconfigure(encoding="utf-8")
    main()
