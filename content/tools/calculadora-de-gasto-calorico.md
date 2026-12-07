---
title: Calculadora de gasto calórico (TMB e gasto diário)
slug: calculadora-de-gasto-calorico
description: Calculadora de gasto calórico grátis: descubra sua taxa metabólica basal e quantas calorias comer por dia para emagrecer, manter ou ganhar massa.
date: 2026-12-07
updated: 2026-12-07
faq: Qual a diferença entre TMB e gasto calórico diário? | A taxa metabólica basal (TMB) é o que o corpo gasta em repouso total. O gasto diário soma a TMB com tudo o que você se movimenta, do treino ao dia a dia.
faq: Quantas calorias comer para emagrecer? | Um déficit de 15% a 20% abaixo do gasto diário costuma gerar perda de gordura constante sem cortar demais. Déficits muito grandes aumentam a perda de músculo.
faq: A calculadora é exata? | Não. A equação de Mifflin-St Jeor acerta dentro de 10% para a maioria das pessoas. Use o número como ponto de partida e ajuste pela evolução do peso em 2 a 3 semanas.
source: Mifflin MD et al. A new predictive equation for resting energy expenditure in healthy individuals. Am J Clin Nutr. 1990;51:241-247.
source: Frankenfield D et al. Comparison of predictive equations for resting metabolic rate in healthy nonobese and obese adults: a systematic review. J Am Diet Assoc. 2005;105:775-789.
---

Preencha seus dados. A calculadora usa a equação de Mifflin-St Jeor, a mais precisa entre as equações de uso comum em adultos.

<form class="calc" id="cc" onsubmit="return false">
<label>Sexo<select id="cs"><option value="m">Masculino</option><option value="f">Feminino</option></select></label>
<label>Idade<input id="ca" type="number" inputmode="numeric" min="18" max="90" value="38"></label>
<label>Peso (kg)<input id="cw" type="number" inputmode="decimal" min="35" max="250" value="85"></label>
<label>Altura (cm)<input id="ch" type="number" inputmode="numeric" min="130" max="220" value="178"></label>
<label>Atividade<select id="cf"><option value="1.2">Sedentário</option><option value="1.375">Leve (1 a 3 treinos/semana)</option><option value="1.55" selected>Moderado (3 a 5 treinos/semana)</option><option value="1.725">Alto (6 a 7 treinos/semana)</option><option value="1.9">Muito alto (treino pesado + trabalho físico)</option></select></label>
</form>
<div class="out" id="co" aria-live="polite"></div>
<script>
(function(){const $=id=>document.getElementById(id),n=x=>Math.round(x).toLocaleString('pt-BR');
function go(){const a=+$('ca').value,w=+$('cw').value,h=+$('ch').value;
if(!(a>=18&&a<=90&&w>=35&&w<=250&&h>=130&&h<=220)){$('co').textContent='Confira os valores: idade 18 a 90, peso 35 a 250 kg, altura 130 a 220 cm.';return}
const tmb=10*w+6.25*h-5*a+($('cs').value==='m'?5:-161),g=tmb*+$('cf').value;
$('co').innerHTML='Gasto diário estimado: <b>'+n(g)+' kcal</b><br><span class="mut sm">Taxa metabólica basal: '+n(tmb)+' kcal</span><br><br>Emagrecer: <strong>'+n(g*0.8)+' a '+n(g*0.85)+' kcal</strong><br>Manter: <strong>'+n(g)+' kcal</strong><br>Ganhar massa: <strong>'+n(g*1.05)+' a '+n(g*1.1)+' kcal</strong>'}
$('cc').addEventListener('input',go);go()})();
</script>

## Como usar o resultado

1. **Comece pelo número do seu objetivo** e mantenha por 2 a 3 semanas.
2. **Pese-se nas mesmas condições** (de manhã, em jejum) e olhe a média da semana, não um dia isolado.
3. **Ajuste em 100 a 200 kcal** se o peso não andar na direção que você quer.

Junto com as calorias, acerte a proteína na [calculadora de proteína](/ferramentas/calculadora-de-proteina/). Em déficit, ela é o que segura o músculo.
