---
name: viagem-grande
description: Planeja viagem de vários dias em etapas, com a opinião do usuário entre elas - 1) como chegar (ônibus, trem, voo, passe regional), 2) onde dormir e quanto gastar antes da viagem (hostel, Airbnb, ingresso), 3) o que fazer. Usar em 'planeja a viagem', 'tenho um fim de semana livre', 'procura hostel', 'quanto vou gastar'. Nunca compra. O dia dentro de uma cidade é da skill roteiro. Use when the user needs a planeja viagem de vários dias em etapas, com a opinião do usuário entre elas - 1) como chegar (ônibus, trem, voo, passe regional), 2) onde dormir e quanto gastar antes da viagem (hostel, Airbnb, ingresso), 3) o que fazer.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, davigaborim-claude-skills-ptbr, davigaborim-claude-skills-ptbr
  tier: handy
  category: davigaborim-claude-skills-ptbr
  origin: imported
  source_url: https://github.com/davigaborim/claude-skills-ptbr/tree/d3cfe177a706817278a2be5c4e8cc32116bfa3f1/plugins/viagem/skills/viagem-grande
  source_license: MIT
  source_author: Davi Gaborim
---

# Viagem Grande

> Discovered in davigaborim/claude-skills-ptbr skill, imported from [davigaborim/claude-skills-ptbr](https://github.com/davigaborim/claude-skills-ptbr/tree/d3cfe177a706817278a2be5c4e8cc32116bfa3f1/plugins/viagem/skills/viagem-grande) (MIT, by Davi Gaborim) and normalised for SkilLab.

## When to use

- Use when the user needs a planeja viagem de vários dias em etapas, com a opinião do usuário entre elas - 1) como chegar (ônibus, trem, voo, passe regional), 2) onde dormir e quanto gastar antes da viagem (hostel, Airbnb, ingresso), 3) o que fazer.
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

### Viagem grande

Planeja viagens de mais de um dia, do calendário até a lista do que comprar.
**Não compra nada**: vai até a página de pagamento só se o usuário pedir, e para
lá. O dia dentro de uma cidade fica com a skill `roteiro`.

#### 0. Perfil e estado

- **Perfil:** `~/.claude/viagem/perfil.md` (o mesmo da `roteiro`). Se não
  existir, copie `${CLAUDE_PLUGIN_ROOT}/perfil.exemplo.md` para lá e pergunte o
  que falta, principalmente a seção "Viagem de vários dias": folga de
  baldeação, bagagem, limite do quarto privativo e regras de cupom.
- **Estado:** `~/.claude/viagem/plano.md` (agenda, uma seção por viagem e
  "Onde parou" no topo). Leia antes de começar e grave ao fim de cada etapa: a
  sessão pode cair e a próxima continua de onde parou.
- **Custos:** um JSON por viagem em `~/.claude/viagem/custos/<viagem>.json`.

Scripts em `${CLAUDE_SKILL_DIR}/scripts/` (Python só com a biblioteca padrão;
os `.js` rodam na página aberta no navegador).

#### Como conduzir (vale em todas as etapas)

- **Uma etapa por vez, e o usuário opina entre elas.** Só emende etapas se ele
  pedir para fazer tudo sozinho.
- **Data e cidade são ponto de partida.** As pessoas raramente têm certeza do
  que pedem: traga uma alternativa quando ela for melhor, em uma linha.
- **Regra que tira opção vira aviso**: "tirei X por causa da regra Y". As
  regras vêm do perfil. Padrões, se o perfil não disser: folga de 3 h em toda
  baldeação; bagagem grátis é só a bolsa pequena da companhia (easyJet
  45×36×20; Ryanair, Wizz e Vueling 40×30×20), e mais de 4 dias pede mala;
  cupom grande não se gasta em passagem barata.
- **Destino pelo desejo**, nunca só porque o ônibus é barato. Quando o pedido
  for "um lugar barato que eu queira ver", parta do preço, mas só entre os
  lugares que ele ainda não viu (lista no perfil).
- **Estados de uma viagem**: fechada → aprovada (aguardando compra) → ideia do
  usuário → ideia solta sua. Só o usuário muda o estado. Ideia dele pesa mais
  que a sua.
- Resposta em texto, curta, com tabela por viagem.

#### 1. Como chegar

1. **Agenda**: veja os dias livres onde o perfil disser (calendário,
   horário de aula). Diga o que cada janela custa em compromisso perdido.
