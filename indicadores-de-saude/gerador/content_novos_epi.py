# Tópicos novos da Parte 1 (Epidemiologia): testes diagnósticos e padronização de taxas.
# Texto próprio; números fictícios conferidos em código.

NOVOS_EPI = {}

def novo(id_, title_pt, title_en, pt, en):
    NOVOS_EPI[id_] = dict(id=id_, title=(title_pt, title_en), pt=pt, en=en)

# ---------------------------------------------------------------------
novo("testes-diagnosticos", "Testes diagnósticos e rastreamento",
     "Diagnostic tests and screening",
"""
<p class="lead">Nenhum teste acerta sempre. Sensibilidade e especificidade dizem o quanto o teste acerta em quem tem e em quem não tem a doença. Os valores preditivos dizem o que o resultado significa para o paciente à sua frente, e isso depende da prevalência.</p>
<h3>A tabela dois por dois</h3>
<p>Compare o teste com um padrão de referência (o melhor método disponível para saber quem tem a doença).</p>
<table class="data">
<thead><tr><td></td><th scope="col">Doente</th><th scope="col">Não doente</th></tr></thead>
<tbody>
<tr><th scope="row">Teste positivo</th><td>Verdadeiro positivo (VP)</td><td>Falso positivo (FP)</td></tr>
<tr><th scope="row">Teste negativo</th><td>Falso negativo (FN)</td><td>Verdadeiro negativo (VN)</td></tr>
</tbody></table>
<h3>As quatro medidas</h3>
<ul>
<li><strong>Sensibilidade:</strong> entre os doentes, a proporção com teste positivo. VP ÷ (VP + FN). Um teste muito sensível raramente deixa escapar um doente; por isso, um resultado negativo ajuda a afastar a doença.</li>
<li><strong>Especificidade:</strong> entre os não doentes, a proporção com teste negativo. VN ÷ (VN + FP). Um teste muito específico raramente dá alarme falso; por isso, um resultado positivo ajuda a confirmar a doença.</li>
<li><strong>Valor preditivo positivo (VPP):</strong> entre os que tiveram teste positivo, a proporção de doentes. VP ÷ (VP + FP).</li>
<li><strong>Valor preditivo negativo (VPN):</strong> entre os que tiveram teste negativo, a proporção de não doentes. VN ÷ (VN + FN).</li>
</ul>
<p>Sensibilidade e especificidade são características do teste. Os valores preditivos dependem também da população em que o teste é usado.</p>
<h3>Exemplo resolvido: o mesmo teste em duas populações</h3>
<p>Um teste fictício tem sensibilidade de 90% e especificidade de 90%. Vamos aplicá-lo em 1.000 pessoas, primeiro em uma população com prevalência de 10% e depois em outra com prevalência de 1%.</p>
<table class="data">
<thead><tr><th scope="col">Prevalência</th><th scope="col">Doentes</th><th scope="col">VP</th><th scope="col">FN</th><th scope="col">FP</th><th scope="col">VN</th><th scope="col">VPP</th><th scope="col">VPN</th></tr></thead>
<tbody>
<tr><th scope="row">10%</th><td>100</td><td>90</td><td>10</td><td>90</td><td>810</td><td>90 ÷ 180 = 50%</td><td>810 ÷ 820 = 98,8%</td></tr>
<tr><th scope="row">1%</th><td>10</td><td>9</td><td>1</td><td>99</td><td>891</td><td>9 ÷ 108 = 8,3%</td><td>891 ÷ 892 = 99,9%</td></tr>
</tbody></table>
{{FIG_DX}}
<p>Com prevalência de 10%, metade dos positivos tem a doença. Com 1%, só 8,3%: de cada 12 positivos, 11 são alarmes falsos. O teste é o mesmo; o que mudou foi a prevalência. Quanto mais rara a doença, menor o VPP.</p>
<h3>Rastreamento</h3>
<p>Rastreamento é aplicar um teste em pessoas sem sintomas, para encontrar a doença na fase subclínica (veja a história natural). Faz sentido quando a doença é um problema importante, tem fase subclínica detectável, existe tratamento que muda o desfecho quando aplicado mais cedo e o teste é aceitável e acessível. Como quem é rastreado quase sempre tem prevalência baixa, o VPP tende a ser baixo, e os falsos positivos geram ansiedade, novos exames e, às vezes, tratamentos desnecessários. É um dos assuntos da prevenção quaternária.</p>
<h3>Exercício</h3>
<p>Um teste fictício tem sensibilidade de 95% e especificidade de 98%. Ele é aplicado em 10.000 pessoas de uma população com prevalência de 2%. Monte a tabela dois por dois e calcule o VPP e o VPN.</p>
<details class="ans"><summary>Ver resposta comentada</summary><div class="ans__body">
<p>Doentes: 10.000 × 0,02 = 200. Não doentes: 9.800.</p>
<div class="eq">VP = 200 × 0,95 = 190; FN = 10<br>VN = 9.800 × 0,98 = 9.604; FP = 196</div>
<div class="eq">VPP = 190 ÷ (190 + 196) = 49,2%<br>VPN = 9.604 ÷ (9.604 + 10) = 99,9%</div>
<p>Mesmo com sensibilidade e especificidade altas, só metade dos positivos tem a doença, porque ela é pouco prevalente. O resultado negativo, por outro lado, é muito confiável.</p>
</div></details>
<p class="note"><strong>Cuidado.</strong> Sensibilidade e VPP respondem a perguntas diferentes. Uma é a pergunta de quem avalia o teste (entre os doentes, quantos ele acha?); a outra é a pergunta do paciente (eu testei positivo: qual a chance de estar doente?).</p>
""",
"""
<p class="lead">No test is always right. Sensitivity and specificity say how well the test performs in people who have and who do not have the disease. Predictive values say what the result means for the patient in front of you, and that depends on prevalence.</p>
<h3>The two-by-two table</h3>
<p>Compare the test with a reference standard (the best available method to know who has the disease).</p>
<table class="data">
<thead><tr><td></td><th scope="col">Diseased</th><th scope="col">Not diseased</th></tr></thead>
<tbody>
<tr><th scope="row">Test positive</th><td>True positive (TP)</td><td>False positive (FP)</td></tr>
<tr><th scope="row">Test negative</th><td>False negative (FN)</td><td>True negative (TN)</td></tr>
</tbody></table>
<h3>The four measures</h3>
<ul>
<li><strong>Sensitivity:</strong> among the diseased, the proportion with a positive test. TP ÷ (TP + FN). A very sensitive test rarely misses a diseased person; so a negative result helps rule the disease out.</li>
<li><strong>Specificity:</strong> among the non-diseased, the proportion with a negative test. TN ÷ (TN + FP). A very specific test rarely gives a false alarm; so a positive result helps confirm the disease.</li>
<li><strong>Positive predictive value (PPV):</strong> among those with a positive test, the proportion who are diseased. TP ÷ (TP + FP).</li>
<li><strong>Negative predictive value (NPV):</strong> among those with a negative test, the proportion who are not diseased. TN ÷ (TN + FN).</li>
</ul>
<p>Sensitivity and specificity are characteristics of the test. Predictive values also depend on the population in which the test is used.</p>
<h3>Worked example: the same test in two populations</h3>
<p>A fictional test has 90% sensitivity and 90% specificity. We apply it to 1,000 people, first in a population with 10% prevalence and then in another with 1% prevalence.</p>
<table class="data">
<thead><tr><th scope="col">Prevalence</th><th scope="col">Diseased</th><th scope="col">TP</th><th scope="col">FN</th><th scope="col">FP</th><th scope="col">TN</th><th scope="col">PPV</th><th scope="col">NPV</th></tr></thead>
<tbody>
<tr><th scope="row">10%</th><td>100</td><td>90</td><td>10</td><td>90</td><td>810</td><td>90 ÷ 180 = 50%</td><td>810 ÷ 820 = 98.8%</td></tr>
<tr><th scope="row">1%</th><td>10</td><td>9</td><td>1</td><td>99</td><td>891</td><td>9 ÷ 108 = 8.3%</td><td>891 ÷ 892 = 99.9%</td></tr>
</tbody></table>
{{FIG_DX}}
<p>With 10% prevalence, half of the positives have the disease. With 1%, only 8.3%: of every 12 positives, 11 are false alarms. The test is the same; what changed was the prevalence. The rarer the disease, the lower the PPV.</p>
<h3>Screening</h3>
<p>Screening is applying a test to people without symptoms, to find the disease in its subclinical stage (see natural history). It makes sense when the disease is an important problem, has a detectable subclinical stage, there is a treatment that changes the outcome when given earlier, and the test is acceptable and accessible. Because the people screened almost always have low prevalence, the PPV tends to be low, and false positives cause anxiety, further tests and sometimes unnecessary treatment. This is one of the concerns of quaternary prevention.</p>
<h3>Exercise</h3>
<p>A fictional test has 95% sensitivity and 98% specificity. It is applied to 10,000 people in a population with 2% prevalence. Build the two-by-two table and calculate the PPV and NPV.</p>
<details class="ans"><summary>See the commented answer</summary><div class="ans__body">
<p>Diseased: 10,000 × 0.02 = 200. Not diseased: 9,800.</p>
<div class="eq">TP = 200 × 0.95 = 190; FN = 10<br>TN = 9,800 × 0.98 = 9,604; FP = 196</div>
<div class="eq">PPV = 190 ÷ (190 + 196) = 49.2%<br>NPV = 9,604 ÷ (9,604 + 10) = 99.9%</div>
<p>Even with high sensitivity and specificity, only half of the positives have the disease, because it is uncommon. The negative result, on the other hand, is very reliable.</p>
</div></details>
<p class="note"><strong>Careful.</strong> Sensitivity and PPV answer different questions. One is the question of whoever evaluates the test (among the diseased, how many does it find?); the other is the patient's question (I tested positive: what is the chance that I am ill?).</p>
""")

