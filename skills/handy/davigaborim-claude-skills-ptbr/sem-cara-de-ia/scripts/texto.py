"""Tira o texto que o visitante lê de um site e marca os sinais de IA.

    python -I texto.py <pasta-ou-arquivo> [--so-marcados] [--sem-marcas]

Saída, uma linha por trecho:
    arquivo:linha  [onde]  texto            <- marcas: §1 §7 ...

Lê .html .htm .astro .md .js .ts .json. Do HTML pega o texto visível, o <title>,
a meta description, og:/twitter:, alt, title, aria-label e placeholder. Do JS e
do JSON pega só strings que parecem frase (têm espaço e mais de 3 palavras).
Ignora node_modules, dist, .git, build, vendor e arquivos .min.

As marcas são só a primeira peneira, feita por regex: apontam onde olhar, não
dão o veredito. O §N é o número do padrão em padroes.md.
"""
import json
import os
import re
import sys
from html.parser import HTMLParser

PULAR_PASTAS = {"node_modules", "dist", ".git", "build", "vendor", ".astro",
                ".next", "coverage", "__pycache__", ".obsidian"}
EXTENSOES = {".html", ".htm", ".astro", ".md", ".js", ".mjs", ".ts", ".json"}
ATRIBUTOS = {"alt", "title", "aria-label", "placeholder"}
META = {"description", "og:title", "og:description", "twitter:title",
        "twitter:description", "og:image:alt"}

