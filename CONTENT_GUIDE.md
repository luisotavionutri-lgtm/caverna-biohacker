# Guia editorial — Caverna Biohacker

## Arquivo
`content/posts/<slug>.md` com o cabeçalho:

```
---
title: Retatrutida: o que é, como age, estudos e riscos
slug: retatrutida
description: 140 a 160 caracteres, palavra-chave no começo.
category: peptideos | farmacos | nootropicos | hormonios | aprimoramento
resumo: 2 a 3 frases que respondem direto a pergunta do título, com o número principal e o status no Brasil.
tags: tag1, tag2, tag3
status: uma linha curta com a situação na Anvisa (ex.: Sem registro na Anvisa; Aprovado para obesidade desde 2023). Só em verbete de substância; comparações não levam.
date: AAAA-MM-DD
updated: AAAA-MM-DD
faq: Pergunta? | Resposta direta.
source: Autor et al. Título. Revista. Ano;vol:págs. | https://link-opcional
---
```
`faq:` e `source:` repetem. Mínimo 3 FAQs e 3 referências reais e conferidas (PubMed, bula, Anvisa, FDA). Referência que não deu para confirmar não entra.

## Estrutura (h2)
Abertura que prende · O que é · Como funciona: o mecanismo passo a passo · O que a ciência mostra (números: população, duração, resultado) · Riscos e efeitos colaterais · Status no Brasil · Veredito da Caverna.
1.800 a 3.000 palavras, conforme o que há de evidência: tema com pouco estudo fica menor, nunca enchido. Português do Brasil. Linkar 3 ou mais verbetes existentes (`/biblioteca/<slug>/`).
**Modelo a seguir: content/posts/retatrutida.md.** Leia antes de escrever.

## Escrita (pedido do Luis em 27/12/2026: "seja mais escritor")
- Abra com uma tensão, uma cena do corpo ou uma pergunta que o leitor tem, não com definição. Quem lê o 1º parágrafo tem que querer o 2º.
- Conte o mecanismo como história: o que chega, onde encosta, o que muda dentro da célula, o que a pessoa sente ou mede no exame. Uma analogia boa por conceito difícil, e volte ao termo técnico.
- Frases curtas misturadas com médias, parágrafos de 2 a 4 linhas, h3 a cada 200 a 300 palavras. Explique todo termo técnico na primeira vez.
- Não invente experiência, aluno, cena ou opinião do Luis. Sem travessão, sem clichê ("no mundo de hoje", "é importante ressaltar") e sem repetir a mesma ideia para dar tamanho.

## Bioquímica (obrigatória no "Como funciona")
- Vá até o nível da célula: receptor ou enzima-alvo, mensageiro (AMPc, cálcio, AMPK, mTOR...), o que ativa ou inibe, tecido e efeito final. Em peptídeo, fale também da molécula: tamanho, modificações, meia-vida.
- Cada etapa precisa de fonte (PubMed: use revisão de fisiologia para a via e o estudo original para a substância). Diga sempre se foi visto em célula, animal ou gente, e o que ainda é hipótese.
- Se houver marcador medido em pessoas que comprove o mecanismo (ex.: beta-hidroxibutirato), dê destaque: é o melhor trecho do artigo.
- Prefira o estudo publicado em revista ao comunicado da empresa, e confira no PubMed se o comunicado já virou publicação.

## Figuras (3 a 6 por artigo)
Blocos no próprio markdown, com linha em branco antes e depois. O build numera, desenha e recusa bloco errado. Obrigatório: uma do mecanismo (`celula` ou `fluxo`) e uma de dados (`barras`) quando houver número comparável. Só entra número com fonte, e a fonte vai na legenda. A figura traz informação, não enfeite.

Célula com receptores na membrana (1 a 3 receptores, 3 a 5 passos curtos):
```
:::celula
titulo: O que acontece quando X encosta na célula
ligante: X
receptores: GLP-1R | GIPR
passo: O receptor ativa a proteína Gs
passo: O AMPc sobe
efeito: Mais insulina
legenda: Esquema didático. O que simplifica e a fonte.
:::
```
Fluxograma (`passo:` em linha reta; `ramo:` abre caminhos lado a lado, itens separados por |, o 1º é o nome do caminho):
```
:::fluxo
titulo: Do X à queima de gordura
inicio: X no sangue
ramo: Cérebro | Saciedade sobe | Menos fome
ramo: Fígado | AMPc sobe | Queima gordura
fim: Perda de peso
legenda: O que foi visto em gente e o que é hipótese.
:::
```
Sequência do peptídeo (só com sequência confirmada em fonte; `marca:` posições | nome | o que faz):
```
:::peptideo
titulo: A cadeia do KPV
seq: K P V
marca: 1 | K (lisina) | o que esse ponto faz
legenda: Fonte da sequência.
:::
```
Barras (rótulo | número com ponto | texto mostrado; `| controle` no fim deixa cinza o placebo):
```
:::barras
titulo: Perda média de peso em 80 semanas
barra: 12 mg | 25 | -25,0%
barra: Placebo | 3.9 | -3,9% | controle
legenda: População, duração e fonte.
:::
```

## Respostas de IA (ChatGPT, Gemini, Perplexity)
- O campo `resumo` é obrigatório: vira o bloco "Resposta rápida" no topo e é o trecho que as IAs costumam citar. Frases completas, com número, fonte e sem depender do resto do texto.
- Cada h2 começa com uma frase que responde o próprio título da seção.