2. **Preço visto na hora**, com data e link, nunca de memória:
   - ônibus (Flixbus e afins) no site da empresa, com todos os horários do dia
     e as trocas;
   - trem regional coberto pelo passe do perfil, se houver (na Alemanha, a skill
     `roteiro` tem o comando `trem`);
   - voos no Google Flights e no site das companhias de baixo custo;
   - trem fora do país de casa no site da operadora (SBB, SNCF, Trenitalia,
     Renfe, Ouigo).
3. Entregue por viagem: tabela dia | trecho | preço, total, a alternativa em
   uma linha e o que saiu por regra. Pare e espere a opinião dele.

#### 2. Onde dormir e o que pagar antes

Só depois do ok na etapa 1. Para cada noite que não é com anfitrião ou amigo,
uma cidade por vez (lote grande no navegador derruba a conexão):

1. **Booking, só hostels**, com as datas da noite:
   `https://www.booking.com/searchresults.html?ss=<Cidade>&checkin=AAAA-MM-DD&checkout=AAAA-MM-DD&group_adults=1&no_rooms=1&nflt=ht_id%3D203&selected_currency=EUR&lang=en-gb`
   e rode `the upstream file booking-cidade.js` na página (ferramenta de JavaScript do
   navegador). Numa chamada ele abre os 5 mais baratos com nota 8+ e traz, de
   cada um: cama, quarto individual e duplo (total da estadia), check-in,
   recepção 24 h e as coordenadas. Hostel só para um gênero que não é o do
   usuário fica de fora.
2. **Airbnb, quarto privativo**:
   `https://www.airbnb.com/s/<Cidade>/homes?checkin=...&checkout=...&adults=1&currency=EUR&locale=en&room_types%5B%5D=Private%20room`
   e rode `the upstream file airbnb-cidade.js` (os 4 mais baratos com nota 4,7+).
   **Abra o anúncio** que ficar perto do limite do perfil (e o mais barato de
   todos, mesmo fora) e rode `the upstream file airbnb-anuncio.js`: bairro, check-in e
   coordenadas. Se vier "?", rode de novo.
3. **Quarto individual**: se o privativo custa até o limite do perfil (padrão
   €10 por noite) a mais que a cama em dormitório, fica o privativo. Não é regra
   estrita: até €15 o script avisa e o usuário decide.
   **Hostel longe paga metrô.** Pesquise a tarifa de cada cidade e ponha em
   `transporte_local` (€0 se um passe do perfil cobre). O script compara preço
   + metrô e, por até €3/noite a mais, fica com o que dá para ir a pé. Marque
   `"ilha": true` no que só se chega de barco e `"ida": 1.50` na opção que tem
   tarifa própria.
4. Escreva o JSON da viagem (formato no topo de `the upstream file conferir.py`):
   transporte da etapa 1, as noites com `centro` (lat,lon da praça central),
   `chegada` e as opções com `coord`. Os limites do perfil entram em `"regras"`
   (ex.: `{"limite_privativo": 8}`). Rode
   `python ${CLAUDE_SKILL_DIR}/the upstream file perto.py --json <arquivo>`: ele calcula
   a caminhada até o centro e acha metrô, trem ou bonde a 600 m
   (OpenStreetMap).
5. Rode `python ${CLAUDE_SKILL_DIR}/the upstream file conferir.py <arquivo>`. Ele recusa
   preço sem link ou sem data; tira nota baixa, pouca avaliação, longe sem
   transporte e fora da cidade (dizendo por quê); avisa chegada antes do
   check-in ou tarde sem recepção; escolhe por cidade e soma **o que se gasta
   antes de viajar**: passagens + hospedagem + ingressos. Comida e transporte
   dentro da cidade ficam de fora. Se falhou, não mostre.
6. Entregue a saída do script e grave um resumo na seção da viagem no plano.
   Diga o que ficou de fora por regra e o que não foi conferido. Pare e espere.

#### 3. O que fazer

Para cada cidade, quando o usuário pedir, chame a skill `roteiro` com os dias e o
lugar onde ele dorme.

#### Nunca

Pagar, digitar cartão ou dado pessoal, fazer login pelo usuário, aplicar cupom
sem o ok, mudar o estado de uma viagem sozinho, mostrar preço de cache como se
fosse preço.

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

Adapted from davigaborim/claude-skills-ptbr, file plugins/viagem/skills/viagem-grande/SKILL.md, at commit d3cfe177a706. Licence: MIT. Copyright Davi Gaborim. See LICENSE.txt or the repo's licenses/ folder.
