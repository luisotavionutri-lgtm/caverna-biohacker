---
title: Calculadora de IMC e percentual de gordura
slug: calculadora-de-imc-e-gordura
description: Calculadora grátis de IMC e percentual de gordura pelo método da Marinha americana, só com fita métrica. Veja sua faixa e o que ela significa.
date: 2026-12-07
updated: 2026-12-07
faq: O IMC é confiável? | O IMC é útil para populações, mas erra em pessoas musculosas, que podem aparecer com sobrepeso tendo pouca gordura. Por isso a calculadora mostra também o percentual de gordura.
faq: Como medir a cintura e o pescoço? | Meça o pescoço logo abaixo do pomo de Adão e a cintura na altura do umbigo, com a fita reta e sem apertar. Mulheres medem também o quadril na parte mais larga.
faq: O percentual de gordura pela fita é preciso? | O método da Marinha americana costuma ficar a 3 ou 4 pontos do resultado de exames como o DEXA. Serve bem para acompanhar a evolução, medindo sempre do mesmo jeito.
source: World Health Organization. Obesity: preventing and managing the global epidemic. WHO Technical Report Series 894. 2000.
source: Hodgdon JA, Beckett MB. Prediction of percent body fat for U.S. Navy men and women from body circumferences and height. Naval Health Research Center, Report 84-11 e 84-29. 1984.
---

Use uma fita métrica. Medidas em centímetros, sem roupa apertando.

<form class="calc" id="bc" onsubmit="return false">
<label>Sexo<select id="bs"><option value="m">Masculino</option><option value="f">Feminino</option></select></label>
<label>Peso (kg)<input id="bw" type="number" inputmode="decimal" min="35" max="250" value="85"></label>
<label>Altura (cm)<input id="bh" type="number" inputmode="numeric" min="130" max="220" value="178"></label>
<label>Pescoço (cm)<input id="bn" type="number" inputmode="decimal" min="20" max="70" value="39"></label>
<label>Cintura no umbigo (cm)<input id="bwa" type="number" inputmode="decimal" min="50" max="200" value="90"></label>
<label id="bql" hidden>Quadril (cm)<input id="bq" type="number" inputmode="decimal" min="60" max="200" value="100"></label>
</form>
<div class="out" id="bo" aria-live="polite"></div>
<script>
(function(){const $=id=>document.getElementById(id),L=Math.log10,f1=x=>x.toFixed(1).replace('.',',');
function go(){const f=$('bs').value==='f';$('bql').hidden=!f;const w=+$('bw').value,h=+$('bh').value,n=+$('bn').value,c=+$('bwa').value,q=+$('bq').value;
if(!(w>=35&&w<=250&&h>=130&&h<=220)){$('bo').textContent='Confira peso e altura.';return}
const imc=w/((h/100)**2),ci=imc<18.5?'abaixo do peso':imc<25?'peso adequado':imc<30?'sobrepeso':'obesidade';
let g=f?495/(1.29579-0.35004*L(c+q-n)+0.221*L(h))-450:495/(1.0324-0.19077*L(c-n)+0.15456*L(h))-450;
let gt='';if(isFinite(g)&&g>2&&g<70){const k=f?[14,21,25,32]:[6,14,18,25],cg=g<k[0]?'gordura essencial / atleta de competição':g<k[1]?'atlético':g<k[2]?'boa forma':g<k[3]?'média':'acima da média';gt='<br><br>Percentual de gordura: <b>'+f1(g)+'%</b> <span class="mut sm">('+cg+')</span>'}else gt='<br><br><span class="mut sm">Confira as medidas de cintura e pescoço para calcular a gordura.</span>';
$('bo').innerHTML='IMC: <b>'+f1(imc)+'</b> <span class="mut sm">('+ci+')</span>'+gt}
$('bc').addEventListener('input',go);go()})();
</script>

## Como ler o resultado

- **IMC:** abaixo de 18,5 é baixo peso; de 18,5 a 24,9, adequado; de 25 a 29,9, sobrepeso; 30 ou mais, obesidade.
- **Percentual de gordura:** as faixas seguem a referência do American Council on Exercise. Para homens, cerca de 18% a 24% é a média; para mulheres, cerca de 25% a 31%.

O IMC não separa músculo de gordura. Quem treina pesado costuma ter IMC alto e gordura baixa, por isso olhe os dois números juntos e acompanhe a evolução da cintura.
