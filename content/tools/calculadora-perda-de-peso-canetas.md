---
title: Calculadora Mounjaro e Ozempic: quantos quilos esperar
slug: calculadora-perda-de-peso-canetas
description: Calculadora grátis: veja quantos quilos a perda média dos estudos com Mounjaro (tirzepatida), Wegovy e Ozempic (semaglutida) e outras representa no seu peso.
date: 2026-12-08
updated: 2026-12-27
faq: Qual caneta emagrece mais nos estudos? | Entre as aprovadas, a tirzepatida tem a maior média: 20,9% em 72 semanas no SURMOUNT-1 e 20,2% contra 13,7% da semaglutida no estudo que comparou as duas diretamente, o SURMOUNT-5. A retatrutida chegou a 25% em 80 semanas, mas ainda não é aprovada em nenhum país.
faq: Vou perder exatamente esse peso? | Não. Os números são médias de grupos grandes em estudos clínicos, com dieta e acompanhamento. A variação individual é enorme: parte das pessoas perde bem mais que a média e parte perde muito menos ou não responde.
faq: Posso usar isso para escolher a minha caneta? | Não. A escolha depende do seu caso, de doenças associadas, de contraindicações, de custo e de disponibilidade, e é decisão do seu médico. Esta calculadora serve para entender a ordem de grandeza do que os estudos mostraram.
faq: Por que a retatrutida aparece aqui se não é vendida? | Porque ela é a molécula mais perguntada do momento e os resultados de fase 3 já são públicos. Ela não tem registro na Anvisa nem em nenhum outro país: qualquer produto vendido hoje com esse nome é irregular.
source: Jastreboff AM et al. Tirzepatide Once Weekly for the Treatment of Obesity (SURMOUNT-1). N Engl J Med. 2022;387:205-216. | https://pubmed.ncbi.nlm.nih.gov/35658024/
source: Wilding JPH et al. Once-Weekly Semaglutide in Adults with Overweight or Obesity (STEP 1). N Engl J Med. 2021;384:989-1002. | https://pubmed.ncbi.nlm.nih.gov/33567185/
source: Pi-Sunyer X et al. A Randomized, Controlled Trial of 3.0 mg of Liraglutide in Weight Management (SCALE). N Engl J Med. 2015;373:11-22. | https://pubmed.ncbi.nlm.nih.gov/26132939/
source: Aronne LJ et al. Tirzepatide as Compared with Semaglutide for the Treatment of Obesity (SURMOUNT-5). N Engl J Med. 2025. | https://www.nejm.org/doi/full/10.1056/NEJMoa2416394
source: Jastreboff AM et al. Retatrutide, a Triple Hormone Receptor Agonist, for Treatment of Obesity (TRIUMPH-1). N Engl J Med. 2026. | https://doi.org/10.1056/NEJMoa2604169
---

Coloque seu peso e veja quantos quilos representam as perdas médias registradas nos principais estudos de cada molécula. São médias de estudo, não previsão para você, e nada aqui substitui a avaliação do seu médico.

<form class="calc" id="cc" onsubmit="return false">
<label>Peso atual (kg)<input id="cw" type="number" inputmode="decimal" min="40" max="300" value="95" required></label>
<label>Altura (cm, opcional)<input id="ch" type="number" inputmode="numeric" min="130" max="220" placeholder="175"></label>
</form>
<div class="out" id="co" aria-live="polite"></div>
<script>
(function(){const $=id=>document.getElementById(id);
const M=[["Liraglutida 3,0 mg",8.0,"56 semanas, estudo SCALE","/biblioteca/liraglutida/"],
["Semaglutida 2,4 mg",14.9,"68 semanas, estudo STEP 1","/biblioteca/semaglutida/"],
["Tirzepatida 15 mg",20.9,"72 semanas, estudo SURMOUNT-1","/biblioteca/tirzepatida/"],
["Retatrutida 12 mg (sem registro)",25.0,"80 semanas, estudo TRIUMPH-1","/biblioteca/retatrutida/"]];
function go(){const w=+$('cw').value;if(!(w>=40&&w<=300)){$('co').textContent='Digite um peso entre 40 e 300 kg.';return}
const h=+$('ch').value;
let t='<table><thead><tr><th>Molécula</th><th>Perda média</th><th>No seu peso</th><th>Peso final médio</th></tr></thead><tbody>';
for(const[n,p,e,u]of M){const kg=w*p/100,fim=w-kg;
t+='<tr><td>'+n+'</td><td>'+p.toFixed(1).replace('.',',')+'%<br><span class="mut sm">'+e+'</span></td><td><b>'+kg.toFixed(1).replace('.',',')+' kg</b></td><td>'+fim.toFixed(1).replace('.',',')+' kg'+(h>=130?'<br><span class="mut sm">IMC '+(fim/((h/100)*(h/100))).toFixed(1).replace('.',',')+'</span>':'')+'</td></tr>'}
t+='</tbody></table><p class="mut sm">Médias de grupos em estudos clínicos, todos com dieta e acompanhamento. Parte das pessoas perde mais que a média, parte perde menos, e algumas não respondem.</p>';
$('co').innerHTML=t}
$('cc').addEventListener('input',go);go()})();
</script>

## De onde vêm esses números

Cada linha é a perda média de peso do grupo que usou a dose mais alta no estudo principal daquela molécula:

- **Liraglutida 3,0 mg:** cerca de 8% em 56 semanas, no estudo SCALE.
- **Semaglutida 2,4 mg:** 14,9% em 68 semanas, no STEP 1.
- **Tirzepatida 15 mg:** 20,9% em 72 semanas, no SURMOUNT-1. No único estudo que comparou as duas de frente, o SURMOUNT-5, foram 20,2% contra 13,7% da semaglutida.
- **Retatrutida 12 mg:** 25,0% em 80 semanas no TRIUMPH-1, contando quem interrompeu o tratamento. Ela **não tem registro na Anvisa nem em nenhum país**.

Estudos diferentes têm populações, durações e regras diferentes, então comparar números de estudos separados é aproximação, não disputa justa.

## O que a média esconde

- **Quem responde e quem não responde.** Em qualquer um desses estudos há gente que perdeu mais de 30% e gente que perdeu quase nada.
- **Dieta e treino entram na conta.** Todos os participantes receberam orientação alimentar e de atividade física. A caneta sozinha não produziu esses números.
- **Parte do peso é músculo.** Perder rápido sem proteína suficiente e treino de força custa massa magra.
- **O peso volta se o tratamento para.** Nos estudos de interrupção, boa parte do peso perdido retorna.
- **Efeitos colaterais existem:** náusea, diarreia, vômitos e prisão de ventre são os mais comuns, e há contraindicações que só o médico avalia.

## Antes de pensar em usar

Nenhuma dessas canetas é suplemento. Todas são medicamentos: exigem receita, acompanhamento e, no caso da retatrutida, nem existem legalmente no Brasil. Veja o [status na Anvisa](/status-anvisa/) de cada uma antes de qualquer coisa, e leve a conversa para o seu médico.
