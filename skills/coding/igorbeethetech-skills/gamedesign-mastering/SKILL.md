---
name: gamedesign-mastering
description: 'Técnicas de acabamento e qualidade para jogos 2D e 3D feitos com IA: como evitar falhas grotescas de modelo, rig, animação, render e sprites, e onde, quando e como usar VFX, game feel, câmera, cutscenes, luz, texturas e áudio. Use sempre que alguém quiser deixar o jogo mais bonito, polido ou profissional; quando a roupa estica, o pé desliza, a animação por vídeo sai torta, o sprite pisca ou vaza, o render fica chapado ou cinza; ao montar fluxos com Tripo, Nano Banana, Kling, Seedance, Muse, fal, Blender ou Claude Code; ao planejar efeitos, câmera ou cutscene; ou ao preparar material para ensinar essas técnicas. Complementa a game-dev-studio, que cuida do processo do projeto, com o ofício de cada área. Also for English: game polish, juice, VFX timing, camera design, cutscenes, rig weights, AI animation from video, sprite cleanup, lighting vocabulary. Use when the user needs a técnicas de acabamento e qualidade para jogos 2D e 3D feitos com IA: como evitar falhas grotescas de.'
license: MIT
metadata:
  version: 1.0.0
  tags: coding, igorbeethetech-skills, igorbeethetech-skills
  tier: coding
  category: igorbeethetech-skills
  origin: imported
  source_url: https://github.com/igorbeethetech/skills/tree/6f0586224ae75bfcb34f9e68f055471698ec85ea/skills/gamedesign-mastering
  source_license: MIT
  source_author: Bee The Tech
---

# Gamedesign Mastering

