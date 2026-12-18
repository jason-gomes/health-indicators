# Conteúdo da Parte 1: Epidemiologia. Cada tópico tem título e corpo em PT e EN.
# Os números dos exemplos são fictícios e foram conferidos em código.

def ans(pt_label, en_label, body_pt, body_en):
    pass

EPI = []

def add(id_, title_pt, title_en, pt, en):
    EPI.append(dict(id=id_, title=(title_pt, title_en), pt=pt, en=en))

# 1 ------------------------------------------------------------------
add("introducao", "Introdução à epidemiologia: história e aplicações",
    "Introduction to epidemiology: history and applications",
"""
<p class="lead">A epidemiologia estuda como as doenças e outros agravos à saúde se distribuem nas populações e quais fatores explicam essa distribuição. O objetivo é usar esse conhecimento para prevenir, controlar e cuidar melhor.</p>
<h3>Para que serve</h3>
<ul>
<li>Descrever o estado de saúde de uma população e como ele muda no tempo.</li>
<li>Procurar causas e fatores de risco.</li>
<li>Avaliar se uma intervenção, um serviço ou uma política funciona.</li>
<li>Orientar decisões de gestão e de políticas públicas.</li>
</ul>
<h3>Um pouco de história</h3>
<ul>
<li>Hipócrates já relacionava doenças ao ambiente, às águas e aos lugares.</li>
<li>Em 1662, John Graunt analisou os boletins de mortalidade de Londres e mostrou que contar óbitos revela padrões.</li>
<li>No século XIX, William Farr organizou as estatísticas vitais da Inglaterra e defendeu o uso sistemático dos números em saúde.</li>
<li>Em 1854, durante uma epidemia de cólera em Londres, John Snow mapeou os óbitos e os ligou ao uso de uma bomba de água na Broad Street. Fez isso antes de a bactéria ser conhecida.</li>
</ul>
<h3>Exemplo resolvido</h3>
<p>O raciocínio de Snow começa por três perguntas simples: <em>quem</em> adoeceu, <em>onde</em> e <em>quando</em>. Ao marcar os casos no mapa, viu que se concentravam perto de uma fonte de água. A pergunta seguinte foi comparar quem usava essa fonte com quem não usava. Descrever primeiro e comparar depois é o caminho de quase todo estudo epidemiológico.</p>
<h3>Exercício</h3>
<p>Em uma escola, 30 crianças tiveram diarreia na mesma semana. Que perguntas sobre pessoa, lugar e tempo você faria antes de qualquer teste de laboratório?</p>
<details class="ans"><summary>Ver resposta comentada</summary><div class="ans__body">
<p><strong>Pessoa:</strong> idade, série, sexo, quem comeu o quê, quem tem doenças de base. <strong>Lugar:</strong> sala de aula, refeitório, bebedouro, casa e bairro das crianças. <strong>Tempo:</strong> data e hora do início dos sintomas de cada criança, o que mostra se houve uma fonte comum e única ou uma transmissão que se espalhou aos poucos.</p>
<p>Só depois dessa descrição aparecem as hipóteses que valem a pena testar.</p>
</div></details>
<p class="note"><strong>Cuidado.</strong> Epidemiologia não é só estudo de epidemias. Ela também trata de doenças crônicas, de lesões, de saúde mental e de qualquer outro problema de saúde que acontece em grupos de pessoas.</p>
""",
"""
<p class="lead">Epidemiology studies how diseases and other health problems are distributed in populations and which factors explain that distribution. The aim is to use this knowledge to prevent, control and care better.</p>
<h3>What it is for</h3>
<ul>
<li>Describing the health of a population and how it changes over time.</li>
<li>Looking for causes and risk factors.</li>
<li>Evaluating whether an intervention, a service or a policy works.</li>
<li>Informing management and public policy decisions.</li>
</ul>
<h3>A bit of history</h3>
<ul>
<li>Hippocrates already linked disease to environment, waters and places.</li>
<li>In 1662, John Graunt analysed the London bills of mortality and showed that counting deaths reveals patterns.</li>
<li>In the 19th century, William Farr organised England's vital statistics and argued for the systematic use of numbers in health.</li>
<li>In 1854, during a cholera epidemic in London, John Snow mapped the deaths and linked them to a water pump on Broad Street. He did this before the bacterium was known.</li>
</ul>
<h3>Worked example</h3>
<p>Snow's reasoning starts with three simple questions: <em>who</em> fell ill, <em>where</em> and <em>when</em>. Marking the cases on a map, he saw that they clustered near one water source. The next question was to compare people who used that source with people who did not. Describe first, compare afterwards: that is the path of almost every epidemiological study.</p>
<h3>Exercise</h3>
<p>In a school, 30 children had diarrhoea in the same week. What questions about person, place and time would you ask before any laboratory test?</p>
<details class="ans"><summary>See the commented answer</summary><div class="ans__body">
<p><strong>Person:</strong> age, grade, sex, who ate what, who has underlying conditions. <strong>Place:</strong> classroom, canteen, water fountain, the children's homes and neighbourhoods. <strong>Time:</strong> date and hour when each child's symptoms began, which shows whether there was a single common source or a transmission that spread gradually.</p>
<p>Only after this description do the hypotheses worth testing appear.</p>
</div></details>
<p class="note"><strong>Watch out.</strong> Epidemiology is not only the study of epidemics. It also deals with chronic diseases, injuries, mental health and any other health problem that happens in groups of people.</p>
""")

