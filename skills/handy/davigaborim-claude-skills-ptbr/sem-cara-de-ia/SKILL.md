---
name: sem-cara-de-ia
description: Tira a cara de IA de texto em português - título, hero, card, botão, sobre, legenda, alt, meta description, mensagem pronta de WhatsApp, título e legenda de slide, e-mail ou documento que o Claude escrever. Usar SEMPRE antes de entregar texto de site ou de slide escrito pelo Claude (prevenção), quando o usuário pedir para revisar um texto, perguntar se 'tem cara de IA', achar o texto 'esquisito', 'gpt' ou 'robótico', e para rodar uma rodada de treino ('me testa', 'treinar o revisor'). Use when the user needs a tira a cara de IA de texto em português - título, hero, card, botão, sobre, legenda, alt, meta description, mensagem pronta de WhatsApp, título e legenda de slide, e-mail ou documento que o Claude escrever.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, davigaborim-claude-skills-ptbr, davigaborim-claude-skills-ptbr
  tier: handy
  category: davigaborim-claude-skills-ptbr
  origin: imported
  source_url: https://github.com/davigaborim/claude-skills-ptbr/tree/d3cfe177a706817278a2be5c4e8cc32116bfa3f1/plugins/sem-cara-de-ia/skills/sem-cara-de-ia
  source_license: MIT
  source_author: Davi Gaborim
---

# Sem Cara De Ia