# ---------------------------------------------------------------------
novo("padronizacao", "Padronização de taxas",
     "Standardisation of rates",
"""
<p class="lead">Comparar a taxa de mortalidade de duas populações com idades diferentes engana. A padronização remove o efeito da idade (ou de outra variável) para que a comparação seja justa.</p>
<h3>O problema</h3>
<p>A mortalidade aumenta muito com a idade. Uma cidade com muitos idosos terá taxa bruta alta mesmo que seus serviços de saúde sejam excelentes, e uma cidade jovem terá taxa bruta baixa mesmo que seus serviços sejam piores. A taxa bruta mistura dois efeitos: o risco em cada idade e a composição por idade.</p>
<h3>Padronização direta</h3>
<p>Aplica as taxas por faixa etária de cada população a uma mesma população padrão. Se as duas populações tiverem a mesma composição, a diferença que sobra vem das taxas. Os passos são: (1) calcular a taxa de cada faixa etária em cada população; (2) escolher uma população padrão; (3) multiplicar cada taxa pelo tamanho da faixa na população padrão; (4) somar e dividir pelo total da população padrão.</p>
<h3>Exemplo resolvido (dados fictícios)</h3>
<table class="data">
<thead><tr><th scope="col">Faixa etária</th><th scope="col">Cidade A: população</th><th scope="col">Cidade A: taxa por 1.000</th><th scope="col">Cidade B: população</th><th scope="col">Cidade B: taxa por 1.000</th><th scope="col">População padrão</th></tr></thead>
<tbody>
<tr><th scope="row">0 a 39</th><td>20.000</td><td>1,0</td><td>60.000</td><td>1,2</td><td>50.000</td></tr>
<tr><th scope="row">40 a 59</th><td>30.000</td><td>4,0</td><td>25.000</td><td>5,0</td><td>30.000</td></tr>
<tr><th scope="row">60 ou mais</th><td>50.000</td><td>24,0</td><td>15.000</td><td>26,0</td><td>20.000</td></tr>
</tbody></table>
<p>Taxas brutas. Cidade A: (20 + 120 + 1.200) óbitos ÷ 100.000 = 13,4 por 1.000. Cidade B: (72 + 125 + 390) óbitos ÷ 100.000 = 5,87 por 1.000. A taxa bruta de A é mais de duas vezes a de B.</p>
<p>Taxas padronizadas, com a população padrão de 100.000 pessoas:</p>
<div class="eq">A: (1,0 × 50 + 4,0 × 30 + 24,0 × 20) ÷ 100 = 6,5 por 1.000<br>B: (1,2 × 50 + 5,0 × 30 + 26,0 × 20) ÷ 100 = 7,3 por 1.000</div>
{{FIG_PADR}}
<p>A conclusão se inverte. A cidade B tem taxas maiores em todas as faixas etárias; sua taxa bruta é menor só porque sua população é mais jovem.</p>
<h3>Padronização indireta</h3>
<p>Serve quando não se conhecem as taxas por faixa etária da população estudada, ou quando ela é pequena e as taxas ficam instáveis. Aplica-se à população estudada as taxas de uma população de referência e calcula-se quantos óbitos seriam esperados. A razão entre os óbitos observados e os esperados é a <strong>razão de mortalidade padronizada</strong> (RMP). Exemplo fictício: uma população de 10.000, 8.000 e 6.000 pessoas nas três faixas, com as taxas de referência de 1,0, 4,5 e 25,0 por 1.000, teria 10 + 36 + 150 = 196 óbitos esperados. Se foram observados 235, a RMP é 235 ÷ 196 = 1,20: 20% mais óbitos que o esperado.</p>
<h3>Quando usar</h3>
<p>Padronize ao comparar populações com composição diferente quando a variável (idade, sexo) influencia muito o desfecho. A taxa padronizada não é uma taxa real: serve só para comparar, e o valor depende da população padrão escolhida. A taxa bruta continua útil para planejar serviços, porque mostra o que de fato acontece na população.</p>
<h3>Exercício</h3>
<p>Uma cidade tem taxa bruta de mortalidade de 4 por 1.000, e outra tem 9 por 1.000. Podemos dizer que a segunda tem pior situação de saúde?</p>
<details class="ans"><summary>Ver resposta comentada</summary><div class="ans__body">
<p>Ainda não. Falta saber a composição por idade. Se a segunda cidade tiver muito mais idosos, a diferença pode vir só disso. É preciso comparar taxas padronizadas ou taxas por faixa etária.</p>
</div></details>
""",
"""
<p class="lead">Comparing the mortality rate of two populations with different ages is misleading. Standardisation removes the effect of age (or of another variable) so that the comparison is fair.</p>
<h3>The problem</h3>
<p>Mortality rises steeply with age. A city with many older people will have a high crude rate even if its health services are excellent, and a young city will have a low crude rate even if its services are worse. The crude rate mixes two effects: the risk at each age and the age composition.</p>
<h3>Direct standardisation</h3>
<p>It applies the age-specific rates of each population to the same standard population. If both populations have the same composition, the difference that remains comes from the rates. The steps are: (1) calculate the rate for each age group in each population; (2) choose a standard population; (3) multiply each rate by the size of the group in the standard population; (4) add up and divide by the total of the standard population.</p>
<h3>Worked example (fictional data)</h3>
<table class="data">
<thead><tr><th scope="col">Age group</th><th scope="col">City A: population</th><th scope="col">City A: rate per 1,000</th><th scope="col">City B: population</th><th scope="col">City B: rate per 1,000</th><th scope="col">Standard population</th></tr></thead>
<tbody>
<tr><th scope="row">0 to 39</th><td>20,000</td><td>1.0</td><td>60,000</td><td>1.2</td><td>50,000</td></tr>
<tr><th scope="row">40 to 59</th><td>30,000</td><td>4.0</td><td>25,000</td><td>5.0</td><td>30,000</td></tr>
<tr><th scope="row">60 or more</th><td>50,000</td><td>24.0</td><td>15,000</td><td>26.0</td><td>20,000</td></tr>
</tbody></table>
<p>Crude rates. City A: (20 + 120 + 1,200) deaths ÷ 100,000 = 13.4 per 1,000. City B: (72 + 125 + 390) deaths ÷ 100,000 = 5.87 per 1,000. A's crude rate is more than twice B's.</p>
<p>Standardised rates, with a standard population of 100,000 people:</p>
<div class="eq">A: (1.0 × 50 + 4.0 × 30 + 24.0 × 20) ÷ 100 = 6.5 per 1,000<br>B: (1.2 × 50 + 5.0 × 30 + 26.0 × 20) ÷ 100 = 7.3 per 1,000</div>
{{FIG_PADR}}
<p>The conclusion reverses. City B has higher rates in every age group; its crude rate is lower only because its population is younger.</p>
<h3>Indirect standardisation</h3>
<p>It is used when the age-specific rates of the studied population are not known, or when it is small and the rates are unstable. The rates of a reference population are applied to the studied population to calculate how many deaths would be expected. The ratio of observed to expected deaths is the <strong>standardised mortality ratio</strong> (SMR). Fictional example: a population of 10,000, 8,000 and 6,000 people in the three groups, with reference rates of 1.0, 4.5 and 25.0 per 1,000, would have 10 + 36 + 150 = 196 expected deaths. If 235 were observed, the SMR is 235 ÷ 196 = 1.20: 20% more deaths than expected.</p>
<h3>When to use it</h3>
<p>Standardise when comparing populations with different composition and the variable (age, sex) strongly influences the outcome. A standardised rate is not a real rate: it serves only for comparison, and its value depends on the standard population chosen. The crude rate remains useful for planning services, because it shows what actually happens in the population.</p>
<h3>Exercise</h3>
<p>One city has a crude mortality rate of 4 per 1,000, and another has 9 per 1,000. Can we say the second has a worse health situation?</p>
<details class="ans"><summary>See the commented answer</summary><div class="ans__body">
<p>Not yet. We need the age composition. If the second city has many more older people, the difference may come only from that. We need to compare standardised or age-specific rates.</p>
</div></details>
""")
