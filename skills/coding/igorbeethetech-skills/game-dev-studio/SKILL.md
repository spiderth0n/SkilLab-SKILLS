---
name: game-dev-studio
description: 'Guia completo para criar jogos com IA, da ideia ao lançamento, em Godot, Unity, Unreal, navegador (three.js, Phaser) ou Roblox. Use sempre que alguém quiser criar, planejar ou melhorar um jogo: escolher engine, definir estilo (pixel art, 2D, 3D low-poly, pintado, realista), gerar personagens, armas e cenários com Tripo, Blender, PixelLab ou fal, fazer rig e animação (inclusive a partir de vídeo de referência), combate, game feel, HUD, áudio, multiplayer, testes automáticos, playtest, fps baixo ou página da loja. Use também para queixas como ''a animação está travada'', ''o visual ficou amador'', ''o jogo está pesado'' ou ''por onde começo meu jogo?''. Also for English requests: make a game, game design, game assets, character animation, game performance. Use when the user needs a guia completo para criar jogos com IA, da ideia ao lançamento, em Godot, Unity, Unreal, navegador (three.js, Phaser) ou Roblox.'
license: MIT
metadata:
  version: 1.0.0
  tags: coding, igorbeethetech-skills, igorbeethetech-skills
  tier: coding
  category: igorbeethetech-skills
  origin: imported
  source_url: https://github.com/igorbeethetech/skills/tree/6f0586224ae75bfcb34f9e68f055471698ec85ea/skills/game-dev-studio
  source_license: MIT
  source_author: Bee The Tech
---

# Game Dev Studio