# 2 ------------------------------------------------------------------
add("determinantes", "Determinantes sociais da saúde",
    "Social determinants of health",
"""
<p class="lead">Os determinantes sociais da saúde são as condições em que as pessoas nascem, crescem, vivem, trabalham e envelhecem, e que ajudam a explicar por que alguns grupos adoecem e morrem mais do que outros.</p>
<h3>O que entra aqui</h3>
<p>Renda, trabalho, escolaridade, moradia, saneamento e água limpa, alimentação, racismo e outras formas de discriminação, território e acesso a serviços de saúde. O modelo de Dahlgren e Whitehead organiza esses fatores em camadas: as características individuais no centro, depois as redes comunitárias, as condições de vida e de trabalho e, por fora, as condições econômicas, culturais e ambientais gerais.</p>
<p>Quando as diferenças entre grupos são evitáveis e injustas, falamos em <strong>iniquidades em saúde</strong>.</p>
<h3>Exemplo resolvido</h3>
<p>Dois bairros da mesma cidade, com 30.000 habitantes cada, registraram em um ano 90 e 210 óbitos (números fictícios).</p>
<div class="eq">Bairro A: 90 ÷ 30.000 × 1.000 = 3,0 óbitos por 1.000 habitantes<br>Bairro B: 210 ÷ 30.000 × 1.000 = 7,0 óbitos por 1.000 habitantes<br>Razão B/A: 7,0 ÷ 3,0 = 2,3</div>
<p>O bairro B tem mais que o dobro da mortalidade. O número descreve a diferença, mas não a explica. Para entender o que está por trás, precisamos olhar a estrutura etária dos dois bairros, o saneamento, a renda, o acesso à atenção primária e outros fatores.</p>
<h3>Exercício</h3>
<p>Que dados você procuraria para investigar por que a mortalidade do bairro B é maior? Pense além do comportamento individual.</p>
<details class="ans"><summary>Ver resposta comentada</summary><div class="ans__body">
<p>Estrutura de idade (um bairro mais envelhecido tem mais óbitos esperados), cobertura de água tratada e esgoto, renda e escolaridade, tipo de moradia e aglomeração, distância e tempo de espera para a unidade de saúde, cobertura da atenção primária e das vacinas, exposição a violência e a riscos no trabalho. Boa parte desses dados existe em bases públicas.</p>
<p>Comparar os dois bairros é o começo da pergunta, não a resposta.</p>
</div></details>
<p class="note"><strong>Cuidado.</strong> Explicar uma diferença pelo "comportamento" das pessoas, sem olhar as condições em que elas vivem, costuma ser incompleto e injusto. E ver que uma condição social acompanha um desfecho não prova, sozinho, que ela o causa: é preciso o desenho de estudo e a análise certos, que veremos adiante.</p>
""",
"""
<p class="lead">The social determinants of health are the conditions in which people are born, grow, live, work and age, and which help explain why some groups fall ill and die more than others.</p>
<h3>What is included</h3>
<p>Income, work, schooling, housing, sanitation and clean water, food, racism and other forms of discrimination, territory and access to health services. The Dahlgren and Whitehead model arranges these factors in layers: individual characteristics at the centre, then community networks, living and working conditions and, on the outside, general economic, cultural and environmental conditions.</p>
<p>When differences between groups are avoidable and unfair, we speak of <strong>health inequities</strong>.</p>
<h3>Worked example</h3>
<p>Two neighbourhoods of the same city, with 30,000 inhabitants each, recorded 90 and 210 deaths in one year (fictional numbers).</p>
<div class="eq">Neighbourhood A: 90 ÷ 30,000 × 1,000 = 3.0 deaths per 1,000 inhabitants<br>Neighbourhood B: 210 ÷ 30,000 × 1,000 = 7.0 deaths per 1,000 inhabitants<br>Ratio B/A: 7.0 ÷ 3.0 = 2.3</div>
<p>Neighbourhood B has more than twice the mortality. The number describes the difference but does not explain it. To understand what lies behind it, we need to look at the age structure of the two neighbourhoods, sanitation, income, access to primary care and other factors.</p>
<h3>Exercise</h3>
<p>What data would you look for to investigate why mortality is higher in neighbourhood B? Think beyond individual behaviour.</p>
<details class="ans"><summary>See the commented answer</summary><div class="ans__body">
<p>Age structure (an older neighbourhood has more expected deaths), coverage of treated water and sewage, income and schooling, type of housing and crowding, distance and waiting time to the health unit, coverage of primary care and vaccines, exposure to violence and workplace hazards. Much of this data exists in public databases.</p>
<p>Comparing the two neighbourhoods is the start of the question, not the answer.</p>
</div></details>
<p class="note"><strong>Watch out.</strong> Explaining a difference by people's "behaviour" without looking at the conditions in which they live is often incomplete and unfair. And seeing that a social condition goes along with an outcome does not, on its own, prove that it causes it: that takes the right study design and analysis, which we will see later.</p>
""")

# 3 ------------------------------------------------------------------
add("descritiva", "Epidemiologia descritiva: pessoa, lugar e tempo",
    "Descriptive epidemiology: person, place and time",
"""
<p class="lead">Descrever é o primeiro passo: quem adoece (pessoa), onde (lugar) e quando (tempo). A descrição mostra o problema e levanta hipóteses.</p>
<h3>Pessoa, lugar e tempo</h3>
<ul>
<li><strong>Pessoa:</strong> idade, sexo, raça ou cor, ocupação, escolaridade, renda.</li>
<li><strong>Lugar:</strong> país, região, município, bairro, área urbana ou rural.</li>
<li><strong>Tempo:</strong> tendência ao longo de anos, sazonalidade (por estação), surtos e picos.</li>
</ul>
<h3>Contagens ou taxas?</h3>
<p>Para comparar grupos de tamanhos diferentes, a contagem engana. É preciso dividir pelo tamanho da população.</p>
<table class="data">
<caption>Casos de uma doença em duas cidades (números fictícios)</caption>
<thead><tr><th></th><th class="num">Casos</th><th class="num">População</th><th class="num">Casos por 1.000</th></tr></thead>
<tbody>
<tr><th scope="row">Cidade A</th><td class="num">120</td><td class="num">40.000</td><td class="num">3,0</td></tr>
<tr><th scope="row">Cidade B</th><td class="num">150</td><td class="num">100.000</td><td class="num">1,5</td></tr>
</tbody></table>
<p>A cidade B tem mais casos, mas a cidade A tem o dobro da taxa. Em termos de risco, a situação é pior na cidade A.</p>
<h3>Exercício</h3>
<p>Uma cidade C teve 90 casos e 20.000 habitantes. Qual é a taxa e como ela se compara às cidades A e B?</p>
<details class="ans"><summary>Ver resposta comentada</summary><div class="ans__body">
<p>90 ÷ 20.000 × 1.000 = 4,5 casos por 1.000, a maior das três, embora tenha o menor número de casos. Contagens dizem quanto trabalho os serviços terão; taxas dizem como o risco se distribui.</p>
</div></details>
<p class="note"><strong>Cuidado.</strong> Uma taxa também pode enganar se os grupos têm idades muito diferentes. Veremos isso na padronização, mais adiante.</p>
""",
"""
<p class="lead">Describing is the first step: who falls ill (person), where (place) and when (time). The description shows the problem and raises hypotheses.</p>
<h3>Person, place and time</h3>
<ul>
<li><strong>Person:</strong> age, sex, race or colour, occupation, schooling, income.</li>
<li><strong>Place:</strong> country, region, municipality, neighbourhood, urban or rural area.</li>
<li><strong>Time:</strong> trend over years, seasonality, outbreaks and peaks.</li>
</ul>
<h3>Counts or rates?</h3>
<p>To compare groups of different sizes, counts are misleading. You need to divide by the size of the population.</p>
<table class="data">
<caption>Cases of a disease in two cities (fictional numbers)</caption>
<thead><tr><th></th><th class="num">Cases</th><th class="num">Population</th><th class="num">Cases per 1,000</th></tr></thead>
<tbody>
<tr><th scope="row">City A</th><td class="num">120</td><td class="num">40,000</td><td class="num">3.0</td></tr>
<tr><th scope="row">City B</th><td class="num">150</td><td class="num">100,000</td><td class="num">1.5</td></tr>
</tbody></table>
<p>City B has more cases, but city A has twice the rate. In terms of risk, the situation is worse in city A.</p>
<h3>Exercise</h3>
<p>City C had 90 cases and 20,000 inhabitants. What is its rate and how does it compare with cities A and B?</p>
<details class="ans"><summary>See the commented answer</summary><div class="ans__body">
<p>90 ÷ 20,000 × 1,000 = 4.5 cases per 1,000, the highest of the three, even though it has the fewest cases. Counts tell how much work the services will have; rates tell how risk is distributed.</p>
</div></details>
<p class="note"><strong>Watch out.</strong> A rate can also mislead if the groups have very different ages. We will see this in standardisation, further on.</p>
""")

