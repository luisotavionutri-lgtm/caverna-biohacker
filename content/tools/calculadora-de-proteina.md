---
title: Calculadora de proteína: quanto comer por dia
slug: calculadora-de-proteina
description: Calculadora de proteína grátis: descubra quantos gramas de proteína por dia você precisa para ganhar massa, emagrecer sem perder músculo ou manter.
date: 2026-12-07
updated: 2026-12-07
faq: Quanto de proteína por dia para ganhar massa muscular? | Para quem faz musculação, os estudos apontam benefício até cerca de 1,6 g por kg de peso por dia, com algumas pessoas se beneficiando de até 2,2 g/kg.
faq: Comer muita proteína faz mal para os rins? | Em pessoas saudáveis, ingestões de até cerca de 2 a 2,5 g/kg não mostraram dano renal nos estudos. Quem já tem doença renal deve seguir orientação médica.
faq: Preciso dividir a proteína ao longo do dia? | Distribuir em 3 a 5 refeições, com cerca de 0,4 g/kg em cada uma, parece aproveitar melhor a síntese de músculo do que concentrar tudo numa refeição.
source: Morton RW et al. A systematic review, meta-analysis and meta-regression of the effect of protein supplementation on resistance training-induced gains in muscle mass and strength in healthy adults. Br J Sports Med. 2018;52:376-384.
source: Jäger R et al. International Society of Sports Nutrition Position Stand: protein and exercise. J Int Soc Sports Nutr. 2017;14:20.
source: Longland TM et al. Higher compared with lower dietary protein during an energy deficit combined with intense exercise promotes greater lean mass gain and fat mass loss. Am J Clin Nutr. 2016;103:738-746.
source: Schoenfeld BJ, Aragon AA. How much protein can the body use in a single meal for muscle-building? J Int Soc Sports Nutr. 2018;15:10.
source: Bauer J et al. Evidence-based recommendations for optimal dietary protein intake in older people: a position paper from the PROT-AGE Study Group. J Am Med Dir Assoc. 2013;14:542-559.
---

Coloque seu peso e seu objetivo. A calculadora usa as faixas de proteína dos principais estudos e posicionamentos científicos.

<form class="calc" id="pc" onsubmit="return false">
<label>Peso (kg)<input id="pw" type="number" inputmode="decimal" min="30" max="250" value="80" required></label>
<label>Idade<select id="pa"><option value="a">Até 64 anos</option><option value="i">65 anos ou mais</option></select></label>
<label>Treino<select id="pt"><option value="n">Não treino</option><option value="s" selected>Musculação ou esporte</option></select></label>
<label>Objetivo<select id="pg"><option value="m">Manter</option><option value="h" selected>Ganhar massa</option><option value="c">Emagrecer sem perder músculo</option></select></label>
</form>
<div class="out" id="po" aria-live="polite"></div>
<script>
(function(){const $=id=>document.getElementById(id);
function go(){const w=+$('pw').value;if(!(w>=30&&w<=250)){$('po').textContent='Digite um peso entre 30 e 250 kg.';return}
let r=$('pt').value==='n'?($('pa').value==='i'?[1.0,1.2]:[0.8,1.0]):{m:[1.4,1.6],h:[1.6,2.2],c:[1.8,2.4]}[$('pg').value];
if($('pa').value==='i')r=[Math.max(r[0],1.0),Math.max(r[1],1.2)];
const lo=Math.round(w*r[0]),hi=Math.round(w*r[1]),meal=Math.round(w*0.4);
$('po').innerHTML='Sua meta diária: <b>'+lo+' a '+hi+' g</b> de proteína<br><span class="mut sm">Faixa de '+r[0].toFixed(1).replace('.',',')+' a '+r[1].toFixed(1).replace('.',',')+' g por kg. Divida em 3 a 5 refeições de cerca de '+meal+' g.</span>'}
$('pc').addEventListener('input',go);go()})();
</script>

## Como a calculadora chega no número

- **Sem treino:** 0,8 a 1,0 g/kg, a faixa básica para manter a saúde.
- **Treina e quer manter:** 1,4 a 1,6 g/kg.
- **Treina e quer ganhar massa:** 1,6 a 2,2 g/kg. O ganho de músculo para de aumentar em média perto de 1,6 g/kg, mas algumas pessoas se beneficiam de mais.
- **Emagrecendo com treino:** 1,8 a 2,4 g/kg. No déficit calórico, mais proteína ajuda a segurar o músculo.
- **65 anos ou mais:** no mínimo 1,0 a 1,2 g/kg, porque o músculo responde menos à proteína com a idade.

Quem tem doença renal, está grávida ou tem qualquer condição de saúde deve definir a proteína com um profissional.
