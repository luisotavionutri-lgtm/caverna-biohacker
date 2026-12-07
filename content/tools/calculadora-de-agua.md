---
title: Calculadora de água: quanto beber por dia
slug: calculadora-de-agua
description: Calculadora de água grátis: descubra quantos litros de água beber por dia pelo seu peso e pelo seu treino, com dicas para saber se está hidratado.
date: 2026-12-07
updated: 2026-12-07
faq: Quantos litros de água beber por dia? | Uma referência prática é cerca de 35 ml por kg de peso, mais 400 a 800 ml por hora de treino. As recomendações europeias para ingestão total de água são de 2,5 litros por dia para homens e 2,0 litros para mulheres.
faq: Café e chá contam como água? | Contam. Em quem consome cafeína com frequência, o efeito diurético é pequeno, e a água das bebidas e dos alimentos entra na conta total.
faq: Como saber se estou bem hidratado? | Urina amarelo-clara, sede rara e peso estável entre o início e o fim do treino são bons sinais. Urina escura e perda de mais de 2% do peso num treino indicam que faltou água.
source: EFSA Panel on Dietetic Products, Nutrition, and Allergies. Scientific Opinion on Dietary Reference Values for water. EFSA Journal. 2010;8(3):1459.
source: American College of Sports Medicine; Sawka MN et al. Exercise and fluid replacement. Med Sci Sports Exerc. 2007;39:377-390.
---

Informe seu peso e quanto você treina por dia.

<form class="calc" id="wc" onsubmit="return false">
<label>Peso (kg)<input id="ww" type="number" inputmode="decimal" min="35" max="250" value="80"></label>
<label>Treino por dia (minutos)<input id="wt" type="number" inputmode="numeric" min="0" max="300" value="60"></label>
<label>Clima<select id="wk"><option value="0">Ameno</option><option value="1">Quente ou muito suor</option></select></label>
</form>
<div class="out" id="wo" aria-live="polite"></div>
<script>
(function(){const $=id=>document.getElementById(id),l=x=>(x/1000).toFixed(1).replace('.',',');
function go(){const w=+$('ww').value,t=+$('wt').value||0;if(!(w>=35&&w<=250&&t>=0&&t<=300)){$('wo').textContent='Confira peso (35 a 250 kg) e minutos de treino (0 a 300).';return}
const base=w*35,hot=+$('wk').value,tr=t/60*(hot?800:500),tot=base+tr+(hot?500:0);
$('wo').innerHTML='Meta diária: <b>'+l(tot)+' litros</b><br><span class="mut sm">Base: '+l(base)+' L · Treino: '+l(tr)+' L'+(hot?' · Calor: 0,5 L':'')+'. Cerca de '+Math.round(tot/250)+' copos de 250 ml.</span>'}
$('wc').addEventListener('input',go);go()})();
</script>

## Como a conta é feita

- **Base:** cerca de 35 ml por kg de peso.
- **Treino:** de 500 a 800 ml por hora, dependendo do calor e do quanto você sua.
- **Calor:** meio litro a mais em dias quentes.

Quem tem doença nos rins, insuficiência cardíaca ou restrição de líquido por orientação médica deve seguir o que o médico definiu.