# 4 ------------------------------------------------------------------
add("incidencia", "Medidas de morbidade: incidência",
    "Measures of morbidity: incidence",
"""
<p class="lead">Incidência mede os casos <em>novos</em> de uma doença que surgem em uma população, durante um período, entre as pessoas que podiam adoecer.</p>
<div class="eq">Incidência = casos novos no período ÷ população em risco no início × 1.000 (ou 100.000)</div>
<p>A população em risco não inclui quem já tem a doença nem quem não pode tê-la (por exemplo, homens em um estudo de câncer de colo do útero). A incidência expressa o <strong>risco</strong> de adoecer. Existe também a taxa de incidência, que usa o tempo que cada pessoa ficou sob observação (pessoa-tempo) no denominador.</p>
<h3>Exemplo resolvido</h3>
<p>Em uma cidade com 20.000 pessoas em risco, surgiram 50 casos novos em um ano.</p>
<div class="eq">50 ÷ 20.000 × 1.000 = 2,5 casos novos por 1.000 pessoas por ano</div>
<h3>Exercício</h3>
<p>Em uma cidade de 10.000 habitantes, 500 já tinham a doença no início do ano. Durante o ano, surgiram 95 casos novos. Qual foi a incidência?</p>
<details class="ans"><summary>Ver resposta comentada</summary><div class="ans__body">
<p>Quem já tinha a doença não está em risco de ter um caso novo. A população em risco é 10.000 − 500 = 9.500.</p>
<div class="eq">95 ÷ 9.500 × 1.000 = 10 casos novos por 1.000 por ano</div>
<p>Se usássemos 10.000 no denominador, teríamos 9,5 por 1.000, um valor um pouco menor que o correto.</p>
</div></details>
<p class="note"><strong>Cuidado.</strong> Incidência é sobre casos novos; não conta quem já estava doente. Misturar as duas ideias é o erro mais comum nesse tópico.</p>
""",
"""
<p class="lead">Incidence measures the <em>new</em> cases of a disease that arise in a population, during a period, among people who could fall ill.</p>
<div class="eq">Incidence = new cases in the period ÷ population at risk at the start × 1,000 (or 100,000)</div>
<p>The population at risk does not include people who already have the disease or who cannot have it (for example, men in a study of cervical cancer). Incidence expresses the <strong>risk</strong> of falling ill. There is also the incidence rate, which uses the time each person was under observation (person-time) as the denominator.</p>
<h3>Worked example</h3>
<p>In a city with 20,000 people at risk, 50 new cases appeared in one year.</p>
<div class="eq">50 ÷ 20,000 × 1,000 = 2.5 new cases per 1,000 people per year</div>
<h3>Exercise</h3>
<p>In a city of 10,000 inhabitants, 500 already had the disease at the start of the year. During the year, 95 new cases appeared. What was the incidence?</p>
<details class="ans"><summary>See the commented answer</summary><div class="ans__body">
<p>People who already had the disease are not at risk of a new case. The population at risk is 10,000 − 500 = 9,500.</p>
<div class="eq">95 ÷ 9,500 × 1,000 = 10 new cases per 1,000 per year</div>
<p>If we used 10,000 in the denominator we would get 9.5 per 1,000, a slightly lower value than the correct one.</p>
</div></details>
<p class="note"><strong>Watch out.</strong> Incidence is about new cases; it does not count people who were already ill. Mixing the two ideas is the most common mistake in this topic.</p>
""")