## SEO
Title com no máximo 60 caracteres (o Google corta aí). Palavra-chave no title, description, primeiro parágrafo e num h2. Slug curto sem acento. Não repetir tema já publicado (checar `content/posts/`).

O campo `status:` alimenta a tabela de /status-anvisa/. Confira na web no dia e escreva curto, sem dose nem indicação.

## Limites
- Não publicar sobre esteroides anabolizantes, SARMs nem drogas ilícitas.
- Não informar dose, ciclo, protocolo de uso, combinação, diluição ou onde comprar de nada sem registro na Anvisa. Doses de ensaio clínico só como dado do estudo.
- Sempre trazer riscos e dizer que uso de medicamento ou hormônio exige médico.
- Nunca apresentar o autor como médico, nutricionista ou educador físico.
- Fato que muda (aprovação, status regulatório): conferir na web no dia.

## Guias completos (content/hubs/)
Um artigo entra num guia se tiver pelo menos uma tag do guia. Use estas tags sempre que o tema couber:
- Canetas emagrecedoras: `canetas emagrecedoras`, `glp-1` (e o nome da molécula)
- Nootrópicos: `nootrópicos` (mais `fitoterapia` ou `micronutrientes` quando for o caso)
Slugs já linkados pelos guias (use exatamente estes ao publicar): liraglutida, semaglutida, tirzepatida, creatina-no-cerebro, piracetam, semax-e-selank.
Quando um tema acumular 5 ou mais artigos sem guia (ex.: testosterona, sono, longevidade), crie um guia novo em content/hubs/ no mesmo formato.

## Ritmo (decidido pelo Luis em 27/12/2026)
2 artigos novos por dia, mais 3 artigos antigos renovados por dia pela fila `content/renovar.txt`, até a fila acabar. Se algum texto de tarefa disser 3 artigos novos por dia, vale este ritmo.

## Vídeo novo manda na pauta (pedido do Luis em 27/12/2026)
`content/canal.json` traz os 3 vídeos longos mais recentes do canal (atualizado todo dia às 20h17). Vídeo dos últimos 7 dias que não está em `content/videos-processados.txt` tem prioridade sobre toda a pauta: o próximo artigo é sobre o assunto dele, com as referências da pasta ARTIGOS GPT-CLAUDE do Drive. Depois, registre `<id do vídeo> <slug>` em `videos-processados.txt`.

## Vídeo do canal no artigo
Procure SEMPRE um vídeo do canal sobre o mesmo tema (@luisotavioprime, Windsor connector youtube, conta 117264, qualquer data; `get_fields` antes de `get_data`). Se houver, acrescente no cabeçalho:
`video: <id> | <título do vídeo> | <AAAA-MM-DD da publicação>`
Prefira vídeos explicativos; evite os que falam de dose, protocolo ou combinação de substância sem registro. Sem vídeo adequado, não ponha o campo.

## Comparações e glossário
- Comparações "X ou Y" seguem o modelo de content/posts/tirzepatida-vs-semaglutida.md: tabela-resumo no topo, estudo direto se existir, onde cada um ganha, veredito. Tag `comparação`.
- Ao usar um termo técnico que está em content/pages/glossario.md, linke a primeira ocorrência para /glossario/#<termo-sem-acento>. Termo novo e recorrente: acrescente ao glossário.

## Pauta (pegar o próximo item não publicado, alternando categorias)
- Fármacos: tirzepatida, semaglutida, orforglipron, liraglutida, metformina e longevidade, rapamicina, acarbose, empagliflozina, naltrexona em dose baixa, finasterida, tadalafila diária, estatinas
- Peptídeos: GLP-1 explicado, GIP e glucagon, cagrilintida, survodutida, mazdutida, efeitos gastrointestinais das canetas, perda de massa magra com canetas, efeito rebote ao parar, BPC-157 (o que se sabe e o que não), GHK-Cu na pele, tesamorelina, colágeno peptídico
- Nootrópicos: cafeína + L-teanina, creatina no cérebro, piracetam e racetams, semax e selank (o que dizem os estudos), citicolina, alfa-GPC, ômega-3 DHA, magnésio L-treonato, Lion's Mane, bacopa, rodiola, ginkgo, ashwagandha, ginseng, dieta MIND, dieta cetogênica e cérebro, vitamina B12, vitamina D e cognição, ferro e foco, colina, modafinil, metilfenidato sem TDAH (riscos)
- Hormônios: testosterona baixa (diagnóstico), reposição de testosterona (TRAVERSE), estradiol no homem, tireoide subclínica, cortisol, melatonina, DHEA, GH e envelhecimento, IGF-1, insulina e resistência, menopausa e reposição, exames hormonais essenciais
- Comparações: semaglutida ou liraglutida, Mounjaro ou retatrutida, creatina ou beta-alanina, cafeína ou modafinil, testosterona injetável ou gel, NMN ou NR, bacopa ou ginkgo, whey ou proteína vegetal
- Aprimoramento: sono profundo, VO2máx, ApoB, sauna, exposição ao frio, jejum intermitente, NAD+ e NMN, urolitina A, espermidina, HRV, monitor contínuo de glicose, luz da manhã, cafeína e sono, treino de força e longevidade, proteína após os 40