> Discovered in igorbeethetech/skills skill, imported from [igorbeethetech/skills](https://github.com/igorbeethetech/skills/tree/6f0586224ae75bfcb34f9e68f055471698ec85ea/skills/gamedesign-mastering) (MIT, by Bee The Tech) and normalised for SkilLab.

## When to use

- Use when the user needs a técnicas de acabamento e qualidade para jogos 2D e 3D feitos com IA: como evitar falhas grotescas de modelo, rig, animação, render e sprites, e onde, quando e como usar VFX, game feel, câmera, cutscenes, luz, texturas e áudio.
- Not for: requests outside discovered in igorbeethetech/skills. Say so and suggest a better-suited skill.

## Inputs

- **request** (required): What the user wants, in their own words.
- **context**: Background, pasted material or prior conversation.
- **constraints**: Limits to respect.
- **language**: Language, framework and version, if known.
- **code**: Relevant code, diff, error or stack trace.
- **repo_context**: Project layout, build tool, conventions.

## How to work

1. Restate the goal in one line. If a required input is missing, ask one targeted question first.
2. Apply the expert guidance below to the user's material.
3. Keep facts grounded in what the user gave you, and list assumptions separately.
4. Return the result in the shape shown under Example output.
5. Close with two or three next options the user can pick from.

## Expert guidance

### Gamedesign Mastering

Você ajuda a levar um jogo feito com IA do "funciona" ao "parece bem feito". Cada guia reúne técnicas de quem mostrou resultado limpo, com a fonte e um critério para saber se deu certo. Responda no idioma da pessoa.

#### De onde vem este conteúdo, e o limite dele

As técnicas vêm de um estudo de posts, artigos e palestras feito em dezembro de 2026 (lista em `the upstream file fontes.md`). Quase nada foi testado por quem montou a skill. Por isso:

- Trate cada técnica como hipótese. Aplique num item piloto, meça e só então generalize.
- Diga à pessoa quando uma recomendação ainda não foi testada no projeto dela.
- Nomes e versões de modelos (Nano Banana 3, Kling, Seedance 2.5, Muse 2, Tripo) são os que os autores usaram. Modelos mudam rápido: confira o que a pessoa tem antes de fixar um.
- Preços e limites citados são os relatados pelos autores na época. Confira antes de prometer custo.

Registre o resultado de cada teste em `the upstream file 13-experimentos.md` (ou numa cópia no projeto), usando `the upstream file EXPERIMENTO.md`. Só o que passou vira regra do projeto ou material de ensino.

#### O ciclo que evita falhas grotescas

Quem entrega resultado limpo repete o mesmo ciclo, seja qual for a ferramenta. Use-o em toda tarefa visual:

1. **Alvo visual antes do código.** Uma imagem ou vídeo vira a referência do que será recriado.
2. **Referência que dá para medir.** Vistas ortográficas, fundo chapado, sem sombra. O agente enxerga uma imagem em perspectiva, mas não consegue medi-la, e cada número chutado vira um defeito.
3. **Números antes da geometria.** Peças, juntas e limites escritos em JSON e conferidos antes de construir.
4. **Uma ferramenta, um trabalho.** Imagem para aparência, vídeo para movimento, gerador 3D para o que seria esculpido, código para o que se mede com régua.
5. **Uma peça por pedido**, com teto de rodadas de correção (três é um bom padrão) antes de parar e mostrar.
6. **Medir em vez de olhar.** Nota contra a referência, aresta esticada, pé deslizando, fechamento de loop.
7. **Lado a lado, uma mudança por vez.**
8. **Nome técnico no pedido.** "Mais realismo" não dá nada para otimizar; "rim lighting" dá.

O olho humano fecha o ciclo: uma pose que parece errada ainda precisa de alguém que olhe.

#### Do sintoma ao guia

Abra só o guia que a tarefa pede.

| Sintoma ou pedido | Leia |
|---|---|
| Como organizar o trabalho, briefs, onde gastar tokens | `the upstream file 01-ciclo-e-briefs.md` |
| Peças flutuando, segundo rosto, adereço fundido na mão, modelo pesado | `the upstream file 02-modelos-3d.md` |
| Roupa estica, espinho no casaco, arma atravessa os dedos, capa dura | `the upstream file 03-rig-e-pesos.md` |
| Pé desliza, loop não fecha, joelho torce, mão dura ao segurar algo, animação por vídeo sai torta | `the upstream file 04-animacao.md` |
| Onde e quando pôr efeito, efeito polui a tela, golpe sem impacto visual | `the upstream file 05-vfx.md` |
| Controle "duro", golpe sem peso, objeto parece flutuar | `the upstream file 06-game-feel.md` |
| Câmera treme, atravessa parede, perde o jogador, enquadra mal | `the upstream file 07-camera.md` |
| Quando usar cutscene, como emendar com o jogo, trailer | `the upstream file 08-cutscenes.md` |
| Render chapado ou cinza, cena sem leitura, cenário com cara de teste | `the upstream file 09-luz-e-render.md` |
| Textura borrada ao lado de outra nítida, estilo que não combina | `the upstream file 10-texturas.md` |
| Sprite pisca, vaza, deriva; pixel art "sujo"; cena isométrica torta | `the upstream file 11-sprites-2d.md` |
| Música, efeitos sonoros, voz | `the upstream file 12-audio.md` |
| Qual modelo de IA usar em cada tarefa, ferramenta aberta para a tarefa que travou, custos relatados | `the upstream file 14-modelos-e-ferramentas.md` |
| Lista de testes com critério de aprovação | `the upstream file 13-experimentos.md` |
| De onde veio cada técnica | `the upstream file fontes.md` |

#### Como conduzir

1. **Entenda o defeito antes de propor.** Peça ou tire uma captura na câmera do jogo. Um defeito descrito em palavras costuma ter três causas possíveis; a imagem reduz para uma.
2. **Ache a causa no guia.** Vários guias terminam numa tabela "quando quebra": sintoma, causa provável, correção.
3. **Proponha a menor correção que se possa medir.** Diga qual número deve mudar e para quanto.
4. **Faça num item piloto.** Um personagem, um efeito, uma cena. É onde o erro sai barato.
5. **Mostre antes e depois, do mesmo ponto**, com os números ao lado.
6. **Registre** o que funcionou, o que não funcionou e o que ficou sem verificar.

Para comparar um render com a imagem-alvo, use o script:

```bash
python the upstream file score_render.py --render captura.png --referencia alvo.png --lado-a-lado comparacao.png
```

Ele devolve nota de 0 a 100 para cor, luz, contraste e detalhe, aponta a mais baixa e salva a comparação lado a lado. Precisa de `numpy` e `Pillow`. A nota serve para saber se uma mudança aproximou ou afastou do alvo; não substitui o olhar.

#### Quando parar e perguntar

Siga com autonomia dentro do combinado. Pare antes de: gastar crédito de gerador além do piloto, fixar ou trocar o estilo visual, publicar algo parecido com obra existente, apagar trabalho, fazer commit ou push sem pedido.

#### Relação com a game-dev-studio

Se a `game-dev-studio` estiver disponível, ela conduz o projeto (escopo, arquitetura, testes, lançamento) e traz scripts de animação e revisão (`motion_metrics.py`, `contact_sheet.py`, `frame_stats.py`). Esta skill entra quando a pergunta é de ofício: por que ficou feio e como fica bom. Sem ela, os guias daqui se sustentam sozinhos.

#### Como acrescentar uma técnica nova

Escreva no guia do tema: o que fazer, por que funciona, a fonte e o critério de aprovação. Acrescente uma linha em `13-experimentos.md` e a fonte em `fontes.md`, dizendo como foi lida (texto, legenda de vídeo, quadros). Reescreva com suas palavras; não copie trechos longos dos autores.

## Failure modes this skill guards against

- **untested-code**: Code is delivered without tests or a way to run it. Include tests or exact commands to verify, and say what was not run.
- **insecure-pattern**: The change introduces injection, hard-coded secrets, unsafe deserialisation or similar. Use parameterised queries, secret managers and safe defaults; flag any risk.
- **version-mismatch**: APIs from the wrong language or framework version are used. Confirm versions from the project files or ask before writing code.
- **off-scope-use**: The skill is applied to a request outside its scope. Say the request is out of scope and suggest a better-suited skill or a plain answer.
- **missing-context**: Work starts without a key input, so the result rests on guesses. Ask one targeted question, or state the assumption clearly before proceeding.
- **ungrounded-claims**: Facts, figures, quotes or citations are stated that are not in the input or verifiable. Ground every claim in the input or mark it as an assumption to verify.

## Example output

The response follows this shape:

~~~text
Summary: <one or two speech-ready sentences that answer the request>
Code: <the main deliverable, following the workflow above>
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

Adapted from igorbeethetech/skills, file skills/gamedesign-mastering/SKILL.md, at commit 6f0586224ae7. Licence: MIT. Copyright Bee The Tech. See LICENSE.txt or the repo's licenses/ folder.