# 5 ------------------------------------------------------------------
add("prevalencia", "Medidas de morbidade: prevalência",
    "Measures of morbidity: prevalence",
"""
<p class="lead">Prevalência mede quantas pessoas <em>têm</em> a doença em um momento (ou período), contando casos novos e antigos.</p>
<div class="eq">Prevalência = casos existentes ÷ população total × 100 (ou 1.000)</div>
<h3>Exemplo resolvido</h3>
<p>Na mesma cidade de 20.000 pessoas, 400 têm a doença em uma data de referência.</p>
<div class="eq">400 ÷ 20.000 × 100 = 2% (ou 20 por 1.000)</div>
<h3>Como incidência e prevalência se relacionam</h3>
<p>Quando a situação é estável e a doença é pouco frequente, vale aproximadamente:</p>
<div class="eq">Prevalência = incidência × duração média da doença</div>
<p>Na cidade do exemplo, a incidência foi de 2,5 por 1.000 por ano. Se a duração média da doença é de 8 anos, a prevalência esperada é 2,5 × 8 = 20 por 1.000, exatamente o que encontramos. Doenças que duram muito, como diabetes e hipertensão, têm prevalência alta mesmo com incidência moderada.</p>
<h3>Exercício</h3>
<p>Um novo tratamento não cura a doença, mas faz os pacientes viverem mais tempo com ela. O que acontece com a incidência e com a prevalência?</p>
<details class="ans"><summary>Ver resposta comentada</summary><div class="ans__body">
<p>A incidência não muda: o tratamento não alterou quantas pessoas adoecem. A prevalência aumenta, porque a duração da doença cresce e as pessoas permanecem na contagem por mais tempo. Por isso, uma prevalência maior pode ser uma boa notícia (mais sobrevida) e não um sinal de piora.</p>
</div></details>
<p class="note"><strong>Cuidado.</strong> Para estudar a causa de uma doença, a incidência é, em geral, mais adequada. A prevalência é útil para planejar serviços e medir a carga de doença.</p>
""",
"""
<p class="lead">Prevalence measures how many people <em>have</em> the disease at a moment (or during a period), counting new and old cases.</p>
<div class="eq">Prevalence = existing cases ÷ total population × 100 (or 1,000)</div>
<h3>Worked example</h3>
<p>In the same city of 20,000 people, 400 have the disease on a reference date.</p>
<div class="eq">400 ÷ 20,000 × 100 = 2% (or 20 per 1,000)</div>
<h3>How incidence and prevalence relate</h3>
<p>When the situation is stable and the disease is uncommon, the following holds approximately:</p>
<div class="eq">Prevalence = incidence × mean duration of the disease</div>
<p>In the example city, incidence was 2.5 per 1,000 per year. If the mean duration of the disease is 8 years, the expected prevalence is 2.5 × 8 = 20 per 1,000, exactly what we found. Diseases that last long, such as diabetes and hypertension, have high prevalence even with moderate incidence.</p>
<h3>Exercise</h3>
<p>A new treatment does not cure the disease but makes patients live longer with it. What happens to incidence and to prevalence?</p>
<details class="ans"><summary>See the commented answer</summary><div class="ans__body">
<p>Incidence does not change: the treatment did not alter how many people fall ill. Prevalence rises, because the duration of the disease grows and people stay in the count for longer. So a higher prevalence can be good news (longer survival) and not a sign of worsening.</p>
</div></details>
<p class="note"><strong>Watch out.</strong> To study the cause of a disease, incidence is usually more suitable. Prevalence is useful for planning services and measuring disease burden.</p>
""")

# 6 ------------------------------------------------------------------
add("historia-natural", "História natural da doença e níveis de prevenção",
    "Natural history of disease and levels of prevention",
"""
<p class="lead">A história natural é o caminho que a doença percorre sem intervenção. Conhecê-lo mostra em que momentos podemos agir e que tipo de ação faz sentido em cada um.</p>
<h3>Fases</h3>
<ol class="steps">
<li><strong>Suscetibilidade:</strong> a pessoa ainda não está doente, mas está exposta a fatores de risco.</li>
<li><strong>Fase subclínica:</strong> já há alterações no organismo, sem sintomas.</li>
<li><strong>Fase clínica:</strong> aparecem sintomas e sinais.</li>
<li><strong>Desfecho:</strong> cura, cronificação, incapacidade ou morte.</li>
</ol>
<h3>Níveis de prevenção</h3>
<table class="data">
<thead><tr><th>Nível</th><th>Quando age</th><th>Exemplos</th></tr></thead>
<tbody>
<tr><th scope="row">Primária</th><td>Antes da doença</td><td>Vacinação, água tratada, alimentação adequada, atividade física, redução do tabagismo</td></tr>
<tr><th scope="row">Secundária</th><td>Fase subclínica</td><td>Rastreamento e diagnóstico precoce, como medir a pressão arterial</td></tr>
<tr><th scope="row">Terciária</th><td>Doença instalada</td><td>Tratamento, reabilitação, prevenção de complicações e incapacidades</td></tr>
<tr><th scope="row">Quaternária</th><td>Em qualquer fase</td><td>Evitar excesso de exames e tratamentos que não trazem benefício</td></tr>
</tbody></table>
<h3>Exemplo resolvido</h3>
<p>Na hipertensão arterial: reduzir o sal e estimular atividade física na população é prevenção primária. Aferir a pressão em todas as consultas para descobrir casos sem sintomas é secundária. Tratar a pressão alta e reabilitar quem teve um AVC é terciária. Evitar medicar em excesso uma pessoa idosa frágil, com pressão pouco acima da meta, é quaternária.</p>
<h3>Exercício</h3>
<p>Classifique: (a) vacina contra o sarampo; (b) mamografia de rastreamento; (c) fisioterapia após um AVC; (d) suspender exames de rotina sem indicação clínica.</p>
<details class="ans"><summary>Ver resposta comentada</summary><div class="ans__body">
<p>(a) primária; (b) secundária; (c) terciária; (d) quaternária. Note que a mesma doença tem ações em vários níveis, e que a prevenção primária inclui também mudanças nas condições de vida, não só vacinas.</p>
</div></details>
""",
"""
<p class="lead">The natural history is the path a disease follows without intervention. Knowing it shows at which moments we can act and what kind of action makes sense at each one.</p>
<h3>Stages</h3>
<ol class="steps">
<li><strong>Susceptibility:</strong> the person is not yet ill but is exposed to risk factors.</li>
<li><strong>Subclinical stage:</strong> there are already changes in the body, without symptoms.</li>
<li><strong>Clinical stage:</strong> symptoms and signs appear.</li>
<li><strong>Outcome:</strong> cure, chronic course, disability or death.</li>
</ol>
<h3>Levels of prevention</h3>
<table class="data">
<thead><tr><th>Level</th><th>When it acts</th><th>Examples</th></tr></thead>
<tbody>
<tr><th scope="row">Primary</th><td>Before disease</td><td>Vaccination, treated water, adequate diet, physical activity, reducing smoking</td></tr>
<tr><th scope="row">Secondary</th><td>Subclinical stage</td><td>Screening and early diagnosis, such as measuring blood pressure</td></tr>
<tr><th scope="row">Tertiary</th><td>Established disease</td><td>Treatment, rehabilitation, preventing complications and disability</td></tr>
<tr><th scope="row">Quaternary</th><td>At any stage</td><td>Avoiding excess tests and treatments that bring no benefit</td></tr>
</tbody></table>
<h3>Worked example</h3>
<p>In hypertension: reducing salt and encouraging physical activity in the population is primary prevention. Measuring blood pressure at every visit to find cases without symptoms is secondary. Treating high blood pressure and rehabilitating someone who has had a stroke is tertiary. Avoiding over-medicating a frail older person whose pressure is slightly above target is quaternary.</p>
<h3>Exercise</h3>
<p>Classify: (a) measles vaccine; (b) screening mammography; (c) physiotherapy after a stroke; (d) stopping routine tests that have no clinical indication.</p>
<details class="ans"><summary>See the commented answer</summary><div class="ans__body">
<p>(a) primary; (b) secondary; (c) tertiary; (d) quaternary. Note that the same disease has actions at several levels, and that primary prevention also includes changes in living conditions, not only vaccines.</p>
</div></details>
""")