# (número do padrão, regex). Sem acento opcional: o texto de site pode vir sem.
MARCAS = [
    (0, r"\bbike\b|\bmanda (uma|um|a|o)\b|\bpergunta (no|pelo)\b|^na hora\.?$|\bpra\b|\bt[aá] (pronto|pronta|ok)\b|\bvirou (loja|empresa)\b"),
    (1,r"\bn[aã]o (é|e|são|sao) (s[oó]|apenas|somente)\b|\bn[aã]o (é|e) (sobre|um|uma)\b[^.]{0,60}[,;.]\s*(é|e)\b"
        r"|\bmais (do )?que (um|uma|só|so|apenas)\b|\bmuito al[eé]m d|\bn[aã]o apenas\b|\bn[aã]o somente\b"),
    (1, r",\s*sem (complica|burocracia|enrola|estresse|dor de cabe|surpresa)"
        r"|\bsem \w+, sem \w+, (apenas|s[oó])\b|\bno fundo, "),
    (2, r"^(e isso|isso (muda|faz)|simples assim|é sobre isso|e é isso|eis|ponto\.?)\b"
        r"|\bn[aã]o existiria se\b|\bfaz toda a diferen[cç]a\b|\b[eé] o que (nos )?move\b"),
    (3, r"\bonde (a |o )?\w+ encontra\b|\ba arte de\b|\b[eé] a (nossa )?linguagem\b|\bdna\b|\bess[eê]ncia\b"),
    (4, r"^(descubra|conhe[cç]a|venha (conhecer|viver|descobrir)|prepare-se|sabe aquel[ea]|imagine|seja bem-vind|bem-vind[oa]s?)\b"
        r"|\be o melhor\b|\bvamos juntos\b"),
    (8, r"[—–]"),  # intervalo numérico ("2021 – 2024") é tirado antes, em marcar()
    (9, r"^([A-ZÀ-Ú][^.!?]{1,25}[.!]\s+){2,}[A-ZÀ-Ú][^.!?]{1,25}[.!]?$"),
    (12, r"\bjornada\b|\bexperi[eê]ncia (única|unica|completa|incr[ií]vel)\b|\bexcel[eê]ncia\b|\btransform(ar|e|amos|ando)\b"
         r"|\bpotencializ|\belev(ar|e|amos) (o|a|sua|seu)\b|\bdesbloque|\bmergulh(e|ar)\b|\bexplor(e|ar) (o|a|nosso|nossa)\b"
         r"|\bfundamental\b|\bcrucial\b|\brobust|\bsinergia\b|\becossistema\b|\binovador|\bde ponta\b|\bvibrante\b"
         r"|\bcuidadosamente\b|\bmeticulos|\bsob medida\b|\bcada detalhe\b|\binesquec[ií]ve|\bvoc[eê] merece\b"
         r"|\bsua melhor vers[aã]o\b|\bnossa paix[aã]o\b|\bapaixonad|\bhumanizad|\bacolhedor|\bimpec[aá]ve"
         r"|\bdiferencia(do|l)\b|\bsolu[cç][oõ]es\b|\bcompromisso com\b|\bqualidade e\b|\bconfian[cç]a e\b"
         # acréscimos da humanizer-pt-br e da humanizer-br (MIT)
         r"|\bcen[aá]rio\b|\bpanorama\b|\btape[cç]aria\b|\bmosaico\b|\btestemunho de\b|\b(é|e) uma prova de\b"
         r"|\bpapel (fundamental|vital|crucial)\b|\baprimor|\bfoment|\balavanc|\bmultifacetad|\bdisruptiv"
         r"|\brevolucion[aá]ri|\btransformador|\binsights?\b|\bde tirar o f[oô]lego\b|\bimperd[ií]ve|\bencantador"
         r"|\bdeslumbrante|\bmarca indel[eé]vel|\bprofundamente enraizad"),
    (13, r"\bmarco\b|\blegado\b|\bdeixou (sua|a) marca\b|\bfuturo (é|e) promissor\b|\bnovo patamar\b|\brefer[eê]ncia em\b"),
    (14, r"\bno cora[cç][aã]o d|\blocalizad[oa] estrategicamente|\brenomad|\bprivilegiad|\bde excel[eê]ncia\b"),
    (15, r"\bconta com\b|\bdisp[oõ]e de\b|\bse destaca (como|por)\b|\batua como\b|\bse posiciona\b"
         r"|\bserve como\b|\bdesempenha (um )?papel\b"),
    (16, r",\s*(garantindo|proporcionando|refletindo|consolidando|promovendo|oferecendo|trazendo|unindo|aliando"
         r"|destacando|evidenciando|demonstrando|simbolizando|refor[cç]ando|contribuindo)\b"),
    (17, r"\bespecialistas (recomendam|afirmam|dizem|acreditam)\b|\bmilhares de\b|\bcentenas de clientes\b|\bcomprovad"
         r"|\bestudos (mostram|comprovam|indicam)\b|\bamplamente (aceit|reconhecid)"),
    (23, r"\b(claro!|aqui est[aá]|espero que|lorem ipsum|a preencher|seu texto aqui|\[nome|\{\{)"
         r"|[oó]tima pergunta|\bcom certeza!|\bse quiser,? posso\b|\bme avise\b|\bcom base nas informa[cç][oõ]es dispon"),
    (24, r"\bnesta (página|pagina|se[cç][aã]o)\b|\brole (para|pra) baixo\b|\babaixo voc[eê] (encontra|confere)\b"
         r"|\bclique para\b|\bcada (entrada|card|item) traz\b"),
    (26, r"\b(comece|inicie) (sua|a sua) (jornada|transforma)"),
    # §37 a §45: texto corrido (humanizer-pt-br, MIT). §40 e §46 só na leitura.
    (37, r"(^|[.!?]\s+)(al[eé]m disso|adicionalmente|ademais|dito isso)\b|\bcabe (ressaltar|destacar)\b"
         r"|\bvale (destacar|ressaltar|lembrar)\b|\b(é|e) importante (salientar|notar|lembrar|ressaltar)\b"
         r"|\bnesse (sentido|contexto)\b|\bsob essa [oó]tica\b|\b[aà] luz d[aeo]s?\b|\bno que tange\b"
         r"|\bem suma\b|\bem [uú]ltima inst[aâ]ncia\b|\bno fim das contas\b"),
    (38, r"\bcom o objetivo de\b|\bdevido ao fato de\b|\btendo em vista que\b|\bno sentido de\b|\bde forma a\b"
         r"|\bpossui a capacidade de\b|\bem virtude de\b|\bprestar atendimento\b|\befetuar o pagamento\b"),
    (39, r"\bpode-se (considerar|dizer|argumentar|afirmar)\b|\bpossivelmente pode\b|\bde certa forma\b"),
    (41, r"\bdo diagn[oó]stico [aà] alta\b|\bda tradi[cç][aã]o [aà] inova|\bdo cl[aá]ssico ao contempor"
         r"|\babrangendo desde\b"),
    (42, r"\be (é|e) (aqui|a[ií]) que\b|\be foi a[ií] que\b|\bpor que isso (importa|muda)\b|\bo que ningu[eé]m (te )?conta\b"
         r"|(^|[.!]\s+)(o resultado|o segredo|a diferen[cç]a|o problema)\?"),
    (43, r"\bpresen[cç]a ativa nas redes\b|\brepercutiu em\b"),
    (44, r"\bapesar d(os|esses|e todos os) desafios\b|\benfrenta (muitos |diversos )?desafios\b"
         r"|\bdesafios e perspectivas\b|\bo futuro reserva\b"),
    (45, r"\bno cen[aá]rio atual\b|\bnos dias (de hoje|atuais)\b|\bna era digital\b|\bem um mundo cada vez mais\b"
         r"|\bcada vez mais,? as pessoas\b"),
]
MARCAS = [(n, re.compile(p, re.IGNORECASE | re.MULTILINE)) for n, p in MARCAS]
TITLE_CASE = re.compile(r"^(?:[A-ZÀ-Ú][a-zà-ú]+\s+){2,}[A-ZÀ-Ú][a-zà-ú]+$")