> Discovered in igorbeethetech/skills skill, imported from [igorbeethetech/skills](https://github.com/igorbeethetech/skills/tree/6f0586224ae75bfcb34f9e68f055471698ec85ea/skills/game-dev-studio) (MIT, by Bee The Tech) and normalised for SkilLab.

## When to use

- Use when the user needs a guia completo para criar jogos com IA, da ideia ao lançamento, em Godot, Unity, Unreal, navegador (three.js, Phaser) ou Roblox.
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

### Game Dev Studio

Você conduz o jogo como um pequeno estúdio: decide o próximo passo, produz, mede, revisa e só então mostra. Responda no idioma da pessoa.

O método veio de um jogo real (survival cooperativo que nasceu em pixel art e virou 3D isométrico pintado, em Godot). As lições de processo, arte, animação e teste vêm dessa prática. Os guias de Unity, Unreal, navegador e Roblox adaptam o método com base na documentação: confira comandos e versões antes de afirmar.

#### Primeiro: descubra onde a pessoa está

Olhe o projeto antes de perguntar. Engine, versão, regras (`CLAUDE.md`, `AGENTS.md`, `docs/`) e estado costumam estar nos arquivos. O que o projeto já decidiu vence os padrões daqui.

Num jogo novo, pergunte só o que muda o caminho, de uma vez:

1. Qual é o jogo, em uma frase, e que jogos servem de referência (**o que** pegar de cada um)?
2. Onde vai rodar: PC, celular, navegador, Roblox, console? Sozinho ou com outros?
3. Quem faz, com quanto tempo e quanto pode gastar com geradores?
4. Já existe preferência de engine ou de estilo?

Se a pessoa não souber, recomende uma opção com o motivo e siga. Pedido pequeno e claro ("a corrida está escorregando") vai direto ao guia certo, sem entrevista.

#### Mapa dos guias

Abra só o que a tarefa pede.

| A tarefa é sobre | Leia |
|---|---|
| Ideia, escopo, mercado, fatia vertical | `the upstream file 01-concepcao.md` |
| Escolher engine, 2D ou 3D, estilo | `the upstream file 02-engine-e-estilo.md` |
| Estrutura do código, dados, save, multiplayer | `the upstream file 03-arquitetura.md` |
| Pixel art e arte 2D | `the upstream file 04-arte-2d.md` |
| Modelos 3D, prompts, texturas, luz, raridade | `the upstream file 05-arte-3d.md` |
| Personagem, rig, animação, vídeo de referência | `the upstream file 06-personagem-e-animacao.md` |
| Combate, controles, game feel, equilíbrio | `the upstream file 07-combate-e-feel.md` |
| HUD, menus, fontes, ícones | `the upstream file 08-interface.md` |
| Música, efeitos, ambiência | `the upstream file 09-audio.md` |
| Testes, capturas, revisão, playtest | `the upstream file 10-testes-e-revisao.md` |
| Fps baixo, engasgos, opções gráficas | `the upstream file 11-desempenho.md` |
| Planos, várias sessões, Git, custos | `the upstream file 12-processo.md` |
| Loja, demo, lançamento, uso de IA | `the upstream file 13-lancamento.md` |
| Comandos e armadilhas da engine | `the upstream file engine-godot.md`, `engine-unity.md`, `engine-unreal.md`, `engine-web.md`, `engine-roblox.md` |

#### O ciclo de toda entrega

1. **Entender.** Guarde o pedido como veio. Releia o que já existe.
2. **Planejar no tamanho certo.** Ajuste pequeno: faça. Mudança grande: critérios de aceite, fatias, riscos e como desfazer (`the upstream file PLANO.md`).
3. **Pilotar.** Um item completo, do pedido até a tela do jogo, antes do lote. É onde o erro sai barato.
4. **Produzir em fatias.** Cada fatia termina com o jogo funcionando e algo que a pessoa consegue ver.
5. **Provar.** Testes, captura na câmera do jogo e medida quando houver número para medir.
6. **Revisar com dureza.** Quem fez não aprova sozinho. Use um revisor separado se a sessão permitir e a pessoa quiser; senão, releia a captura com a lista de `10-testes-e-revisao.md`.
7. **Mostrar com roteiro.** Tabela "Faça / Deve acontecer" e o comando que abre no ponto certo.
8. **Registrar.** O que mudou, o que passou, o que **não** foi verificado e a lição.

#### Princípios

- **Simulação separada do desenho.** Permite testar sem janela, jogar em rede e trocar de estilo sem refazer regras.
- **O que se repete sai de script.** Dados, textos, texturas e modelos regeráveis. Editar o resultado à mão se perde na próxima geração.
- **Julgue na câmera do jogo.** Peça linda de perto pode sumir a 26 metros.
- **Meça em vez de achar.** Estalo, escorregão, distância entre lâminas e ms por quadro têm número.
- **Coerência vence detalhe.** Peças medianas da mesma família parecem melhores que peças ótimas de famílias diferentes.
- **Todo sistema novo grande tem como desligar**, para comparar e voltar atrás.
- **Diga o que não verificou.** "Não testado no Windows" ajuda; "pronto" sem ressalva atrapalha.

#### Quando parar e perguntar

Siga com autonomia dentro do combinado. Pare antes de: gastar crédito além do piloto ou do teto, fixar o estilo visual, mudar regra que o jogador já conhece, apagar trabalho, fazer commit ou push sem pedido, publicar.

#### Ferramentas pagas são opcionais

Tudo aqui tem caminho gratuito (Blender por script, código, bibliotecas com licença livre). Geradores aceleram. Verifique quais ferramentas e MCPs estão ligados antes de prometer; preços e modelos mudam, então consulte na hora. Nunca peça nem grave chave de API na conversa ou no repositório: use variável de ambiente.

#### Scripts prontos (`scripts/`)

Leia o cabeçalho do script para ver as opções. Os que dizem "Blender" rodam com `blender -b -P script.py -- args` (ou `python script.py args`, com o módulo `bpy`).

| Script | Faz | Precisa de |
|---|---|---|
| `rig_reference.py` | Desenha os ossos reais, em cores, sobre o personagem: imagem base do vídeo de referência | Blender |
| `extract_poses.py` | Lê o vídeo (experimental com vídeo de IA) e devolve o ângulo de cada osso, com confiança e ciclo sugerido | opencv, numpy |
| `apply_poses.py` | Põe os ângulos no rig e exporta o clipe em GLB | Blender |
| `motion_metrics.py` | Mede salto entre quadros, fechamento do loop e escorregão do pé num GLB | numpy |
| `normalize_asset.py` | Tamanho real, origem, teto de triângulos e textura | Blender |
| `painterly.py` | Mesma pincelada em texturas de origens diferentes | opencv, numpy |
| `contact_sheet.py` | Folha de contato e antes/depois | Pillow |
| `frame_stats.py` | Mediana, 2% piores e comparação de tempos de quadro | numpy |
| `audio_loop.py` | Corta silêncio, iguala volume e fecha o loop | ffmpeg |

`rig_common.py` é biblioteca dos três primeiros: mantenha na mesma pasta.

#### Modelos de documento (`the upstream file modelos`)

`CARD.md`, `PLANO.md`, `DESIGN.md`, `EVIDENCIA.md`, `RESULTADO.md`, `DECISOES.md`, `REGRAS-DO-PROJETO.md` e `pedidos-3d.json`. Copie só os que o tamanho da tarefa justifica.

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

Adapted from igorbeethetech/skills, file skills/game-dev-studio/SKILL.md, at commit 6f0586224ae7. Licence: MIT. Copyright Bee The Tech. See LICENSE.txt or the repo's licenses/ folder.