# 7 ------------------------------------------------------------------
add("mortalidade-1", "Medidas de mortalidade I",
    "Measures of mortality I",
"""
<p class="lead">A mortalidade mede os óbitos em uma população. É uma das medidas mais antigas e mais usadas, porque o óbito é um evento bem definido e registrado.</p>
<div class="eq">Coeficiente geral de mortalidade = óbitos no período ÷ população no meio do período × 1.000</div>
<p>Usa-se a população do meio do período porque ela muda ao longo do ano. Existem também os coeficientes <strong>específicos</strong>, por idade, sexo ou causa, e a <strong>mortalidade proporcional</strong>, que indica que parte dos óbitos se deve a uma causa.</p>
<h3>Exemplo resolvido</h3>
<p>Uma cidade com 30.000 habitantes registrou 150 óbitos em um ano, dos quais 30 por doenças cardiovasculares.</p>
<div class="eq">Geral: 150 ÷ 30.000 × 1.000 = 5,0 por 1.000<br>Por doenças cardiovasculares: 30 ÷ 30.000 × 1.000 = 1,0 por 1.000<br>Mortalidade proporcional: 30 ÷ 150 = 20% dos óbitos</div>
<h3>Exercício</h3>
<p>A cidade X teve 600 óbitos e tem 100.000 habitantes. A cidade Y teve 400 óbitos e tem 50.000 habitantes. Qual tem maior mortalidade geral? Isso quer dizer que Y é menos saudável?</p>
<details class="ans"><summary>Ver resposta comentada</summary><div class="ans__body">
<p>X: 600 ÷ 100.000 × 1.000 = 6,0 por 1.000. Y: 400 ÷ 50.000 × 1.000 = 8,0 por 1.000. Y tem o maior coeficiente. Mas isso só poderia ser concluído se as duas populações tivessem a mesma composição por idade: uma cidade com muitos idosos tem mais óbitos mesmo que a saúde de cada faixa etária seja igual. O próximo tópico mostra como resolver isso.</p>
</div></details>
<p class="note"><strong>Cuidado.</strong> Mortalidade proporcional não é risco de morrer. Se as mortes por uma causa caem em proporção, outra causa pode ter aumentado, ou os óbitos totais podem ter diminuído.</p>
""",
"""
<p class="lead">Mortality measures deaths in a population. It is one of the oldest and most used measures, because death is a well-defined, recorded event.</p>
<div class="eq">Crude mortality rate = deaths in the period ÷ mid-period population × 1,000</div>
<p>The mid-period population is used because it changes over the year. There are also <strong>specific</strong> rates, by age, sex or cause, and <strong>proportional mortality</strong>, which shows what share of deaths is due to a cause.</p>
<h3>Worked example</h3>
<p>A city with 30,000 inhabitants recorded 150 deaths in one year, 30 of them from cardiovascular diseases.</p>
<div class="eq">Crude: 150 ÷ 30,000 × 1,000 = 5.0 per 1,000<br>Cardiovascular: 30 ÷ 30,000 × 1,000 = 1.0 per 1,000<br>Proportional mortality: 30 ÷ 150 = 20% of deaths</div>
<h3>Exercise</h3>
<p>City X had 600 deaths and has 100,000 inhabitants. City Y had 400 deaths and has 50,000 inhabitants. Which has the higher crude mortality? Does that mean Y is less healthy?</p>
<details class="ans"><summary>See the commented answer</summary><div class="ans__body">
<p>X: 600 ÷ 100,000 × 1,000 = 6.0 per 1,000. Y: 400 ÷ 50,000 × 1,000 = 8.0 per 1,000. Y has the higher rate. But that could only be concluded if the two populations had the same age composition: a city with many older people has more deaths even if the health of each age group is the same. The next topic shows how to solve this.</p>
</div></details>
<p class="note"><strong>Watch out.</strong> Proportional mortality is not the risk of dying. If the share of deaths from one cause falls, another cause may have risen, or total deaths may have fallen.</p>
""")