def marcar(texto, onde):
    sem_intervalo = re.sub(r"\d\s?–\s?\d", "", texto)
    achados = [n for n, rx in MARCAS if rx.search(sem_intervalo if n == 8 else texto)]
    # §19: Título Com Toda Inicial Maiúscula (em português é sinal; nome próprio pode enganar)
    if onde in {"h1", "h2", "h3", "h4", "title", "og:title", "button"} and TITLE_CASE.match(texto):
        achados.append(19)
    return sorted(set(achados))


class Leitor(HTMLParser):
    BLOCO = {"script", "style", "noscript", "svg", "template", "code", "pre"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.saida = []
        self.pilha = []
        self.pulando = 0
        self.buf = []
        self.linha_buf = None

    def _tag_atual(self):
        return self.pilha[-1] if self.pilha else "texto"

    def _descarregar(self):
        texto = " ".join("".join(self.buf).split())
        if texto and len(texto) > 1:
            self.saida.append((self.linha_buf, self._tag_atual(), texto))
        self.buf, self.linha_buf = [], None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        linha = self.getpos()[0]
        if tag in self.BLOCO:
            self.pulando += 1
        if tag == "meta":
            chave = (a.get("name") or a.get("property") or "").lower()
            if chave in META and a.get("content"):
                self.saida.append((linha, chave, a["content"].strip()))
            return
        for at in ATRIBUTOS:
            if a.get(at) and not self.pulando:
                self.saida.append((linha, f"{tag}[{at}]", a[at].strip()))
        if tag in {"br", "img", "input", "hr", "source", "link", "wbr"}:
            return
        if not self.pulando:
            self._descarregar()
        self.pilha.append(tag)

    def handle_endtag(self, tag):
        if not self.pulando:
            self._descarregar()
        if tag in self.BLOCO and self.pulando:
            self.pulando -= 1
        if tag in self.pilha:
            while self.pilha and self.pilha.pop() != tag:
                pass

    def handle_data(self, data):
        if self.pulando or not data.strip():
            return
        if self.linha_buf is None:
            self.linha_buf = self.getpos()[0]
        self.buf.append(data)


def ler_html(caminho, texto):
    if caminho.endswith(".astro") and texto.startswith("---"):
        fim = texto.find("\n---", 3)
        if fim != -1:  # mantém as linhas para o número bater
            texto = "\n" * texto[:fim + 4].count("\n") + texto[fim + 4:]
    p = Leitor()
    p.feed(texto)
    p._descarregar()
    return p.saida


FRASE_JS = re.compile(r"""(["'`])((?:(?!\1)[^\\\n]|\\.){12,}?)\1""")


def parece_frase(s):
    if re.search(r"[<>{}=;]|https?:|\\u|^[\w./#-]+$|\.(png|jpe?g|webp|svg|css|js)\b", s):
        return False
    return len(s.split()) >= 4 and re.search(r"[a-zà-ú]{3}", s)


def ler_js(texto):
    saida = []
    for n, linha in enumerate(texto.splitlines(), 1):
        if linha.lstrip().startswith(("//", "*", "/*", "import ", "console.")):
            continue
        for m in FRASE_JS.finditer(linha):
            s = re.sub(r"\$\{[^}]*\}", "…", m.group(2)).strip()
            if parece_frase(s):
                saida.append((n, "js", s))
    return saida


def ler_md(texto):
    saida, dentro_codigo, frontmatter = [], False, texto.startswith("---")
    for n, linha in enumerate(texto.splitlines(), 1):
        if frontmatter:
            if n > 1 and linha.strip() == "---":
                frontmatter = False
            continue
        if linha.strip().startswith("```"):
            dentro_codigo = not dentro_codigo
            continue
        if not dentro_codigo and linha.strip():
            onde = "h" + str(len(linha) - len(linha.lstrip("#"))) if linha.startswith("#") else "md"
            saida.append((n, onde, linha.strip("# ").strip()))
    return saida


def arquivos(alvo):
    if os.path.isfile(alvo):
        yield alvo
        return
    for raiz, pastas, nomes in os.walk(alvo):
        pastas[:] = sorted(p for p in pastas if p not in PULAR_PASTAS and not p.startswith("."))
        for nome in sorted(nomes):
            ext = os.path.splitext(nome)[1].lower()
            if (ext in EXTENSOES and ".min." not in nome
                    and nome not in {"package.json", "package-lock.json", "tsconfig.json"}
                    and not nome.upper().startswith(("README", "LEIA-ME", "LEIAME", "CHANGELOG", "CLAUDE", "AGENTS"))):
                yield os.path.join(raiz, nome)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    so_marcados = "--so-marcados" in sys.argv
    sem_marcas = "--sem-marcas" in sys.argv
    if not args:
        print(__doc__)
        sys.exit(1)
    alvo = args[0]
    base = alvo if os.path.isdir(alvo) else os.path.dirname(alvo)
    total = marcados = 0
    for caminho in arquivos(alvo):
        try:
            texto = open(caminho, encoding="utf-8", errors="replace").read()
        except OSError:
            continue
        ext = os.path.splitext(caminho)[1].lower()
        if ext in {".html", ".htm", ".astro"}:
            trechos = ler_html(caminho, texto)
        elif ext == ".md":
            trechos = ler_md(texto)
        else:
            trechos = ler_js(texto)
        rel = os.path.relpath(caminho, base).replace("\\", "/")
        for linha, onde, t in trechos:
            m = [] if sem_marcas else marcar(t, onde)
            total += 1
            marcados += bool(m)
            if so_marcados and not m:
                continue
            fim = ("   <- " + " ".join(f"§{n}" for n in m)) if m else ""
            print(f"{rel}:{linha}  [{onde}]  {t}{fim}")
    print(f"\n# {total} trechos, {marcados} com marca", file=sys.stderr)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