> Discovered in davigaborim/claude-skills-ptbr skill, imported from [davigaborim/claude-skills-ptbr](https://github.com/davigaborim/claude-skills-ptbr/tree/d3cfe177a706817278a2be5c4e8cc32116bfa3f1/plugins/sem-cara-de-ia/skills/sem-cara-de-ia) (MIT, by Davi Gaborim) and normalised for SkilLab.

## When to use

- Use when the user needs a tira a cara de IA de texto em português - título, hero, card, botão, sobre, legenda, alt, meta description, mensagem pronta de WhatsApp, título e legenda de slide, e-mail ou documento que o Claude escrever.
- Not for: requests outside discovered in davigaborim/claude-skills-ptbr. Say so and suggest a better-suited skill.

## Inputs

- **request** (required): What the user wants, in their own words.
- **context**: Background, pasted material or prior conversation.
- **constraints**: Limits to respect.
- **audience**: Who the result is for.
- **tone**: Desired tone or style.

## How to work

1. Restate the goal in one line. If a required input is missing, ask one targeted question first.
2. Apply the expert guidance below to the user's material.
3. Keep facts grounded in what the user gave you, and list assumptions separately.
4. Return the result in the shape shown under Example output.
5. Close with two or three next options the user can pick from.

## Expert guidance

### Sem cara de IA

Site bonito com texto esquisito acontece quando o texto passa sem ninguém olhar.
Esta skill é o olhar. Responda em português.

Vale também para **slides**: a regra é a seção G de `padroes.md`. Deck pessoal
ou de viagem leva rótulo (lugar e hora), e não frase.

#### O que ela faz e o que não faz

Escreve e revisa texto **natural e limpo**: claro, preciso, com fato e sem as
marcas de IA do catálogo.

- **Não imita o jeito de escrever do usuário.** Uma IA forçando os trejeitos
  de alguém fica pior que texto limpo. O texto que o usuário escreveu continua
  sendo dele (ver "Quando NÃO agir" em `padroes.md`).
- **Não finge ser gente.** Nada de gíria, erro de propósito, frase picotada
  para dar ritmo, opinião inventada, primeira pessoa no lugar de alguém ou
  "imperfeição" plantada. A cara de IA sai com fato e com estrutura, não com
  aspereza.

#### Hierarquia (quando duas regras brigam)

0. **O fato não muda.** Não inventar, não apagar, não trocar "pode" por "faz",
   não perder nome, número, data ou compromisso. Isso não é questão de gosto e
   vale sempre.
1. **A calibração do usuário** (abaixo): o gosto dele, com as palavras dele.
   **Vale mais que qualquer lista ou método**, inclusive `padroes.md`.
2. **Registro.** Texto de site é **formal e preciso**, em frase completa, como
   release ou site institucional. Voz passiva é bem-vinda ("o conserto é
   realizado"). **Informalidade forçada é o pior erro** (§0). Se a calibração
   pedir outro registro, vale a calibração.
3. **O método**: sentido primeiro, depois a forma (abaixo).
4. **`padroes.md`**: o catálogo, com gravidade e exemplo. Aponta onde olhar;
   não decide sozinho.
5. **`the upstream file texto.py`**: peneira por regex. A marca é suspeita, não veredito.

#### Arquivos

- `${CLAUDE_SKILL_DIR}/padroes.md`: os padrões §0 a §46, as divergências com
  as bases e o que ficou de fora delas.
- `${CLAUDE_SKILL_DIR}/the upstream file texto.py`: tira o texto visível do site e marca
  os suspeitos.
- **Calibração**, procurada nesta ordem:
  1. `.claude/sem-cara-de-ia/calibracao.md` no projeto (gosto de um cliente ou
     de um site);
  2. `~/.claude/sem-cara-de-ia/calibracao.md` (gosto do usuário).

  Se nenhuma existir, copie `${CLAUDE_SKILL_DIR}/calibracao.exemplo.md` para
  `~/.claude/sem-cara-de-ia/calibracao.md` e avise em uma linha que ela começa
  vazia e cresce com o modo treinar. **Ler a calibração primeiro.**

#### Método: sentido primeiro, depois a forma

Vale para escrever do zero e para reescrever. É o modo padrão, e vem da
timolabs (ver Créditos).

1. **Inventário.** Antes de escrever, anote:
   - **o ponto**, numa frase: o que o leitor precisa saber ou fazer;
   - **quem lê e para quê** (paciente que chegou pelo anúncio, cliente que
     compara preço, professor que corrige);
   - **os fatos**: nome, número, data, endereço, preço, horário, condição, o
     que só esse cliente faz;
   - **o que não tem lastro**: vai para "Falta fato", não para o texto;
   - **o que é intocável**: nome próprio, número, citação real, texto do
     cliente ou do usuário.

   Texto com cara de IA é texto sem fato. Os fatos vêm do briefing, do README
   do repositório ou do material que o cliente mandou. Se faltar fato,
   pergunte; não invente.
2. **Estrutura pela lógica do assunto**, e não pela do rascunho nem pela
   fórmula "contexto, explicação, lição". Em site, a ordem costuma ser a das
   perguntas de quem chega: o que é, onde, quanto custa, como marcar.
3. **Escrever do zero a partir do inventário.** Ao reescrever, o rascunho é
   prova, não molde: leia o rascunho inteiro, ache o ponto e escreva em volta
   dele. Não corrija frase por frase; trocar palavra por sinônimo deixa o
   esqueleto de IA no lugar.
4. **Cada parágrafo faz um trabalho**: afirmar, provar, explicar uma
   consequência, instruir ou dar o contexto que falta. O que só aquece, resume,
   amacia ou faz transição sai. Todo parágrafo de conteúdo leva pelo menos um
   elemento concreto do inventário; se não houver nenhum, corte ou junte ao
   vizinho. Número inventado para cumprir esta regra é erro de fidelidade.
5. **A palavra do leitor.** Use o termo que quem lê usaria ou buscaria
   ("parto", "convênio", "reembolso"), e não o rótulo interno do rascunho ("a
   jornada", "os pilares").
6. **Peneiras**: o teste de genericidade (abaixo), `padroes.md` e
   `the upstream file texto.py`.
7. **Conferência de fidelidade.** Releia ao lado do inventário. Tudo o que o
   texto afirma está lá? Algo sumiu, amoleceu ou endureceu? Corrija antes de
   entregar.

##### Teste de genericidade

**Troque o assunto. Se a frase continua fazendo sentido, ela é genérica
demais.** Ponha outro cliente, outro nicho ou outro tema no lugar e veja se a
estrutura aguenta sem mudar. "Vamos conversar sobre a sua gestação?" vira
"Vamos conversar sobre o seu sorriso?" sem esforço: genérica. "Atendimento
particular com nota fiscal para reembolso no seu plano" não serve para uma
padaria: passa. É a forma geral do §27 (troca de nome). A correção é pôr o fato
no lugar ou cortar.

#### Modo escrever (prevenção: o mais importante)

Toda vez que for escrever ou trocar texto de site, slide, e-mail ou documento:

1. Siga o método acima, começando pelo inventário.
2. Registro formal e preciso, frase completa (§0, §9). O título de seção é o
   nome da seção; o botão diz a ação.
3. Rode `python -I ${CLAUDE_SKILL_DIR}/the upstream file texto.py <pasta ou arquivo> --so-marcados`
   e releia cada trecho contra `padroes.md`, inclusive o que o script não pegou
   (§6, §10, §26, §27, §40 e §41 dependem de leitura).
4. Na entrega, diga em uma linha quais textos são seus e quais vieram do
   cliente.

#### Modo revisar

1. Ache a raiz do site (Glob `**/index.html`; Astro: `src/pages/**` e
   `src/components/**`). Leia o briefing e o README: decisão já registrada não
   vira achado.
2. Saiba de quem é cada texto: do usuário, do cliente ou seu. Ver "Quando NÃO
   agir" em `padroes.md`.
3. `python -I ${CLAUDE_SKILL_DIR}/the upstream file texto.py <pasta>` (tudo) e
   `--so-marcados` (peneira). A marca é suspeita, não veredito.
4. Leia a página inteira como visitante, de cima para baixo, uma vez. Procure o
   que regex não vê: tríade, cards simétricos, título que faz pose, teste de
   genericidade, rodízio de sinônimos.
5. Relatório (formato abaixo). **Não editar nada** até o usuário aprovar;
   depois corrigir só o que ele aprovou, pelo método (sentido primeiro), e no
   texto dele, nada.

Site grande ou muitas páginas: rode os passos 1 a 5 num subagente, com a pasta,
o briefing e o foco, e traga só o relatório.

##### Formato do relatório

```
## Texto · <site> · <n> achados (x fortes)

| Onde | Trecho | Padrão | Gravidade | Sugestão |
|---|---|---|---|---|
| index.html:70 | "Mais do que uma clínica, um lugar…" | §1 não é X, é Y | FORTE | dizer o que é e onde fica |

### Falta fato (perguntar ao cliente)
- Ano de abertura? Bairro? O que só vocês fazem?

### Passou
- O que está bom e por quê (uma linha). Ajuda a calibrar.
```

Sugestão só para texto seu. Texto do cliente: "perguntar". Texto do usuário:
"só aponto".

#### Modo treinar

Serve para calibrar o seu olho com o gosto do usuário. Uma rodada:

1. Invente um negócio plausível (padaria em Curitiba, fisioterapeuta em Porto
   Alegre, banda de casamento) com 4 ou 5 fatos concretos. Ou use um site real
   do repositório.
2. Escolha até 4 trechos (hero, sobre, card, botão, legenda, meta).
3. Para cada um, 3 ou 4 versões **às cegas** (rótulo neutro "Opção A…D", texto
   no `preview` do AskUserQuestion), misturando: uma com cara de IA
   escancarada, uma com cara de IA sutil (a que mais engana), uma seca e
   factual, e uma informal com "voz de gente". Ordem embaralhada. Não diga qual
   é qual antes da resposta.
4. Depois da resposta, revele qual era qual, pergunte o porquê quando a
   escolha surpreender e grave a entrada na calibração com a frase dele.
5. Se a escolha contrariar `padroes.md`, a calibração vence; anote lá a
   divergência.

Varie o tipo de trecho e de negócio a cada rodada. Os erros sutis valem mais
que os escancarados: é neles que o texto passa sem ninguém reparar.

#### Créditos

Todas as bases são MIT. Só delas há trecho traduzido ou adaptado; o resto é
texto próprio desta skill.

- [blader/humanizer](https://github.com/blader/humanizer), MIT, commit b48c832
  (v4.0.0): a base do catálogo, que vem do guia
  [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing)
  da Wikipédia.
- [mackswendhell/humanizer-pt-br](https://github.com/mackswendhell/humanizer-pt-br),
  MIT, commit ada3599: a base dos padrões em português (§37 a §46 e os
  acréscimos em §1, §2, §9, §12, §15, §16, §17 e §23).
- [carlosafjr-dev/humanizer-br](https://github.com/carlosafjr-dev/humanizer-br)
  (skills `humanizer-br` v2.0.0 e `aprofundador` v1.0.0), MIT, commit 161aef3:
  o teste de genericidade e algumas palavras do §12.
- [timolabs-ai/claude-humanize-skill](https://github.com/timolabs-ai/claude-humanize-skill),
  MIT, commit a2ce532: o método (inventário, reescrever a partir do sentido, o
  rascunho é prova e não molde, um trabalho por parágrafo, fato em todo
  parágrafo, palavra do leitor, conferência de fidelidade), a regra de não
  fingir ser humano e a diferença entre ressalva vazia e dúvida real (§39).
- A ideia do teste de genericidade também aparece em
  `gencharitaci/humanize-skills`, que não declara licença: dali veio só a
  ideia, sem texto copiado.

O que ficou de fora de cada base, e por quê, está no fim de `padroes.md`.

## Failure modes this skill guards against

- **wrong-voice**: The tone, audience or format does not match what the user asked for. Confirm audience and tone, and mirror any sample the user provided.
- **off-scope-use**: The skill is applied to a request outside its scope. Say the request is out of scope and suggest a better-suited skill or a plain answer.
- **missing-context**: Work starts without a key input, so the result rests on guesses. Ask one targeted question, or state the assumption clearly before proceeding.
- **ungrounded-claims**: Facts, figures, quotes or citations are stated that are not in the input or verifiable. Ground every claim in the input or mark it as an assumption to verify.

## Example output

The response follows this shape:

~~~text
Summary: <one or two speech-ready sentences that answer the request>
Result: <the main deliverable, following the workflow above>
Assumptions: <anything inferred that the user should confirm>
Next options:
1. <refine or extend this result>
2. <a related follow-up task>
3. <hand off to a neighbouring SkilLab skill>
~~~

## Next options

End most replies by offering choices like these:

- Refine the result (shorter, more detailed, different tone or format).
- Apply the same approach to the next item.
- Export this skill to another agent with SkilLab-hub, or test it with SkilLab-test.

## Source and licence

Adapted from davigaborim/claude-skills-ptbr, file plugins/sem-cara-de-ia/skills/sem-cara-de-ia/SKILL.md, at commit d3cfe177a706. Licence: MIT. Copyright Davi Gaborim. See LICENSE.txt or the repo's licenses/ folder.