# 8 ------------------------------------------------------------------
add("mortalidade-2", "Medidas de mortalidade II",
    "Measures of mortality II",
"""
<p class="lead">Alguns coeficientes têm nomes e denominadores próprios. E, para comparar populações com idades diferentes, usamos a padronização.</p>
<h3>Coeficientes importantes</h3>
<ul>
<li><strong>Mortalidade infantil:</strong> óbitos de menores de 1 ano ÷ nascidos vivos × 1.000.</li>
<li><strong>Razão de mortalidade materna:</strong> óbitos maternos ÷ nascidos vivos × 100.000.</li>
<li><strong>Letalidade:</strong> óbitos entre os doentes ÷ número de doentes × 100. Mede a gravidade de uma doença, não o risco de morrer dela na população.</li>
</ul>
<div class="eq">Infantil: 12 óbitos ÷ 1.500 nascidos vivos × 1.000 = 8,0 por 1.000<br>Materna: 3 óbitos ÷ 6.000 nascidos vivos × 100.000 = 50 por 100.000<br>Letalidade: 6 óbitos ÷ 120 casos × 100 = 5%</div>
<h3>Exemplo resolvido: padronização por idade</h3>
<p>Duas cidades têm exatamente as mesmas taxas por idade: 2 por 1.000 entre os jovens e 20 por 1.000 entre os idosos. A cidade A tem 80% de jovens e 20% de idosos; a cidade B, 50% e 50% (números fictícios).</p>
<div class="eq">A: 0,8 × 2 + 0,2 × 20 = 1,6 + 4,0 = 5,6 por 1.000<br>B: 0,5 × 2 + 0,5 × 20 = 1,0 + 10,0 = 11,0 por 1.000</div>
<p>O coeficiente geral de B é o dobro do de A, sem que o risco em nenhuma faixa etária seja diferente. A diferença vem só da composição por idade. Na <strong>padronização direta</strong>, aplicamos as taxas de cada população a uma mesma população padrão. Se usássemos 65% de jovens e 35% de idosos como padrão, as duas cidades dariam 0,65 × 2 + 0,35 × 20 = 8,3 por 1.000, e a comparação seria justa.</p>
<h3>Exercício</h3>
<p>Uma cidade registrou 18 óbitos de menores de 1 ano e 2.400 nascidos vivos. Qual é a mortalidade infantil?</p>
<details class="ans"><summary>Ver resposta comentada</summary><div class="ans__body">
<p>18 ÷ 2.400 × 1.000 = 7,5 por 1.000 nascidos vivos. Em cidades pequenas, poucos óbitos a mais ou a menos mudam muito esse número, por isso convém olhar vários anos juntos. Esse cuidado volta no tópico de bioestatística sobre variação aleatória.</p>
</div></details>
<p class="note"><strong>Cuidado.</strong> Letalidade não é mortalidade: o denominador da letalidade são os doentes, o da mortalidade é a população toda.</p>
""",
"""
<p class="lead">Some rates have their own names and denominators. And to compare populations of different ages we use standardisation.</p>
<h3>Important rates</h3>
<ul>
<li><strong>Infant mortality:</strong> deaths under 1 year ÷ live births × 1,000.</li>
<li><strong>Maternal mortality ratio:</strong> maternal deaths ÷ live births × 100,000.</li>
<li><strong>Case fatality:</strong> deaths among the sick ÷ number of sick people × 100. It measures how severe a disease is, not the risk of dying from it in the population.</li>
</ul>
<div class="eq">Infant: 12 deaths ÷ 1,500 live births × 1,000 = 8.0 per 1,000<br>Maternal: 3 deaths ÷ 6,000 live births × 100,000 = 50 per 100,000<br>Case fatality: 6 deaths ÷ 120 cases × 100 = 5%</div>
<h3>Worked example: age standardisation</h3>
<p>Two cities have exactly the same age-specific rates: 2 per 1,000 among the young and 20 per 1,000 among the old. City A has 80% young and 20% old; city B, 50% and 50% (fictional numbers).</p>
<div class="eq">A: 0.8 × 2 + 0.2 × 20 = 1.6 + 4.0 = 5.6 per 1,000<br>B: 0.5 × 2 + 0.5 × 20 = 1.0 + 10.0 = 11.0 per 1,000</div>
<p>B's crude rate is double A's, without the risk in any age group being different. The difference comes only from age composition. In <strong>direct standardisation</strong>, we apply each population's rates to one common standard population. If we used 65% young and 35% old as the standard, both cities would give 0.65 × 2 + 0.35 × 20 = 8.3 per 1,000, and the comparison would be fair.</p>
<h3>Exercise</h3>
<p>A city recorded 18 deaths under 1 year of age and 2,400 live births. What is the infant mortality?</p>
<details class="ans"><summary>See the commented answer</summary><div class="ans__body">
<p>18 ÷ 2,400 × 1,000 = 7.5 per 1,000 live births. In small cities, a few more or fewer deaths change this number a lot, so it is wise to look at several years together. This care returns in the biostatistics topic on random variation.</p>
</div></details>
<p class="note"><strong>Watch out.</strong> Case fatality is not mortality: the denominator of case fatality is the sick, that of mortality is the whole population.</p>
""")

# 9 ------------------------------------------------------------------
add("datasus", "Dados de saúde no DATASUS",
    "Health data in DATASUS",
"""
<p class="lead">O DATASUS reúne os sistemas de informação do Sistema Único de Saúde e disponibiliza dados públicos para qualquer pessoa consultar. Saber buscar e ler esses dados é uma habilidade prática central desta disciplina.</p>
<h3>Alguns sistemas</h3>
<ul>
<li><strong>SIM:</strong> Sistema de Informações sobre Mortalidade (óbitos e suas causas).</li>
<li><strong>SINASC:</strong> Sistema de Informações sobre Nascidos Vivos.</li>
<li><strong>SIH:</strong> Sistema de Informações Hospitalares (internações pelo SUS).</li>
<li><strong>SINAN:</strong> Sistema de Informação de Agravos de Notificação (doenças de notificação compulsória).</li>
</ul>
<p>Os números absolutos precisam de denominadores. As estimativas e os censos de população vêm do IBGE.</p>
<h3>Passo a passo de uma consulta</h3>
<ol class="steps">
<li>Formule a pergunta: o quê, onde e quando. Por exemplo, "quantos óbitos de menores de 1 ano em meu município em um ano?".</li>
<li>Escolha o sistema que contém esse evento (aqui, o SIM).</li>
<li>No tabulador, defina o que vai nas linhas, nas colunas e qual é o conteúdo (contagem de óbitos).</li>
<li>Aplique os filtros: ano, município, faixa etária.</li>
<li>Obtenha o denominador no outro sistema (aqui, nascidos vivos no SINASC) e calcule o coeficiente.</li>
<li>Leia com cuidado: confira o período, a definição de cada variável e se os dados do último ano são preliminares.</li>
</ol>
<h3>Exercício</h3>
<p>Calcule a mortalidade infantil do seu município em um ano à sua escolha e compare com a de um município vizinho. Como você interpretaria uma diferença?</p>
<details class="ans"><summary>Ver resposta comentada</summary><div class="ans__body">
<p>Mortalidade infantil = óbitos de menores de 1 ano (SIM) ÷ nascidos vivos (SINASC) × 1.000, no mesmo município e no mesmo ano. Em municípios pequenos, com poucos nascimentos, uma ou duas mortes mudam muito a taxa: prefira somar três a cinco anos antes de comparar. Se a diferença persistir, procure os determinantes (saneamento, renda, acesso ao pré-natal e ao parto) e verifique se não é falha de registro.</p>
</div></details>
<p class="note"><strong>Cuidado.</strong> As interfaces do site do DATASUS mudam com o tempo. O raciocínio da consulta continua o mesmo: pergunta, sistema, filtros, denominador e leitura crítica.</p>
<p><a href="https://www.gov.br/saude/pt-br/composicao/seidigi/demas/tabuladores" rel="noopener">Tabuladores do SUS (TABNET e TABWIN), no portal do Ministério da Saúde</a></p>
""",
"""
<p class="lead">DATASUS brings together the information systems of Brazil's Unified Health System (SUS) and makes public data available for anyone to consult. Knowing how to search and read this data is a central practical skill in this course.</p>
<h3>Some systems</h3>
<ul>
<li><strong>SIM:</strong> Mortality Information System (deaths and their causes).</li>
<li><strong>SINASC:</strong> Live Birth Information System.</li>
<li><strong>SIH:</strong> Hospital Information System (SUS hospital admissions).</li>
<li><strong>SINAN:</strong> Notifiable Diseases Information System.</li>
</ul>
<p>Absolute numbers need denominators. Population estimates and censuses come from IBGE, the national statistics institute.</p>
<h3>Step by step through a query</h3>
<ol class="steps">
<li>Formulate the question: what, where and when. For example, "how many deaths under 1 year of age in my municipality in one year?".</li>
<li>Choose the system that holds that event (here, SIM).</li>
<li>In the tabulation tool, define what goes in rows, in columns and what the content is (count of deaths).</li>
<li>Apply filters: year, municipality, age group.</li>
<li>Get the denominator from the other system (here, live births in SINASC) and calculate the rate.</li>
<li>Read carefully: check the period, the definition of each variable and whether the latest year's data are preliminary.</li>
</ol>
<h3>Exercise</h3>
<p>Calculate the infant mortality of your municipality in a year of your choice and compare it with a neighbouring municipality. How would you interpret a difference?</p>
<details class="ans"><summary>See the commented answer</summary><div class="ans__body">
<p>Infant mortality = deaths under 1 year (SIM) ÷ live births (SINASC) × 1,000, in the same municipality and year. In small municipalities, with few births, one or two deaths change the rate a lot: prefer to add three to five years before comparing. If the difference persists, look for determinants (sanitation, income, access to prenatal care and childbirth) and check that it is not a registration failure.</p>
</div></details>
<p class="note"><strong>Watch out.</strong> The interfaces of the DATASUS site change over time. The logic of the query stays the same: question, system, filters, denominator and critical reading.</p>
<p><a href="https://www.gov.br/saude/pt-br/composicao/seidigi/demas/tabuladores" rel="noopener">SUS tabulators (TABNET and TABWIN), on the Ministry of Health portal</a> (in Portuguese)</p>
""")

