---
name: passar-o-bastao
description: Fecha uma sessão longa sem perder nada - grava o estado (o que ficou pronto, decisões, o que falta, armadilhas, arquivos) num arquivo e devolve um prompt curto para colar na sessão nova. Usar quando o usuário disser 'faça um prompt para eu colar e continuar', 'vou continuar de outra sessão', 'a sessão tá enorme', 'salva o estado', 'passa o bastão', 'handoff'. Não continua o trabalho nem dá /clear sozinho. Use when the user needs a fecha uma sessão longa sem perder nada - grava o estado (o que ficou pronto, decisões, o que falta, armadilhas, arquivos) num arquivo e devolve um prompt curto para colar na sessão nova.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, davigaborim-claude-skills-ptbr, davigaborim-claude-skills-ptbr
  tier: handy
  category: davigaborim-claude-skills-ptbr
  origin: imported
  source_url: https://github.com/davigaborim/claude-skills-ptbr/tree/d3cfe177a706817278a2be5c4e8cc32116bfa3f1/plugins/passar-o-bastao/skills/passar-o-bastao
  source_license: MIT
  source_author: Davi Gaborim
---

# Passar O Bastao

> Discovered in davigaborim/claude-skills-ptbr skill, imported from [davigaborim/claude-skills-ptbr](https://github.com/davigaborim/claude-skills-ptbr/tree/d3cfe177a706817278a2be5c4e8cc32116bfa3f1/plugins/passar-o-bastao/skills/passar-o-bastao) (MIT, by Davi Gaborim) and normalised for SkilLab.

## When to use

- Use when the user needs a fecha uma sessão longa sem perder nada - grava o estado (o que ficou pronto, decisões, o que falta, armadilhas, arquivos) num arquivo e devolve um prompt curto para colar na sessão nova.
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

### Passar o bastão

Sessão longa fica cara, porque cada mensagem relê a conversa inteira, e o
modelo começa a esquecer o que foi decidido lá atrás. A saída é gravar o
estado num arquivo que a próxima sessão lê, e começar de novo com um prompt
curto.

#### 1. Juntar os fatos (sem inventar)

- `git status --short`, `git branch --show-current` e `git log --oneline -5`
  em cada repositório que esta conversa tocou.
- O que a conversa decidiu, por quê, o que ficou pela metade e o que deu
  errado no caminho. Só o que de fato aconteceu.

#### 2. Onde gravar

Nesta ordem, o primeiro que servir:

1. **O lugar que o projeto já usa.** Se o `CLAUDE.md` (ou o README) diz onde
   fica a nota ou o diário do projeto, grave lá.
2. **Um arquivo de estado no repositório:** `.claude/estado/<assunto>.md` na
   raiz. Não faça commit dele, a não ser que o usuário peça ou o `CLAUDE.md`
   mande. Se o repositório for de equipe ou de terceiros, prefira a opção 3.
3. **Fora de qualquer repositório:** `~/.claude/estado/AAAA-MM-DD-<assunto>.md`.

No arquivo, use **uma** seção `## Estado em DD/MM/AAAA` e substitua a anterior,
se existir. O estado velho não se acumula. Pendência resolvida sai da lista.

#### 3. O que vai no estado (até ~40 linhas)

1. Objetivo, numa linha.
2. O que ficou pronto, com hash de commit ou o caminho do arquivo.
3. Decisões e o porquê de cada uma.
4. O que falta, em ordem, com o primeiro passo bem concreto.
5. Armadilhas: o que quebrou, o que não funciona e o que não se deve repetir.
6. Arquivos-chave e os comandos para subir e testar.

Se apareceu uma preferência nova do usuário, ela vai para a memória (ou para o
`CLAUDE.md`, se ele preferir), e não para o estado.

#### 4. Fechar

Responda com o prompt num bloco de código, com no máximo 12 linhas, no formato
abaixo. Embaixo dele, uma linha só: "Abra uma sessão nova (ou /clear) e cole."

```
Continuação de <assunto>. Leia <caminho do arquivo>, seção "Estado em <data>",
antes de qualquer coisa.
Repositório: <pasta> (branch <x>, último commit <hash>).
Próximo passo: <primeiro passo concreto>.
Cuidado: <a armadilha principal, se houver>.
```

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

Adapted from davigaborim/claude-skills-ptbr, file plugins/passar-o-bastao/skills/passar-o-bastao/SKILL.md, at commit d3cfe177a706. Licence: MIT. Copyright Davi Gaborim. See LICENSE.txt or the repo's licenses/ folder.
