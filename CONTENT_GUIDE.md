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
O que é · Como funciona · O que a ciência mostra (números: população, duração, resultado) · Riscos e efeitos colaterais · Status no Brasil · Veredito da Caverna.
800 a 1.200 palavras, português do Brasil, frases curtas, tom direto. Linkar 2 ou mais verbetes existentes (`/biblioteca/<slug>/`). Pode usar tabela.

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