# 10 -----------------------------------------------------------------
add("transicao-demografica", "Transição demográfica",
    "Demographic transition",
"""
<p class="lead">A transição demográfica é a passagem de uma população com muitos nascimentos e muitas mortes para uma com poucos nascimentos e poucas mortes. No meio do caminho, a população cresce e depois envelhece.</p>
<h3>Fases</h3>
<ol class="steps">
<li><strong>Alta natalidade e alta mortalidade:</strong> a população cresce pouco.</li>
<li><strong>A mortalidade cai primeiro</strong> (saneamento, vacinas, nutrição) e a natalidade continua alta: a população cresce rápido.</li>
<li><strong>A natalidade cai também:</strong> o crescimento desacelera e a proporção de idosos aumenta.</li>
<li><strong>Baixa natalidade e baixa mortalidade:</strong> população envelhecida, que pode até diminuir.</li>
</ol>
<p>A pirâmide etária acompanha a mudança: de uma base larga e topo estreito para um formato mais retangular, com base menor e mais idosos.</p>
<h3>Exemplo resolvido</h3>
<p>Em uma população fictícia, a natalidade caiu de 38 para 14 nascidos vivos por 1.000 habitantes, e a mortalidade de 15 para 9 por 1.000. O crescimento natural (natalidade menos mortalidade) passou de 23 para 5 por 1.000, ou seja, de 2,3% para 0,5% ao ano. A população continua crescendo, mas bem mais devagar, e a proporção de idosos sobe.</p>
<h3>Exercício</h3>
<p>Em que fase está uma população com natalidade de 40 e mortalidade de 35 por 1.000? E outra com natalidade de 38 e mortalidade de 15?</p>
<details class="ans"><summary>Ver resposta comentada</summary><div class="ans__body">
<p>A primeira (40 e 35) está na fase 1: ambas altas, crescimento natural de apenas 5 por 1.000. A segunda (38 e 15) está na fase 2: a mortalidade já caiu, a natalidade ainda não, e o crescimento natural é de 23 por 1.000. A transição, portanto, não é só "envelhecimento": começa pela queda da mortalidade.</p>
</div></details>
<p class="note"><strong>Cuidado.</strong> As fases são um modelo. Cada país, e cada região de um mesmo país, percorre o caminho em ritmos diferentes, e as desigualdades sociais fazem parte disso.</p>
""",
"""
<p class="lead">The demographic transition is the passage from a population with many births and many deaths to one with few births and few deaths. On the way, the population grows and then ages.</p>
<h3>Stages</h3>
<ol class="steps">
<li><strong>High birth rate and high death rate:</strong> the population grows little.</li>
<li><strong>Mortality falls first</strong> (sanitation, vaccines, nutrition) while the birth rate stays high: the population grows fast.</li>
<li><strong>The birth rate falls too:</strong> growth slows down and the proportion of older people rises.</li>
<li><strong>Low birth rate and low death rate:</strong> an aged population, which may even shrink.</li>
</ol>
<p>The age pyramid follows the change: from a wide base and narrow top to a more rectangular shape, with a smaller base and more older people.</p>
<h3>Worked example</h3>
<p>In a fictional population, the birth rate fell from 38 to 14 live births per 1,000 inhabitants, and mortality from 15 to 9 per 1,000. Natural growth (birth rate minus death rate) went from 23 to 5 per 1,000, that is, from 2.3% to 0.5% a year. The population keeps growing, but much more slowly, and the proportion of older people rises.</p>
<h3>Exercise</h3>
<p>At what stage is a population with a birth rate of 40 and a death rate of 35 per 1,000? And another with 38 and 15?</p>
<details class="ans"><summary>See the commented answer</summary><div class="ans__body">
<p>The first (40 and 35) is at stage 1: both high, natural growth of only 5 per 1,000. The second (38 and 15) is at stage 2: mortality has already fallen, the birth rate has not, and natural growth is 23 per 1,000. The transition, then, is not only "ageing": it starts with the fall in mortality.</p>
</div></details>
<p class="note"><strong>Watch out.</strong> The stages are a model. Each country, and each region of one country, goes through the path at different speeds, and social inequalities are part of that.</p>
""")

