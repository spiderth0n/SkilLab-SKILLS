# Padrões de texto com cara de IA (site em português)

Base: a skill [humanizer](https://github.com/blader/humanizer) (MIT, commit
b48c832, v4.0.0), que vem do guia
[Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing)
da Wikipédia. Adaptado para português e para texto de site, com casos reais
de sites revisados. A calibração do usuário (ver `SKILL.md`) vale mais que este
arquivo.

Os padrões em português de §37 a §46, e os acréscimos marcados com
*(humanizer-pt-br)* nos padrões antigos, vêm de
[mackswendhell/humanizer-pt-br](https://github.com/mackswendhell/humanizer-pt-br)
(MIT, commit ada3599), com palavras de
[carlosafjr-dev/humanizer-br](https://github.com/carlosafjr-dev/humanizer-br)
(MIT, commit 161aef3) e regras de
[timolabs-ai/claude-humanize-skill](https://github.com/timolabs-ai/claude-humanize-skill)
(MIT, commit a2ce532). Exemplos adaptados para texto de site. O que dessas
bases contradiz a calibração ficou de fora; ver "Divergências com as bases",
no fim.

Este arquivo é o **catálogo**. O jeito de escrever e de reescrever (sentido
primeiro, depois a forma) está no `SKILL.md`.

## Por que a IA escreve assim

O modelo escolhe a frase que serve para qualquer leitor e qualquer cliente.
Gente escolhe para um cliente só, então o texto dela é desigual e específico.
Quase todo padrão abaixo é uma forma de **falta de fato**: a frase faz pose
porque não tem o que contar. Por isso a correção raramente é trocar palavra
por sinônimo. É pôr o fato no lugar (bairro, ano, preço, nome, o que só esse
cliente faz) ou cortar.

Regra de ouro: **cada frase tem que dar ao visitante algo que ele não tinha.**

## Gravidade

- **FORTE**: um só já pede mudança (os marcados FORTE no título do padrão).
- **MÉDIO**: muda se aparecer duas vezes na página ou junto de outro padrão.
- **FRACO**: só conta com companhia. Sozinho, deixa.

---

## §0. Informalidade forçada · FORTE (o pior de todos)

Nas rodadas de treino que deram origem a este catálogo: quando a IA tenta não
soar como IA, ela vira "gente como a gente" e erra o tom, e isso foi julgado
pior que qualquer chavão. Às cegas, um parágrafo formal com "referência" e
"tradição e inovação" ganhou de três versões informais.

Procure: gíria e diminutivo de dono de loja ("a bike", "numa garagem"),
imperativo de conversa ("pergunta no WhatsApp", "manda uma foto"), mini
narrativa ("A garagem virou loja."), resposta seca de balcão ("Na hora."),
condicional de conversa ("se chegar até as 10h").
Correção: registro de **release ou texto institucional**. Frase completa,
sujeito claro, voz passiva quando cair bem.
> Antes: Pneu furado. Na hora. R$ 25 com a câmara.
> Depois (frase escolhida às cegas): Conserto é realizado imediatamente por R$ 25 (com câmara).

**Nunca corrija cara de IA deixando o texto mais informal.** O meio-termo é
formal e preciso, não descontraído.

Ordem de preferência nas rodadas de treino: **formal sem chavão > formal com
chavão > qualquer informal**. Passiva impessoal ("a reabilitação é
iniciada") ganha de primeira pessoa ("acompanhamos"). Período longo e bem
amarrado ganha de frase picotada. A frase do topo responde a dúvida prática
(convênio, endereço, preço); não promete prazo ("a maioria fica pronta no
mesmo dia", "em até 48 horas").

## A. Encenar em vez de dizer (os mais fortes)

### §1. "Não é X, é Y" · FORTE
Procure: *não é só, não é apenas, mais do que um, muito além de, não apenas…
mas, não se trata de…, é sobre…*; a versão em duas frases ("Não vendemos
casas. Realizamos sonhos."); a cauda negativa ("…, sem complicação",
"…, sem burocracia"); "Sem X, sem Y, apenas Z" *(humanizer-pt-br)*; e a
moldura "No fundo, X é…" / "Na essência, X é…" (timolabs).
Problema: nega uma coisa que ninguém disse para a outra parecer maior.
> Antes: Mais do que uma clínica, um lugar onde você é cuidado de verdade.
> Depois: Clínica de odontologia no Centro, aberta aos sábados.

Fica quando a negação corrige algo que o visitante de fato acha ("Não precisa
de encaminhamento").

### §2. Fecho de efeito · FORTE
Procure: frase curta no fim do bloco que repete o bloco; *e isso faz toda a
diferença, simples assim, é o que nos move, e é isso que nos torna únicos,
e isso importa, cada detalhe importa* *(humanizer-pt-br)*; frase que explica
o que o exemplo acabou de mostrar; parágrafo final que resume ou tira lição.
Caso real (site de um duo de música, reprovado): *"É um repertório que em boa
parte não existiria se o Duo não existisse."*
Correção: termine no último fato.

### §3. Frase que soa profunda · FORTE
Procure: *onde a tradição encontra a inovação, a arte de cuidar, cuidar é a
nossa linguagem, está no nosso DNA, a essência de*, "X é o Y de Z".
Correção: troque pelo que de fato acontece.

### §4. Anúncio antes do ponto · FORTE
Procure: *Descubra, Conheça, Venha conhecer, Prepare-se, Imagine, Sabe aquele
momento…?, E o melhor:, Seja bem-vindo*; pergunta retórica no hero.
Correção: comece pelo que é. Título de hero não convida, informa.

### §5. Discutir com ninguém · FORTE
Procure: resposta a objeção que não aparece em lugar nenhum ("Não importa se
você nunca fez academia…"), opção descartada que ninguém propôs.
Fica se é dúvida real que o cliente ouve no balcão (e aí vira FAQ).

## B. Ritmo de fórmula

### §6. Tríade forçada · MÉDIO
Procure: *qualidade, confiança e compromisso*; três cards de diferencial;
três adjetivos em fila; três frases curtas e uma lição.
Teste: cada item diz uma coisa diferente? Se dois são o mesmo, sobra um.
Três itens de verdade (três serviços que existem) ficam.

### §7. Mesma abertura em série · FRACO
Várias frases ou cards começando igual ("Nós…", "Aqui…", "Com…").

### §8. Travessão · FORTE no meio de frase
Procure: — e – com ou sem espaço, e ` -- `. Foi o primeiro corte pedido num
site real. Troque por vírgula, ponto, dois-pontos ou parênteses, ou reescreva.
Exceção DISCUTÍVEL: separador no `<title>` e no nome de aba ("Duo X · canto e
violão" é melhor; com travessão, aponte como FRACO).

### §9. Fragmentos e períodos curtos · FORTE
"Rápido. Seguro. Sem burocracia." / "Sem fila. Sem espera. Só você." / "Na
hora." / "São três mecânicos." Na revisão real: *"esses períodos curtos são
péssimos"*. Correção: juntar numa frase inteira com o fato ("O atendimento
leva até 20 minutos e não precisa de agendamento").
A timolabs chega na mesma regra por outro caminho: todo texto corrido em
frase completa, com sujeito e verbo; o fragmento de efeito ("O resultado?",
"Simples.", "Sem enrolação.") vira frase inteira ou sai. Título, rótulo,
célula de tabela e legenda em lista com · não contam como frase.

### §10. Cards simétricos · MÉDIO
Todo card com o mesmo tamanho, o mesmo molde (substantivo + adjetivo no
título, frase de 12 palavras embaixo). Gente escreve desigual: um item tem
uma linha, outro tem três porque tem mais a dizer.

### §11. Sujeito sumido · FRACO
"Feito para você." "Pensado em cada detalhe." Quem fez? O quê?
Atenção: **voz passiva não é problema** ("Conserto é realizado
imediatamente"). O problema é a frase sem verbo e sem fato.

## C. Inflar

### §12. Vocabulário de IA · MÉDIO (FORTE se 3 ou mais no mesmo bloco)
*jornada, experiência única/incrível/completa, excelência, transformar,
potencializar, elevar o/a, desbloquear, mergulhe, explore, fundamental,
crucial, robusto, sinergia, ecossistema, inovador, de ponta, vibrante,
cuidadosamente, meticuloso, sob medida, cada detalhe, inesquecível, você
merece, sua melhor versão, nossa paixão, apaixonados por, humanizado,
acolhedor, impecável, diferencial, soluções, compromisso com.*
Acréscimos *(humanizer-pt-br e humanizer-br)*: *cenário e panorama (em sentido
figurado), tapeçaria, mosaico, é um testemunho de, é uma prova de, papel
fundamental (vital, crucial), aprimorar, fomentar, cultivar (figurado),
alavancar, navegar (figurado), multifacetado, disruptivo, revolucionário,
transformador, insight, de tirar o fôlego, imperdível, encantador,
deslumbrante, marca indelével, profundamente enraizado.*
Não entram na lista, apesar de a humanizer-br proibir: *único, sólido,
essencial, eficiente, significativo*. Com fato ao lado ("o único consultório
do bairro que atende aos sábados") são palavras normais, e um texto foi
aprovado justamente por ser "preciso, formal e sólido" (ver "Divergências").
Uma palavra dessas sozinha numa página técnica pode estar certa
("atendimento humanizado" é termo do SUS). O problema é o acúmulo.
Calibração: dentro de um parágrafo formal e sólido, "referência", "tradição e
inovação" e "humanizado" foram tolerados (rodada 1). Pesa mais em
título, botão e card do que no meio de um parágrafo.

### §13. Importância inflada · FORTE
*marco, legado, deixou sua marca, novo patamar, referência em, o futuro é
promissor*; parágrafo final sobre o futuro.
Correção: o fato sem o verniz. Termine no último fato.

### §14. Folheto de corretor · MÉDIO
*no coração de, localizado estrategicamente, renomado, privilegiado, de
excelência, ambiente sofisticado.*
Correção: diga onde é ("a duas quadras da praça da Matriz").

### §15. Fugir do "é" e do "tem" · FRACO
*conta com, dispõe de, se destaca como, atua como, oferece* no lugar de *é,
tem, faz*; e também *serve como, representa, desempenha um papel*
*(humanizer-pt-br)*. "A clínica conta com estacionamento" → "Tem
estacionamento". "O consultório serve como ponto de referência para
gestantes" → diga o que ele é e onde fica.

### §16. Gerúndio de enfeite · MÉDIO
Fato + ", garantindo/proporcionando/promovendo/aliando…", e a versão de
análise rasa *(humanizer-pt-br)*: ", destacando/evidenciando/demonstrando/
refletindo/simbolizando/reforçando/contribuindo para…". O gerúndio promete
uma consequência que ninguém mediu, ou uma importância que ninguém provou.
> Antes: Equipamentos modernos, garantindo mais conforto e segurança.
> Depois: Raio-x digital: o resultado sai na hora, na tela.

### §17. Autoridade vaga · MÉDIO
*especialistas recomendam, milhares de clientes, comprovado, centenas de
famílias* sem número nem fonte; *estudos mostram, especialistas acreditam,
relatórios indicam, é amplamente aceito* *(humanizer-pt-br)*. Se o número
existe, use o número.
Ao corrigir (timolabs): tire a atribuição vaga, mas **não apague em silêncio**
uma afirmação que sustenta o texto. Mantenha e ponha em "Falta fato" com
"verificar antes de publicar". Nunca invente fonte.

### §18. Teste do oposto · MÉDIO
Chavão em lista de qualidades é "meio brega", não proibido (rodada 2); num
site real, o corte foi pedido pela cliente. Se houver uma versão formal com
fato no lugar, ela ganha. Regra: **se a frase oposta é absurda, a frase não
informa nada.** "Atendimento Humanizado"
(oposto: "Desumanizado"), "Tecnologia de Ponta" ("Ultrapassada"),
"Profissionais Qualificados". Corta. "Atendimento aos sábados" passa, porque o
oposto existe e é o que a concorrência faz.

## D. Forma

### §19. Título Com Toda Inicial Maiúscula · MÉDIO
Em português é sinal forte de texto traduzido ou gerado. Só a primeira letra
e os nomes próprios. Nome de pessoa ("Maria Clara Souza") não conta.

### §20. Enfeite tipográfico · MÉDIO
Negrito em toda frase, rótulo com dois-pontos em cada item ("**Agilidade:**
…"), seta → e emoji como marcador. Se a identidade visual do cliente proíbe
emoji, é FORTE.

### §21. Mini-título acima do título · FORTE
O rótulo pequeno em caixa alta acima do título ("CONHEÇA NOSSA HISTÓRIA" em
cima de "Sobre nós") repete o título e faz pose. Corta.

### §22. Explicar o próprio nome · FORTE no hero
A IA adora abrir com o significado da marca. Caso real (site de um duo de
música, reprovado): *"— na partitura, a indicação para tocar com doçura."* no
hero.
Se a história do nome vale, vai para a página Sobre, uma vez.

## E. Sobras de rascunho

### §23. Resto de conversa e lacuna · FORTE
*Claro!, Aqui está, Espero que*, `Lorem ipsum`, `A PREENCHER`, `[Nome da
empresa]`, `{{…}}`, "Seu texto aqui". Também *(humanizer-pt-br)*: *Ótima
pergunta, Com certeza!, Você está absolutamente certo, Se quiser, posso…, Me
avise se…*, e a ressalva de modelo: *com base nas informações disponíveis,
até a minha última atualização, embora detalhes específicos não estejam
documentados*.

### §24. O texto fala do site, não do assunto · FORTE
Casos reais (site de um duo de música, reprovados): *"Cada entrada traz o ano, o que foi
apresentado e onde."* e *"As notas fogem do cursor. Clique para
espalhá-las."* Também: *nesta seção você encontra, role para baixo, abaixo
você confere.* O visitante vê a tela; não precisa de legenda dela.

### §25. Título repetido na primeira frase · MÉDIO
`## Contato` seguido de "Entre em contato conosco." Corta a frase.

## F. Próprios de site

### §26. Título de seção que faz pose · FORTE
O título diz **o que é** a seção. Caso real (reprovado): *"Onze anos, lidos de
cima a baixo"* virou **"Trajetória"**. Também: "Nossa essência" → "Sobre",
"Onde a mágica acontece" → "Espaço". Botão idem: *Comece sua jornada* →
"Agendar", "Chamar no WhatsApp", "Ver preços".

### §27. Teste da troca de nome · FORTE no hero e no Sobre
Troque o nome do cliente pelo de um concorrente do mesmo nicho. Se o texto
continua servindo, ele não diz nada sobre esse cliente. Falta fato: bairro,
ano de abertura, especialidade, quem atende, preço, horário, o que só ele faz.
Não invente o fato. Liste a pergunta para o cliente.

### §28. Legenda e alt poéticos · MÉDIO
Legenda diz quem, onde, quando ("Concerto no Teatro Municipal de Ouro Preto,
novembro de 2024"). Alt descreve a imagem para quem não vê. Nada de
"Momentos que ficam para sempre".

### §29. Depoimento, número ou selo inventado · FORTE
Depoimento só real, com nome (e autorização). Número só verdadeiro. Se não
tem, a seção não existe. Depoimento falso também é problema legal (no Brasil,
Código de Defesa do Consumidor).

### §30. O verniz escondido · MÉDIO
`<title>`, meta description, og:description, alt, aria-label, texto de
compartilhar e mensagem pronta do WhatsApp (`?text=`) passam pelas mesmas
regras. É o que aparece no Google e na miniatura do WhatsApp.

## G. Slides (deck pessoal, de viagem e pitch)

Fonte: um deck real de viagem e uma rodada de treino feita com ele. Às cegas,
a versão que estava no deck perdeu nos três slides testados. Isto quase todo
só aparece na leitura.

**Primeiro, o tipo de deck:**
- **Pessoal ou de viagem** (a pessoa conta, com fotos): **rótulo**. Título é o
  nome do lugar ou do momento; a linha de baixo traz dia e hora ou uma lista
  curta separada por ·. Na dúvida, o mais curto ganha.
- **Pitch, seminário ou cliente:** título afirma algo com fato ("O aluguel
  come 40% da bolsa"), sem pose. Os padrões abaixo valem igual.

### §31. Título de crônica · FORTE
Um pequeno enredo com virada ou opinião no lugar do nome.
Reprovados: *"A noite sem plano acabou na pista de gelo"*, *"O SMK foi o
tropeço"*, *"Lund às 8h17: tudo fechado e um céu desses"*, *"Na volta,
dormi tanto que passei da minha estação"*.
> Depois: "Patinação no gelo" / "Broens Skøjtebane · quinta, 18h30"

### §32. Comentário na tela · FORTE
Opinião e graça ("um céu desses", "Valeu, mas caro", "Tão boa que voltei")
"NUNCA iriam para um slide de verdade", nas palavras de quem apresentou. Vão para as
notas do apresentador. Selo leva número ou fato ("230 kr", "-11 °C",
"Ala fechada").

### §33. Legenda em fragmento · FORTE
Frases curtas com ponto final em série, ou uma frase curta com ponto que
soa como fecho: *"Patinei mais de uma hora. Ninguém controlava o tempo."*,
*"Lá dentro, um casamento acontecendo."*. É o §9 no formato de slide.
Correção: lista com · sem ponto final ("Sábado, 8h17 · Lundagård"), ou uma
frase inteira e formal quando o fato pedir (abaixo).

### §34. Primeira pessoa escrita por mim · FORTE
"Patinei", "Fiquei só 4% acima", "As notas que eu dei". No deck de alguém, a
voz na tela é da pessoa; o Claude não escreve por ela. Às cegas, a frase
impessoal ganhou da primeira pessoa: "A ala de arte europeia… estava
fechada temporariamente" ganhou de "a ala que eu queria ver estava fechada".

### §35. Contagem de efeito · MÉDIO
*"5 dias, 3 cidades, 2 países"*: tríade em número, que é título de vídeo de
viagem. Correção: "Percurso" / "Hamburgo · Copenhague · Lund · Malmö".

### §36. Dois-pontos de efeito no título · MÉDIO
*"Rosenborg: o trono e as joias da coroa"*, *"Natkirke: a igreja à luz de
velas"*. O dois-pontos anuncia um subtítulo que cabe na linha de baixo.
Em pitch, um dois-pontos pode ficar se o que vem depois for fato.

### Quando a frase completa entra
Só quando traz um fato que a foto não mostra e que muda a história (a ala
fechada no SMK). Nesse caso, registro formal, impessoal e de uma frase só:
"A ala de arte europeia de 1300 a 1800, principal motivo da visita, estava
fechada temporariamente."

## H. Texto corrido (parágrafo de site, Sobre, e-mail, documento)

Vêm da [humanizer-pt-br](https://github.com/mackswendhell/humanizer-pt-br)
(MIT), com regras da timolabs (MIT) onde indicado. Valem em qualquer
parágrafo, mas pesam mais em texto longo, onde o site tem pouco espaço para
eles.

### §37. Conectivo de enchimento · MÉDIO
Procure: *além disso, adicionalmente, ademais, cabe ressaltar, vale destacar,
é importante salientar (notar, lembrar), nesse sentido, nesse contexto, sob
essa ótica, à luz de, no que tange a, em suma, em última instância, no fim das
contas, dito isso*.
Problema: o conectivo dá sensação de fluxo sem ligar nada.
Teste: tire o conectivo. Se a frase seguinte continua presa à anterior pela
lógica, ele sobrava.
> Antes: Além disso, cabe ressaltar que a clínica também atende aos sábados.
> Depois: A clínica também atende aos sábados, das 8h às 12h.

Fica o conectivo que carrega relação de verdade (causa, oposição,
consequência): *portanto, contudo, por isso, mas*, e o "e, ao longo dos
anos," do Sobre escolhido na rodada 2.

### §38. Rodeio no lugar do verbo · FRACO
Procure: *com o objetivo de* (para), *devido ao fato de* (porque), *tendo em
vista que* (como, já que), *no sentido de* e *de forma a* (para), *possui a
capacidade de* (o verbo direto), *em virtude de* (por); e o substantivo que
esconde o verbo (timolabs): *realizar a análise* (analisar), *prestar
atendimento* (atender), *efetuar o pagamento* (pagar).
Atenção: **a voz passiva formal não é rodeio**. "Conserto é realizado
imediatamente por R$ 25" foi a frase escolhida às cegas. O alvo é o rodeio que alonga sem
dar fato.

### §39. Ressalva vazia · MÉDIO
Procure: *pode-se considerar que, possivelmente pode, de certa forma,
relativamente, um tanto, em muitos casos* (sem dizer quais).
> Antes: Pode-se considerar que o reembolso possivelmente seja parcial em alguns casos.
> Depois: O reembolso pode ser parcial, conforme o contrato do plano.

Separe as duas ressalvas (timolabs): a **vazia** só amacia e sai; a **dúvida
real** ("pode variar conforme o plano") fica. Na dúvida, mantenha a
ressalva: trocar "pode" por "faz" muda o fato, e em site de saúde vira
promessa.

### §40. Rodízio de sinônimos · MÉDIO
A mesma coisa com um nome por frase: *a clínica… o espaço… a casa… o
consultório*; *a doutora… a profissional… a especialista*.
Problema: o leitor pensa que são coisas diferentes (casa e consultório são
dois lugares?). Repita o termo preciso; repetição não é defeito.

### §41. Intervalo falso · MÉDIO
"De X a Y" quando X e Y não formam uma escala: *do diagnóstico à alta, da
tradição à inovação, do clássico ao contemporâneo, abrangendo desde… até…*.
Caso real (rodada 2, reprovado como pose): *"Cuidado individual, do
diagnóstico à alta"*.
Fica quando a escala existe e está em ordem: "de 2015 a 2024", "do pré-natal
ao pós-parto".

### §42. Revelação encenada · FORTE
Procure: *E é aqui que…, E foi aí que tudo mudou, Por que isso importa?, Por
que isso muda tudo?, Mas aqui está o que ninguém te conta, E é exatamente aí
que entra…, O resultado?, O segredo?, A diferença?*
Problema: monta suspense para um fato comum. É o §4 no meio do texto e o
§9 em forma de pergunta.
Correção: diga o fato, sem a pergunta de palco.

### §43. Vitrine de mídia e de seguidores · MÉDIO
Procure: lista de veículos sem contexto ("já apareceu na Globo, na Folha e no
G1"), *presença ativa nas redes, amplamente reconhecido, repercutiu em*,
número de seguidores solto.
Fica: uma menção com o que foi dito, onde e quando, se é real e o cliente
autoriza ("Entrevista ao jornal da cidade sobre pré-natal, março de 2025").
Se não for real, é o §29.

### §44. Bloco de desafios e de futuro · MÉDIO
Procure: *apesar dos desafios, enfrenta desafios, desafios e perspectivas,
segue firme rumo a, o futuro reserva*. Primo do §13, comum em Sobre longo e
em documento.
Correção: o desafio concreto com número e o que foi feito, ou cortar.

### §45. Moldura de época · FORTE na abertura
Procure: *no cenário atual, nos dias de hoje, na era digital, em um mundo cada
vez mais (conectado, acelerado), cada vez mais as pessoas…*
Problema: abre falando do mundo antes de falar do assunto. Passa no teste de
genericidade (`SKILL.md`) com qualquer tema.
Correção: corte e comece pelo fato.

### §46. Aspas e apóstrofos curvos em mensagem pronta · FRACO
Aspas curvas (“ ” ‘ ’) em texto que vai ser colado ou enviado (mensagem
pronta do WhatsApp no `?text=`, e-mail, post) denunciam texto copiado do
chat. Use as retas (" ').
No HTML do site, aspas tipográficas são corretas em português: lá não é
achado.

---

## Quando NÃO agir

- **Texto do usuário** (primeira pessoa dele, site pessoal, mensagem dele):
  não reescrever nunca. Só apontar, e só se ele pedir.
- **Texto que veio do cliente** (copiado do Instagram, do release, do
  currículo): apontar e perguntar antes de mexer. Fato do cliente não se
  apaga.
- Nome próprio, nome de obra, citação, termo técnico ou legal
  ("atendimento humanizado" num texto do SUS, "de ponta" em "ponta de
  agulha").
- Um padrão FRACO sozinho.
- Inglês: os mesmos padrões valem ("Not just X, it's Y", "Elevate your…",
  "Nestled in the heart of"), mais a lista de palavras do humanizer (§12 dele:
  *delve, tapestry, testament, showcase, pivotal, seamless, elevate*) e a da
  timolabs (*realm, nuanced, foster, leverage, navigate, empower, curated,
  resonate, holistic, game-changing*; transições *Furthermore, Moreover,
  Additionally*).

## Ao reescrever (só texto que o Claude escreveu)

O método completo está no `SKILL.md` ("Método: sentido primeiro, depois a
forma"). Em resumo:

1. Ache o fato que a frase estava escondendo. Se não sabe, **pergunte**, não
   invente. Melhor uma frase curta e sem graça do que um fato falso.
2. Leia o trecho inteiro, ache o ponto e escreva de novo em volta dele. Não
   corrija frase por frase: trocar palavra por sinônimo deixa o esqueleto de
   IA no lugar.
3. Registro formal e preciso, frase completa (§0, §9). Um card pode ter uma
   linha e o outro três, mas cada linha é uma frase inteira.
4. Releia perguntando: "isto sairia num release ou no site institucional de
   uma empresa séria?". Gíria, fragmento e tom de balcão não saem.
5. Rode `scripts/texto.py` de novo na página.
6. Confira a fidelidade: o texto novo afirma o mesmo que o antigo, sem fato a
   mais, a menos, mais fraco ou mais forte.

---

## Divergências com as bases

Quando uma base contradiz a calibração, a calibração vence. O que ficou de
fora, e por quê:

**humanizer-br (carlosafjr-dev)**
- Proíbe **ponto e vírgula** e restringe **dois-pontos** a listas e citações.
  Aqui os dois ficam: o próprio §8 manda trocar travessão por dois-pontos, e
  frase longa bem amarrada é o tom escolhido na rodada 2.
- Proíbe em bloco **único, sólido, essencial, eficiente, significativo**, e
  conectivos como **portanto, contudo, assim**. Um Sobre foi aprovado por
  ser "preciso, formal e sólido". Com fato ao lado, ficam (§12, §37).
- Limite de **25 palavras por frase**. Não entra como regra: o Sobre
  escolhido na rodada 2 tem período mais longo e bem amarrado.
- **"Injete voz humana"**: posicionamento, primeira pessoa ("Na experiência
  clínica…"), "pequenas irregularidades". Contradiz o §0, o §34 e a regra de
  não imitar nem fingir gente.
- Estrutura **observação, explicação, implicação** em todo parágrafo: é a
  fórmula "contexto, explicação, lição" que a timolabs manda desmontar.
- **Aprofundador inteiro**: pede opinião, contraste e síntese ("O problema
  não é X. É Y.", "Tem empresa que… Tem empresa que…", "No fim, a questão não
  é…"). É o §1, o §2 e o §6 dentro de um método. Dele ficou só o critério de
  genericidade.
- Formato de saída em quatro partes (duas versões e auditoria). Fica o nosso
  relatório.

**humanizer-pt-br (mackswendhell)**
- **"Personalidade e voz"**: ter opinião, usar "eu", "permitir alguma
  desordem", frase curta "com força". Contradiz o §0, o §9 e a regra de não
  fingir gente.
- **"Lista com três itens? Mude para dois ou quatro"**: troca uma fórmula por
  outra. Fica o teste do §6 (cada item diz uma coisa diferente?).
- **Nota de 1 a 50**, com "Autenticidade: soa como uma pessoa real
  falando?": puxa para o informal. Não entra.
- Os exemplos "Depois" dela ainda usam travessão. Aqui foram reescritos sem.

**claude-humanize-skill (timolabs-ai)**
- **Voltar à primeira ou à segunda pessoa** em vez de passiva ("pronoun
  recovery"): contradiz a rodada 2, em que a passiva impessoal ganhou de
  "acompanhamos".
- **Quebrar frase com três ou mais vírgulas** em frases menores: contradiz o
  período longo e bem amarrado. Só quebre quando as orações não têm ligação
  lógica.
- **Número proibido no título**: vale o contrário no pitch, em que o título
  afirma algo com fato ("O aluguel come 40% da bolsa", seção G).
- **Contração e tom Casual/Irreverente**: não se aplicam ao português nem ao
  registro dos sites.