# 11 -----------------------------------------------------------------
add("transicao-epidemiologica", "Transição epidemiológica",
    "Epidemiological transition",
"""
<p class="lead">A transição epidemiológica descreve a mudança no perfil das doenças que mais causam adoecimento e morte: das infecciosas e parasitárias para as crônicas não transmissíveis e as causas externas. Ela acompanha a transição demográfica.</p>
<h3>Ideias centrais</h3>
<ul>
<li>Com saneamento, vacinas, melhor nutrição e antibióticos, caem as mortes por doenças infecciosas.</li>
<li>Como mais gente chega à idade adulta e à velhice, ganham peso as doenças cardiovasculares, o câncer e o diabetes.</li>
<li>Em países como o Brasil, as etapas se sobrepõem: doenças infecciosas, crônicas e causas externas, como a violência e os acidentes de trânsito, coexistem, e variam entre regiões e grupos sociais.</li>
</ul>
<h3>Exemplo resolvido</h3>
<table class="data">
<caption>Proporção dos óbitos por grupo de causas (números fictícios)</caption>
<thead><tr><th>Grupo de causas</th><th class="num">1980</th><th class="num">2020</th></tr></thead>
<tbody>
<tr><th scope="row">Infecciosas e parasitárias</th><td class="num">30%</td><td class="num">10%</td></tr>
<tr><th scope="row">Cardiovasculares</th><td class="num">20%</td><td class="num">30%</td></tr>
<tr><th scope="row">Causas externas</th><td class="num">10%</td><td class="num">12%</td></tr>
<tr><th scope="row">Outras</th><td class="num">40%</td><td class="num">48%</td></tr>
</tbody></table>
<p>As infecciosas passaram de 30% para 10% dos óbitos e as cardiovasculares de 20% para 30%: o perfil mudou.</p>
<h3>Exercício</h3>
<p>Isso significa que as doenças cardiovasculares passaram a matar mais pessoas por 1.000 habitantes? Que informação falta?</p>
<details class="ans"><summary>Ver resposta comentada</summary><div class="ans__body">
<p>Não necessariamente. A tabela mostra proporções, e a proporção de uma causa sobe quando outras causas caem, mesmo que o número de mortes por ela não aumente. Faltam os coeficientes de mortalidade por causa (óbitos por 1.000 habitantes, de preferência padronizados por idade) nos dois momentos. Sem eles, não dá para dizer se o risco de morrer por doença cardiovascular aumentou.</p>
</div></details>
""",
"""
<p class="lead">The epidemiological transition describes the change in the profile of diseases that cause most illness and death: from infectious and parasitic diseases to chronic non-communicable diseases and external causes. It goes along with the demographic transition.</p>
<h3>Central ideas</h3>
<ul>
<li>With sanitation, vaccines, better nutrition and antibiotics, deaths from infectious diseases fall.</li>
<li>As more people reach adulthood and old age, cardiovascular diseases, cancer and diabetes gain weight.</li>
<li>In countries like Brazil the stages overlap: infectious diseases, chronic diseases and external causes, such as violence and traffic accidents, coexist, and vary between regions and social groups.</li>
</ul>
<h3>Worked example</h3>
<table class="data">
<caption>Share of deaths by group of causes (fictional numbers)</caption>
<thead><tr><th>Group of causes</th><th class="num">1980</th><th class="num">2020</th></tr></thead>
<tbody>
<tr><th scope="row">Infectious and parasitic</th><td class="num">30%</td><td class="num">10%</td></tr>
<tr><th scope="row">Cardiovascular</th><td class="num">20%</td><td class="num">30%</td></tr>
<tr><th scope="row">External causes</th><td class="num">10%</td><td class="num">12%</td></tr>
<tr><th scope="row">Other</th><td class="num">40%</td><td class="num">48%</td></tr>
</tbody></table>
<p>Infectious diseases went from 30% to 10% of deaths and cardiovascular diseases from 20% to 30%: the profile changed.</p>
<h3>Exercise</h3>
<p>Does this mean cardiovascular diseases now kill more people per 1,000 inhabitants? What information is missing?</p>
<details class="ans"><summary>See the commented answer</summary><div class="ans__body">
<p>Not necessarily. The table shows proportions, and the proportion of one cause rises when other causes fall, even if the number of deaths from it does not increase. What is missing are the cause-specific mortality rates (deaths per 1,000 inhabitants, preferably age-standardised) at both moments. Without them we cannot say whether the risk of dying from cardiovascular disease increased.</p>
</div></details>
""")

# 12 -----------------------------------------------------------------
add("transicao-nutricional", "Transição nutricional",
    "Nutritional transition",
"""
<p class="lead">A transição nutricional é a mudança no perfil de alimentação e de estado nutricional de uma população: da predominância de desnutrição para o aumento do sobrepeso e da obesidade.</p>
<h3>Ideias centrais</h3>
<ul>
<li>Mudanças na renda, na urbanização e na oferta de alimentos alteram o que as pessoas comem: aumenta o consumo de alimentos ultraprocessados e diminui o de alimentos in natura.</li>
<li>Os extremos coexistem. Em uma mesma cidade, ou até em uma mesma família, pode haver criança com déficit de altura e adulto com obesidade.</li>
<li>O acesso a comida de qualidade é um determinante social: depende de renda, de território e de políticas públicas.</li>
</ul>
<h3>Exemplo resolvido</h3>
<p>Em um município fictício, uma pesquisa encontrou 6% das crianças menores de 5 anos com baixa estatura para a idade e 24% dos adultos com obesidade. Um único indicador não conta a história: os dois problemas existem ao mesmo tempo e podem se concentrar em bairros diferentes, ou nos mesmos.</p>
<h3>Exercício</h3>
<p>Quais indicadores você usaria para acompanhar a transição nutricional em um município?</p>
<details class="ans"><summary>Ver resposta comentada</summary><div class="ans__body">
<p>Para a desnutrição: prevalência de baixa estatura e de baixo peso em crianças. Para o excesso: prevalência de sobrepeso e obesidade em crianças e em adultos. Para o contexto: prevalência de insegurança alimentar, renda, acesso a água potável. Cada indicador exige uma definição clara e os pontos de corte padronizados (por exemplo, as curvas de crescimento da OMS para crianças), para que a comparação entre locais e anos seja válida.</p>
</div></details>
""",
"""
<p class="lead">The nutritional transition is the change in a population's diet and nutritional status: from a predominance of undernutrition to a rise in overweight and obesity.</p>
<h3>Central ideas</h3>
<ul>
<li>Changes in income, urbanisation and food supply alter what people eat: consumption of ultra-processed foods rises and that of unprocessed foods falls.</li>
<li>The extremes coexist. In one city, or even in one family, there may be a child with stunting and an adult with obesity.</li>
<li>Access to good food is a social determinant: it depends on income, territory and public policy.</li>
</ul>
<h3>Worked example</h3>
<p>In a fictional municipality, a survey found 6% of children under 5 with low height for age and 24% of adults with obesity. A single indicator does not tell the story: both problems exist at the same time and may concentrate in different neighbourhoods, or in the same ones.</p>
<h3>Exercise</h3>
<p>Which indicators would you use to monitor the nutritional transition in a municipality?</p>
<details class="ans"><summary>See the commented answer</summary><div class="ans__body">
<p>For undernutrition: prevalence of stunting and of low weight in children. For excess: prevalence of overweight and obesity in children and adults. For context: prevalence of food insecurity, income, access to safe drinking water. Each indicator needs a clear definition and standard cut-offs (for example, the WHO growth curves for children), so that comparisons between places and years are valid.</p>
</div></details>
""")
