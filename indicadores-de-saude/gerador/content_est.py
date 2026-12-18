# Parte 3: Estudos em saúde (desenhos de estudo, medidas de associação, vieses).
# Texto próprio; números fictícios conferidos em código.

EST = []

def add(id_, title_pt, title_en, pt, en):
    EST.append(dict(id=id_, title=(title_pt, title_en), pt=pt, en=en))

# ---------------------------------------------------------------------
add("estudos-intro", "Do descrever ao comparar: tipos de estudo",
    "From describing to comparing: types of study",
"""
<p class="lead">O desenho do estudo decide o que ele pode e o que não pode responder. Antes de olhar o resultado, pergunte: como esse estudo foi feito?</p>
<h3>Descritivos e analíticos</h3>
<p>Os estudos <strong>descritivos</strong> mostram como a saúde se distribui em pessoa, lugar e tempo: relatos e séries de casos, estudos de incidência e de prevalência. Eles levantam hipóteses. Os estudos <strong>analíticos</strong> comparam grupos para testar uma hipótese, por exemplo: quem se expõe a um fator adoece mais?</p>
<h3>Observacionais e experimentais</h3>
<p>Nos estudos <strong>observacionais</strong>, o pesquisador observa o que acontece sem decidir quem recebe o quê. Nos <strong>experimentais</strong>, ele distribui a intervenção entre os participantes, de preferência por sorteio (randomização).</p>
<table class="data">
<thead><tr><th scope="col">Desenho</th><th scope="col">Unidade</th><th scope="col">Como começa</th><th scope="col">Medida principal</th></tr></thead>
<tbody>
<tr><th scope="row">Transversal</th><td>Indivíduo</td><td>Mede exposição e desfecho ao mesmo tempo</td><td>Prevalência; razão de prevalências</td></tr>
<tr><th scope="row">Ecológico</th><td>Grupo</td><td>Compara médias ou taxas entre grupos</td><td>Correlação entre taxas</td></tr>
<tr><th scope="row">Caso-controle</th><td>Indivíduo</td><td>Parte do desfecho: casos e controles</td><td>Razão de chances</td></tr>
<tr><th scope="row">Coorte</th><td>Indivíduo</td><td>Parte da exposição e acompanha</td><td>Incidência; risco relativo</td></tr>
<tr><th scope="row">Ensaio clínico randomizado</th><td>Indivíduo</td><td>Sorteia a intervenção e acompanha</td><td>Risco relativo; diferença de risco</td></tr>
</tbody></table>
<h3>Como escolher o desenho</h3>
<p>A pergunta orienta a escolha. Para dimensionar um problema agora, o estudo transversal. Para uma doença rara, o caso-controle. Para uma exposição rara ou para medir incidência, a coorte. Para saber se uma intervenção funciona, o ensaio randomizado, quando é ético e possível. Para uma primeira exploração com dados que já existem, o estudo ecológico.</p>
<p>Em geral, quanto mais o desenho controla o acaso e os vieses, mais forte é a evidência, mas isso não é uma regra rígida: um ensaio mal conduzido pode valer menos que uma boa coorte.</p>
<h3>Exercício</h3>
<p>Qual desenho você usaria? (a) Descobrir se um novo medicamento reduz internações por insuficiência cardíaca. (b) Investigar uma doença rara que atinge 30 pessoas em uma região. (c) Medir quantos adolescentes de uma cidade têm sobrepeso hoje.</p>
<details class="ans"><summary>Ver resposta comentada</summary><div class="ans__body">
<p>(a) Ensaio clínico randomizado. (b) Caso-controle: com tão poucos casos, acompanhar uma coorte levaria anos. (c) Transversal, que mede a prevalência no momento do estudo.</p>
</div></details>
""",
"""
<p class="lead">The study design decides what the study can and cannot answer. Before looking at the result, ask: how was this study done?</p>
<h3>Descriptive and analytical</h3>
<p><strong>Descriptive</strong> studies show how health is distributed by person, place and time: case reports and case series, incidence and prevalence studies. They generate hypotheses. <strong>Analytical</strong> studies compare groups to test a hypothesis, for example: do people exposed to a factor fall ill more often?</p>
<h3>Observational and experimental</h3>
<p>In <strong>observational</strong> studies, the researcher observes what happens without deciding who receives what. In <strong>experimental</strong> studies, the researcher assigns the intervention among participants, preferably by lottery (randomisation).</p>
<table class="data">
<thead><tr><th scope="col">Design</th><th scope="col">Unit</th><th scope="col">How it starts</th><th scope="col">Main measure</th></tr></thead>
<tbody>
<tr><th scope="row">Cross-sectional</th><td>Individual</td><td>Measures exposure and outcome at the same time</td><td>Prevalence; prevalence ratio</td></tr>
<tr><th scope="row">Ecological</th><td>Group</td><td>Compares averages or rates between groups</td><td>Correlation between rates</td></tr>
<tr><th scope="row">Case-control</th><td>Individual</td><td>Starts from the outcome: cases and controls</td><td>Odds ratio</td></tr>
<tr><th scope="row">Cohort</th><td>Individual</td><td>Starts from the exposure and follows up</td><td>Incidence; relative risk</td></tr>
<tr><th scope="row">Randomised clinical trial</th><td>Individual</td><td>Randomly assigns the intervention and follows up</td><td>Relative risk; risk difference</td></tr>
</tbody></table>
<h3>How to choose the design</h3>
<p>The question guides the choice. To size a problem now, the cross-sectional study. For a rare disease, the case-control. For a rare exposure, or to measure incidence, the cohort. To know whether an intervention works, the randomised trial, when it is ethical and feasible. For a first exploration with data that already exist, the ecological study.</p>
<p>In general, the more a design controls chance and bias, the stronger the evidence, but this is not a rigid rule: a poorly conducted trial can be worth less than a good cohort.</p>
<h3>Exercise</h3>
<p>Which design would you use? (a) Finding out whether a new drug reduces hospital admissions for heart failure. (b) Investigating a rare disease affecting 30 people in a region. (c) Measuring how many adolescents in a city are overweight today.</p>
<details class="ans"><summary>See the commented answer</summary><div class="ans__body">
<p>(a) Randomised clinical trial. (b) Case-control: with so few cases, following a cohort would take years. (c) Cross-sectional, which measures prevalence at the time of the study.</p>
</div></details>
""")

# ---------------------------------------------------------------------
add("medidas-associacao", "Medidas de associação: risco relativo e razão de chances",
    "Measures of association: relative risk and odds ratio",
"""
<p class="lead">Comparar dois grupos exige uma medida. As mais usadas são o risco relativo, a diferença de risco e a razão de chances, todas calculadas a partir da tabela dois por dois.</p>
<h3>A tabela</h3>
<table class="data">
<thead><tr><td></td><th scope="col">Com o desfecho</th><th scope="col">Sem o desfecho</th><th scope="col">Total</th></tr></thead>
<tbody>
<tr><th scope="row">Expostos</th><td>a</td><td>b</td><td>a + b</td></tr>
<tr><th scope="row">Não expostos</th><td>c</td><td>d</td><td>c + d</td></tr>
</tbody></table>
<h3>As medidas</h3>
<ul>
<li><strong>Risco</strong> nos expostos: a ÷ (a + b). Nos não expostos: c ÷ (c + d).</li>
<li><strong>Risco relativo (RR):</strong> risco nos expostos ÷ risco nos não expostos. RR = 1 significa nenhuma associação; acima de 1, a exposição está associada a mais desfecho; abaixo de 1, a menos.</li>
<li><strong>Diferença de risco:</strong> risco nos expostos − risco nos não expostos. Mostra quantos casos a mais (ou a menos) por 100 pessoas.</li>
<li><strong>Razão de chances (<em>odds ratio</em>, OR):</strong> (a × d) ÷ (b × c). É a medida dos estudos caso-controle, em que não se conhece o risco. Quando o desfecho é raro, o OR é próximo do RR.</li>
<li><strong>Número necessário para tratar (NNT):</strong> 1 ÷ diferença de risco, quando a intervenção reduz o risco. É o número de pessoas que precisam receber a intervenção para evitar um desfecho.</li>
</ul>
<h3>Exemplo resolvido: coorte</h3>
<p>Em uma coorte fictícia, 30 de 200 fumantes e 15 de 300 não fumantes desenvolveram uma doença em 10 anos.</p>
<div class="eq">Risco nos fumantes = 30 ÷ 200 = 15%<br>Risco nos não fumantes = 15 ÷ 300 = 5%<br>RR = 15 ÷ 5 = 3,0<br>Diferença de risco = 15% − 5% = 10 pontos percentuais</div>
{{FIG_RISK}}
<p>Os fumantes tiveram o triplo do risco, e 10 casos a mais a cada 100 pessoas em 10 anos.</p>
<h3>Exemplo resolvido: caso-controle</h3>
<p>Em um estudo caso-controle fictício, 40 dos 60 casos e 30 dos 120 controles tinham a exposição.</p>
<div class="eq">Casos: a = 40 expostos; c = 20 não expostos<br>Controles: b = 30 expostos; d = 90 não expostos<br>OR = (40 × 90) ÷ (30 × 20) = 3.600 ÷ 600 = 6,0</div>
<p>As chances de exposição foram 6 vezes maiores entre os casos.</p>
<h3>Exercício</h3>
<p>Em um ensaio fictício, 8 de 100 pacientes que receberam o medicamento e 12 de 100 que receberam placebo tiveram o desfecho. Calcule o RR, a diferença de risco e o NNT.</p>
<details class="ans"><summary>Ver resposta comentada</summary><div class="ans__body">
<div class="eq">RR = 8% ÷ 12% = 0,67<br>Diferença de risco = 8% − 12% = −4 pontos percentuais<br>NNT = 1 ÷ 0,04 = 25</div>
<p>O medicamento reduziu o risco em cerca de um terço (1 − 0,67), e é preciso tratar 25 pessoas para evitar um desfecho. Em um artigo, essas medidas vêm acompanhadas do intervalo de confiança: se o intervalo do RR incluir o 1, o estudo não afasta a ausência de efeito.</p>
</div></details>
""",
"""
<p class="lead">Comparing two groups requires a measure. The most used are the relative risk, the risk difference and the odds ratio, all calculated from the two-by-two table.</p>
<h3>The table</h3>
<table class="data">
<thead><tr><td></td><th scope="col">With the outcome</th><th scope="col">Without the outcome</th><th scope="col">Total</th></tr></thead>
<tbody>
<tr><th scope="row">Exposed</th><td>a</td><td>b</td><td>a + b</td></tr>
<tr><th scope="row">Not exposed</th><td>c</td><td>d</td><td>c + d</td></tr>
</tbody></table>
<h3>The measures</h3>
<ul>
<li><strong>Risk</strong> in the exposed: a ÷ (a + b). In the unexposed: c ÷ (c + d).</li>
<li><strong>Relative risk (RR):</strong> risk in the exposed ÷ risk in the unexposed. RR = 1 means no association; above 1, the exposure is associated with more of the outcome; below 1, with less.</li>
<li><strong>Risk difference:</strong> risk in the exposed − risk in the unexposed. It shows how many more (or fewer) cases per 100 people.</li>
<li><strong>Odds ratio (OR):</strong> (a × d) ÷ (b × c). It is the measure of case-control studies, where the risk is not known. When the outcome is rare, the OR is close to the RR.</li>
<li><strong>Number needed to treat (NNT):</strong> 1 ÷ risk difference, when the intervention reduces risk. It is the number of people who must receive the intervention to prevent one outcome.</li>
</ul>
<h3>Worked example: cohort</h3>
<p>In a fictional cohort, 30 of 200 smokers and 15 of 300 non-smokers developed a disease in 10 years.</p>
<div class="eq">Risk in smokers = 30 ÷ 200 = 15%<br>Risk in non-smokers = 15 ÷ 300 = 5%<br>RR = 15 ÷ 5 = 3.0<br>Risk difference = 15% − 5% = 10 percentage points</div>
{{FIG_RISK}}
<p>Smokers had triple the risk, and 10 more cases per 100 people over 10 years.</p>
<h3>Worked example: case-control</h3>
<p>In a fictional case-control study, 40 of the 60 cases and 30 of the 120 controls had the exposure.</p>
<div class="eq">Cases: a = 40 exposed; c = 20 not exposed<br>Controls: b = 30 exposed; d = 90 not exposed<br>OR = (40 × 90) ÷ (30 × 20) = 3,600 ÷ 600 = 6.0</div>
<p>The odds of exposure were 6 times higher among the cases.</p>
<h3>Exercise</h3>
<p>In a fictional trial, 8 of 100 patients who received the drug and 12 of 100 who received placebo had the outcome. Calculate the RR, the risk difference and the NNT.</p>
<details class="ans"><summary>See the commented answer</summary><div class="ans__body">
<div class="eq">RR = 8% ÷ 12% = 0.67<br>Risk difference = 8% − 12% = −4 percentage points<br>NNT = 1 ÷ 0.04 = 25</div>
<p>The drug reduced the risk by about a third (1 − 0.67), and 25 people must be treated to prevent one outcome. In an article, these measures come with the confidence interval: if the RR interval includes 1, the study does not rule out the absence of an effect.</p>
</div></details>
""")

# ---------------------------------------------------------------------
add("estudo-transversal", "Estudo transversal",
    "Cross-sectional study",
"""
<p class="lead">O estudo transversal tira uma fotografia: mede exposição e desfecho ao mesmo tempo, em uma amostra da população. É rápido e barato, e o melhor desenho para medir prevalência.</p>
<h3>Como funciona</h3>
<p>Define-se a população, sorteia-se uma amostra (veja amostragem) e mede-se, em cada pessoa, a condição de interesse e os fatores que podem se associar a ela. Inquéritos de saúde, como a Pesquisa Nacional de Saúde, são estudos transversais.</p>
<h3>Exemplo resolvido</h3>
<p>Em um estudo fictício com 1.000 estudantes, 150 tinham asma: prevalência de 15%. Entre os 400 que moravam em casas com mofo, 90 tinham asma; entre os 600 que não moravam, 60.</p>
<div class="eq">Prevalência nos expostos = 90 ÷ 400 = 22,5%<br>Prevalência nos não expostos = 60 ÷ 600 = 10%<br>Razão de prevalências = 22,5 ÷ 10 = 2,25</div>
<p>A asma foi mais de duas vezes mais frequente entre os que moravam com mofo.</p>
<h3>Limites</h3>
<ul>
<li><strong>Temporalidade.</strong> Como tudo é medido ao mesmo tempo, não se sabe o que veio primeiro. Quem tem uma doença pode mudar de hábito por causa dela (causalidade reversa).</li>
<li><strong>Casos prevalentes.</strong> O estudo pega quem tem a doença no momento, e isso favorece as doenças de longa duração. Quem morreu ou se curou rápido fica de fora.</li>
<li><strong>Doenças raras.</strong> Com poucos casos na amostra, as estimativas ficam imprecisas.</li>
</ul>
<h3>Para que serve</h3>
<p>Para dimensionar problemas, planejar serviços e levantar hipóteses, que depois outros desenhos podem testar.</p>
<h3>Exercício</h3>
<p>Um inquérito transversal encontrou que pessoas com depressão praticam menos atividade física. É correto concluir que o sedentarismo causa depressão?</p>
<details class="ans"><summary>Ver resposta comentada</summary><div class="ans__body">
<p>Não. O estudo mostra associação, mas não a ordem no tempo. A depressão pode levar ao sedentarismo, e os dois podem ter causas em comum. Para investigar, seria preciso uma coorte ou um ensaio.</p>
</div></details>
""",
"""
<p class="lead">The cross-sectional study takes a photograph: it measures exposure and outcome at the same time, in a sample of the population. It is quick and cheap, and the best design to measure prevalence.</p>
<h3>How it works</h3>
<p>The population is defined, a sample is drawn (see sampling) and, in each person, the condition of interest and the factors that may be associated with it are measured. Health surveys, such as Brazil's National Health Survey, are cross-sectional studies.</p>
<h3>Worked example</h3>
<p>In a fictional study of 1,000 students, 150 had asthma: a prevalence of 15%. Among the 400 who lived in damp, mouldy homes, 90 had asthma; among the 600 who did not, 60.</p>
<div class="eq">Prevalence in the exposed = 90 ÷ 400 = 22.5%<br>Prevalence in the unexposed = 60 ÷ 600 = 10%<br>Prevalence ratio = 22.5 ÷ 10 = 2.25</div>
<p>Asthma was more than twice as frequent among those who lived with mould.</p>
<h3>Limits</h3>
<ul>
<li><strong>Temporality.</strong> Because everything is measured at the same time, we do not know what came first. A person with a disease may change habits because of it (reverse causation).</li>
<li><strong>Prevalent cases.</strong> The study catches those who have the disease at the moment, which favours long-lasting diseases. Those who died or recovered quickly are left out.</li>
<li><strong>Rare diseases.</strong> With few cases in the sample, estimates are imprecise.</li>
</ul>
<h3>What it is for</h3>
<p>To size problems, plan services and generate hypotheses, which other designs can then test.</p>
<h3>Exercise</h3>
<p>A cross-sectional survey found that people with depression do less physical activity. Is it correct to conclude that a sedentary life causes depression?</p>
<details class="ans"><summary>See the commented answer</summary><div class="ans__body">
<p>No. The study shows an association, but not the order in time. Depression may lead to a sedentary life, and both may have common causes. To investigate, we would need a cohort or a trial.</p>
</div></details>
""")

# ---------------------------------------------------------------------
add("estudo-ecologico", "Estudo ecológico",
    "Ecological study",
"""
<p class="lead">No estudo ecológico a unidade de análise é o grupo (cidade, estado, país), não a pessoa. Ele compara taxas ou médias entre grupos, geralmente com dados que já existem.</p>
<h3>Como funciona</h3>
<p>Reúnem-se indicadores de vários grupos, por exemplo a proporção de domicílios com esgoto tratado e a taxa de internação por diarreia em cada município, e verifica-se se os dois variam juntos. Como os dados já estão em bases como o DATASUS e o IBGE, é um desenho rápido e barato. Também serve para comparar o mesmo grupo em tempos diferentes.</p>
<h3>Exemplo</h3>
<p>Em um estudo fictício com 50 municípios, aqueles com maior cobertura de esgoto tratado tinham menores taxas de internação por diarreia em crianças. Isso sugere que o saneamento protege a população, e orienta políticas públicas.</p>
<h3>A falácia ecológica</h3>
<p>O limite principal é concluir sobre indivíduos a partir de dados de grupos. Que os municípios com mais esgoto tenham menos diarreia não prova que as crianças <em>expostas</em> a esgoto são as que adoecem: pode ser que o efeito venha de outros fatores do município, como renda, acesso a serviços e qualidade da água. Dentro de cada município, a relação pode até ser diferente da encontrada entre eles.</p>
<ul>
<li><strong>Não se sabe quem é exposto e quem adoece.</strong> Só se conhecem médias e taxas do grupo.</li>
<li><strong>Confusão em nível de grupo.</strong> Grupos diferem em muitas coisas ao mesmo tempo.</li>
<li><strong>Migração e mudanças no tempo</strong> podem distorcer as comparações.</li>
</ul>
<h3>Quando usar</h3>
<p>Para levantar hipóteses, avaliar políticas aplicadas a grupos inteiros (uma lei, uma campanha) e quando só existem dados agregados. A conclusão deve falar do grupo: "municípios com mais saneamento têm menos internações", e não "pessoas sem saneamento adoecem mais".</p>
<h3>Exercício</h3>
<p>Países com maior consumo de açúcar per capita têm maior prevalência de obesidade. Qual conclusão o estudo permite, e qual ele não permite?</p>
<details class="ans"><summary>Ver resposta comentada</summary><div class="ans__body">
<p>Permite dizer que, entre os países, os dois indicadores variam juntos, e propor uma hipótese. Não permite afirmar que as pessoas que consomem mais açúcar são as que engordam: os países diferem em renda, alimentação e muitos outros fatores.</p>
</div></details>
""",
"""
<p class="lead">In the ecological study the unit of analysis is the group (city, state, country), not the person. It compares rates or averages between groups, usually with data that already exist.</p>
<h3>How it works</h3>
<p>Indicators are gathered for several groups, for example the proportion of households with treated sewage and the hospital admission rate for diarrhoea in each municipality, and we check whether the two vary together. Because the data are already in databases such as DATASUS and IBGE, it is a quick and cheap design. It can also compare the same group at different times.</p>
<h3>Example</h3>
<p>In a fictional study of 50 municipalities, those with higher coverage of treated sewage had lower admission rates for diarrhoea in children. This suggests that sanitation protects the population, and guides public policy.</p>
<h3>The ecological fallacy</h3>
<p>The main limit is drawing conclusions about individuals from group data. That municipalities with more sewerage have less diarrhoea does not prove that children <em>exposed</em> to sewage are the ones who fall ill: the effect may come from other characteristics of the municipality, such as income, access to services and water quality. Within each municipality, the relationship may even differ from the one found between them.</p>
<ul>
<li><strong>We do not know who is exposed and who falls ill.</strong> Only group averages and rates are known.</li>
<li><strong>Confounding at group level.</strong> Groups differ in many things at once.</li>
<li><strong>Migration and changes over time</strong> can distort comparisons.</li>
</ul>
<h3>When to use it</h3>
<p>To generate hypotheses, to evaluate policies applied to whole groups (a law, a campaign) and when only aggregated data exist. The conclusion must speak of the group: "municipalities with more sanitation have fewer admissions", not "people without sanitation fall ill more".</p>
<h3>Exercise</h3>
<p>Countries with higher per capita sugar consumption have higher obesity prevalence. What conclusion does the study allow, and what does it not allow?</p>
<details class="ans"><summary>See the commented answer</summary><div class="ans__body">
<p>It allows saying that, among countries, the two indicators vary together, and proposing a hypothesis. It does not allow stating that the people who consume more sugar are the ones who gain weight: countries differ in income, diet and many other factors.</p>
</div></details>
""")

# ---------------------------------------------------------------------
add("estudo-caso-controle", "Estudo de caso-controle",
    "Case-control study",
"""
<p class="lead">O estudo de caso-controle parte do desfecho. Reúne pessoas que têm a doença (casos) e pessoas que não têm (controles) e pergunta quanto cada grupo se expôs a um fator no passado.</p>
<h3>Como funciona</h3>
<ol class="steps">
<li>Definem-se os casos: quem tem a doença, com critério claro.</li>
<li>Escolhem-se os controles: pessoas sem a doença, que representem a população da qual os casos vieram. Os controles precisam ser pessoas que, se adoecessem, também seriam incluídas como casos.</li>
<li>Pergunta-se, nos dois grupos, sobre as exposições no passado (por entrevista, prontuário ou exame).</li>
<li>Compara-se a frequência de exposição e calcula-se a razão de chances (OR).</li>
</ol>
<h3>Exemplo</h3>
<p>No exemplo da tabela de associação, 40 dos 60 casos e 30 dos 120 controles tinham a exposição: OR = (40 × 90) ÷ (30 × 20) = 6,0. A exposição foi muito mais frequente entre os casos.</p>
<h3>Quando é a melhor escolha</h3>
<ul>
<li>Doenças raras: não é preciso acompanhar milhares de pessoas até que apareçam poucos casos.</li>
<li>Doenças com longo período de latência.</li>
<li>Para testar várias exposições de uma doença ao mesmo tempo, de forma rápida e barata.</li>
</ul>
<h3>Limites e vieses</h3>
<ul>
<li><strong>Viés de seleção.</strong> Se os controles não representarem a população de onde saíram os casos, a comparação é injusta.</li>
<li><strong>Viés de memória.</strong> Quem está doente costuma lembrar mais das exposições passadas do que quem está bem.</li>
<li><strong>Não mede incidência nem risco.</strong> Como os grupos são escolhidos pelo desfecho, só se calcula a razão de chances.</li>
<li><strong>Temporalidade.</strong> É preciso garantir que a exposição veio antes da doença.</li>
</ul>
<h3>Exercício</h3>
<p>Para estudar uma doença rara, um grupo recruta os casos em um hospital de referência e os controles entre os voluntários de uma academia de ginástica. Qual é o problema?</p>
<details class="ans"><summary>Ver resposta comentada</summary><div class="ans__body">
<p>Os controles não representam a população de onde vieram os casos. Voluntários de academia são em geral mais saudáveis e mais ativos, e isso cria viés de seleção, especialmente se a exposição estudada for atividade física ou hábitos de vida.</p>
</div></details>
""",
"""
<p class="lead">The case-control study starts from the outcome. It gathers people who have the disease (cases) and people who do not (controls) and asks how much each group was exposed to a factor in the past.</p>
<h3>How it works</h3>
<ol class="steps">
<li>The cases are defined: those with the disease, by a clear criterion.</li>
<li>The controls are chosen: people without the disease who represent the population the cases came from. Controls must be people who, had they fallen ill, would also have been included as cases.</li>
<li>Both groups are asked about past exposures (by interview, medical record or test).</li>
<li>The frequency of exposure is compared and the odds ratio (OR) is calculated.</li>
</ol>
<h3>Example</h3>
<p>In the association table example, 40 of the 60 cases and 30 of the 120 controls had the exposure: OR = (40 × 90) ÷ (30 × 20) = 6.0. The exposure was much more frequent among the cases.</p>
<h3>When it is the best choice</h3>
<ul>
<li>Rare diseases: there is no need to follow thousands of people until a few cases appear.</li>
<li>Diseases with a long latency period.</li>
<li>To test several exposures for one disease at the same time, quickly and cheaply.</li>
</ul>
<h3>Limits and biases</h3>
<ul>
<li><strong>Selection bias.</strong> If the controls do not represent the population the cases came from, the comparison is unfair.</li>
<li><strong>Recall bias.</strong> People who are ill tend to remember past exposures better than people who are well.</li>
<li><strong>It does not measure incidence or risk.</strong> Because the groups are chosen by outcome, only the odds ratio can be calculated.</li>
<li><strong>Temporality.</strong> We must make sure the exposure came before the disease.</li>
</ul>
<h3>Exercise</h3>
<p>To study a rare disease, a team recruits the cases at a referral hospital and the controls among volunteers at a gym. What is the problem?</p>
<details class="ans"><summary>See the commented answer</summary><div class="ans__body">
<p>The controls do not represent the population the cases came from. Gym volunteers are usually healthier and more active, and this creates selection bias, especially if the exposure studied is physical activity or lifestyle.</p>
</div></details>
""")

# ---------------------------------------------------------------------
add("estudo-coorte", "Estudo de coorte",
    "Cohort study",
"""
<p class="lead">O estudo de coorte parte da exposição. Acompanha, ao longo do tempo, pessoas expostas e não expostas a um fator e compara quantas desenvolvem o desfecho.</p>
<h3>Como funciona</h3>
<p>Reúne-se um grupo de pessoas sem a doença, classifica-se cada uma quanto à exposição e acompanha-se todas até o fim do estudo. Ao final, calcula-se a incidência em cada grupo e o risco relativo. Na coorte <strong>prospectiva</strong>, o acompanhamento acontece daqui para a frente. Na <strong>retrospectiva</strong>, usa-se um registro do passado (por exemplo, prontuários de trabalhadores expostos a uma substância) e acompanha-se até hoje. Um exemplo clássico é o estudo de Framingham, que acompanha moradores de uma cidade dos Estados Unidos desde 1948 e ajudou a identificar os fatores de risco cardiovascular.</p>
<h3>Exemplo</h3>
<p>No exemplo da tabela de associação, 30 de 200 fumantes e 15 de 300 não fumantes adoeceram em 10 anos: riscos de 15% e 5%, RR = 3,0.</p>
<h3>Vantagens</h3>
<ul>
<li>A exposição é medida antes do desfecho, o que resolve a temporalidade.</li>
<li>Calcula incidência e risco diretamente.</li>
<li>Estuda vários desfechos para uma mesma exposição.</li>
<li>Bom para exposições raras (por exemplo, uma exposição ocupacional).</li>
</ul>
<h3>Limites</h3>
<ul>
<li><strong>Perdas de seguimento.</strong> Se quem sai do estudo for diferente de quem fica, a comparação fica enviesada.</li>
<li><strong>Tempo e custo.</strong> Doenças raras ou de longa latência exigem coortes grandes e longas.</li>
<li><strong>Confusão.</strong> Expostos e não expostos podem diferir em outros fatores, e a randomização não está presente para igualá-los.</li>
</ul>
<h3>Exercício</h3>
<p>Em uma coorte de 10 anos, 20% dos participantes abandonaram o estudo, e os que abandonaram eram em maior parte pessoas de baixa renda, com maior risco de adoecer. Que efeito isso pode ter no resultado?</p>
<details class="ans"><summary>Ver resposta comentada</summary><div class="ans__body">
<p>A perda diferencial leva a um viés de seleção: os que ficam são os mais saudáveis, e a incidência observada pode ficar abaixo da real. Se a perda for maior em um dos grupos de exposição, a comparação entre eles também fica distorcida. Por isso os estudos descrevem o percentual de perdas e comparam quem ficou com quem saiu.</p>
</div></details>
""",
"""
<p class="lead">The cohort study starts from the exposure. It follows, over time, people exposed and not exposed to a factor and compares how many develop the outcome.</p>
<h3>How it works</h3>
<p>A group of people without the disease is gathered, each is classified by exposure, and all are followed until the end of the study. At the end, the incidence in each group and the relative risk are calculated. In a <strong>prospective</strong> cohort, follow-up happens from now on. In a <strong>retrospective</strong> one, a record from the past is used (for example, medical files of workers exposed to a substance) and follow-up runs up to today. A classic example is the Framingham study, which has followed residents of a US town since 1948 and helped identify the cardiovascular risk factors.</p>
<h3>Example</h3>
<p>In the association table example, 30 of 200 smokers and 15 of 300 non-smokers fell ill in 10 years: risks of 15% and 5%, RR = 3.0.</p>
<h3>Advantages</h3>
<ul>
<li>The exposure is measured before the outcome, which solves temporality.</li>
<li>It calculates incidence and risk directly.</li>
<li>It studies several outcomes for one exposure.</li>
<li>Good for rare exposures (for example, an occupational exposure).</li>
</ul>
<h3>Limits</h3>
<ul>
<li><strong>Loss to follow-up.</strong> If those who leave the study differ from those who stay, the comparison is biased.</li>
<li><strong>Time and cost.</strong> Rare diseases or those with long latency require large, long cohorts.</li>
<li><strong>Confounding.</strong> The exposed and unexposed may differ in other factors, and there is no randomisation to equalise them.</li>
</ul>
<h3>Exercise</h3>
<p>In a 10-year cohort, 20% of participants dropped out, and those who dropped out were mostly low-income people, with a higher risk of illness. What effect can this have on the result?</p>
<details class="ans"><summary>See the commented answer</summary><div class="ans__body">
<p>Differential loss leads to selection bias: those who remain are the healthiest, and the observed incidence may be lower than the real one. If the loss is greater in one of the exposure groups, the comparison between them is also distorted. That is why studies report the percentage lost and compare those who stayed with those who left.</p>
</div></details>
""")

# ---------------------------------------------------------------------
add("ensaio-clinico", "Ensaio clínico randomizado",
    "Randomised clinical trial",
"""
<p class="lead">No ensaio clínico randomizado o pesquisador sorteia quem recebe a intervenção e quem recebe o comparador. É o desenho mais forte para saber se uma intervenção funciona.</p>
<h3>Por que sortear</h3>
<p>Na randomização, cada participante tem a mesma chance de ir para cada grupo. Com grupos grandes, isso tende a equilibrar fatores conhecidos e desconhecidos que poderiam confundir o resultado: idade, gravidade, estilo de vida. Se os grupos são parecidos no início e a única diferença é a intervenção, a diferença no desfecho pode ser atribuída a ela (ou ao acaso, que a estatística avalia).</p>
<h3>Elementos importantes</h3>
<ul>
<li><strong>Grupo comparador:</strong> placebo ou o tratamento já usado.</li>
<li><strong>Ocultação da alocação:</strong> quem recruta os participantes não pode saber para qual grupo o próximo vai, para não escolher quem entra em cada um.</li>
<li><strong>Cegamento:</strong> participantes e avaliadores não sabem quem recebeu o quê, para evitar viés de avaliação e de expectativa.</li>
<li><strong>Análise por intenção de tratar:</strong> analisam-se as pessoas nos grupos para os quais foram sorteadas, mesmo que não tenham seguido o tratamento, para preservar o equilíbrio da randomização.</li>
<li><strong>Desfecho definido antes</strong> e tamanho de amostra calculado para detectar a diferença esperada.</li>
</ul>
<h3>Fases dos ensaios com medicamentos</h3>
<p>Fase I: segurança e dose, em poucas pessoas. Fase II: eficácia inicial e segurança. Fase III: comparação com o tratamento padrão ou placebo, em muitas pessoas (é a fase que costuma embasar o registro). Fase IV: acompanhamento depois da aprovação, em uso real.</p>
<h3>Ética</h3>
<p>Só é ético sortear quando existe dúvida real sobre qual intervenção é melhor. O estudo precisa de aprovação de um comitê de ética em pesquisa (no Brasil, o sistema CEP/Conep), de consentimento livre e esclarecido e de monitoramento da segurança.</p>
<h3>Limites</h3>
<ul>
<li>Custo e duração.</li>
<li>Participantes selecionados, que podem não representar os pacientes reais (validade externa).</li>
<li>Não serve para exposições nocivas (não se sorteia pessoas para fumar).</li>
</ul>
<h3>Exercício</h3>
<p>Um ensaio comparou um medicamento com placebo, mas os médicos sabiam quem recebia o quê e avaliaram os sintomas dos pacientes. Qual risco existe?</p>
<details class="ans"><summary>Ver resposta comentada</summary><div class="ans__body">
<p>Viés de avaliação: sabendo quem tomou o medicamento, o médico pode, sem perceber, interpretar os sintomas de forma mais favorável a ele. O cegamento de quem avalia evita isso, principalmente quando o desfecho é subjetivo (dor, humor).</p>
</div></details>
""",
"""
<p class="lead">In the randomised clinical trial, the researcher randomly assigns who receives the intervention and who receives the comparator. It is the strongest design to find out whether an intervention works.</p>
<h3>Why randomise</h3>
<p>With randomisation, each participant has the same chance of going to each group. With large groups, this tends to balance known and unknown factors that could confound the result: age, severity, lifestyle. If the groups are similar at the start and the only difference is the intervention, the difference in outcome can be attributed to it (or to chance, which statistics evaluates).</p>
<h3>Important elements</h3>
<ul>
<li><strong>Comparator group:</strong> placebo or the treatment already in use.</li>
<li><strong>Allocation concealment:</strong> whoever recruits the participants must not know which group the next one will go to, so they cannot choose who enters each group.</li>
<li><strong>Blinding:</strong> participants and assessors do not know who received what, to avoid assessment and expectation bias.</li>
<li><strong>Intention-to-treat analysis:</strong> people are analysed in the groups they were randomised to, even if they did not follow the treatment, to preserve the balance of randomisation.</li>
<li><strong>Outcome defined in advance</strong> and sample size calculated to detect the expected difference.</li>
</ul>
<h3>Phases of drug trials</h3>
<p>Phase I: safety and dose, in few people. Phase II: initial efficacy and safety. Phase III: comparison with the standard treatment or placebo, in many people (the phase that usually supports registration). Phase IV: follow-up after approval, in real use.</p>
<h3>Ethics</h3>
<p>Randomising is ethical only when there is real doubt about which intervention is better. The study needs approval from a research ethics committee (in Brazil, the CEP/Conep system), informed consent and safety monitoring.</p>
<h3>Limits</h3>
<ul>
<li>Cost and duration.</li>
<li>Selected participants, who may not represent real patients (external validity).</li>
<li>Not suitable for harmful exposures (people are not randomised to smoke).</li>
</ul>
<h3>Exercise</h3>
<p>A trial compared a drug with placebo, but the doctors knew who received what and assessed the patients' symptoms. What is the risk?</p>
<details class="ans"><summary>See the commented answer</summary><div class="ans__body">
<p>Assessment bias: knowing who took the drug, the doctor may, without realising, interpret symptoms more favourably for it. Blinding the assessor avoids this, especially when the outcome is subjective (pain, mood).</p>
</div></details>
""")

# ---------------------------------------------------------------------
add("vieses-confusao", "Vieses, confusão e causalidade",
    "Bias, confounding and causality",
"""
<p class="lead">Uma associação pode ser acaso, viés, confusão ou causa. Ler um estudo é perguntar, nessa ordem, o que mais poderia explicar o resultado.</p>
<h3>Acaso</h3>
<p>Em amostras pequenas, diferenças aparecem por sorte. O intervalo de confiança e o valor-p avaliam o papel do acaso (veja a parte de Bioestatística). Eles não dizem nada sobre viés ou confusão.</p>
<h3>Viés</h3>
<p>Viés é um erro sistemático no desenho ou na condução do estudo que empurra o resultado em uma direção. Aumentar a amostra não o corrige.</p>
<ul>
<li><strong>Viés de seleção:</strong> os participantes escolhidos ou que ficam no estudo não representam a população (controles inadequados, perdas de seguimento, só pacientes de um hospital de referência).</li>
<li><strong>Viés de informação:</strong> erros na medida da exposição ou do desfecho. Inclui o viés de memória, o de avaliação (quem sabe a exposição avalia o desfecho de forma diferente) e o erro de instrumentos.</li>
</ul>
<h3>Confusão</h3>
<p>Confusão ocorre quando um terceiro fator se associa à exposição e ao desfecho e cria, ou esconde, uma associação. Um fator de confusão (1) está associado à exposição, (2) é causa do desfecho e (3) não está no caminho entre exposição e desfecho.</p>
<p>Um exemplo clássico: o consumo de café parece associado ao câncer de pulmão, mas fumantes tomam mais café e o fumo causa o câncer. O mesmo mecanismo explica o exemplo do sorvete e do tubarão: nos meses quentes, vende-se mais sorvete e há mais gente no mar, e por isso mais ataques de tubarão. O calor é o fator de confusão.</p>
<h3>Exemplo resolvido (dados fictícios)</h3>
<table class="data">
<thead><tr><th scope="col">Grupo</th><th scope="col">Bebe café: casos ÷ pessoas</th><th scope="col">Não bebe café: casos ÷ pessoas</th><th scope="col">RR</th></tr></thead>
<tbody>
<tr><th scope="row">Todos</th><td>84 ÷ 1.000 = 8,4%</td><td>36 ÷ 1.000 = 3,6%</td><td>2,33</td></tr>
<tr><th scope="row">Fumantes</th><td>80 ÷ 800 = 10%</td><td>20 ÷ 200 = 10%</td><td>1,0</td></tr>
<tr><th scope="row">Não fumantes</th><td>4 ÷ 200 = 2%</td><td>16 ÷ 800 = 2%</td><td>1,0</td></tr>
</tbody></table>
<p>No grupo todo, o café parece mais que dobrar o risco. Separando fumantes e não fumantes (estratificação), o risco é igual nos dois grupos de café: a associação vinha do fumo.</p>
<h3>Como lidar com a confusão</h3>
<ul>
<li><strong>No desenho:</strong> randomização (a mais completa, porque também equilibra o que não se mediu), restrição (incluir só não fumantes) e pareamento.</li>
<li><strong>Na análise:</strong> estratificação e ajuste estatístico (regressão multivariada). Só se ajusta o que foi medido.</li>
</ul>
<h3>Quando a associação é causal?</h3>
<p>Não há um teste único. Os critérios propostos por Austin Bradford Hill ajudam a pesar a evidência: a causa vem antes do efeito (temporalidade, o único indispensável), a associação é forte, consistente em vários estudos, tem gradiente dose-resposta, é plausível do ponto de vista biológico, coerente com o que se sabe, há evidência experimental e analogia com outras causas conhecidas, e a exposição se relaciona a um desfecho específico. Nenhum critério sozinho prova causalidade.</p>
<h3>Exercício</h3>
<p>Um estudo observacional mostra que pessoas que tomam vitamina D têm menos infartos. Cite um possível fator de confusão e uma forma de investigar melhor.</p>
<details class="ans"><summary>Ver resposta comentada</summary><div class="ans__body">
<p>Quem toma suplementos costuma ter mais renda, melhor alimentação e se cuidar mais, e isso por si só reduz o risco de infarto. Para separar os efeitos, é possível ajustar por esses fatores na análise, mas o que não foi medido continua confundindo. O desenho mais convincente seria um ensaio randomizado.</p>
</div></details>
""",
"""
<p class="lead">An association may be chance, bias, confounding or cause. Reading a study means asking, in this order, what else could explain the result.</p>
<h3>Chance</h3>
<p>In small samples, differences appear by luck. The confidence interval and the p-value evaluate the role of chance (see the Biostatistics part). They say nothing about bias or confounding.</p>
<h3>Bias</h3>
<p>Bias is a systematic error in the design or conduct of the study that pushes the result in one direction. Increasing the sample does not fix it.</p>
<ul>
<li><strong>Selection bias:</strong> the participants chosen, or who remain in the study, do not represent the population (inadequate controls, loss to follow-up, only patients from a referral hospital).</li>
<li><strong>Information bias:</strong> errors in measuring exposure or outcome. It includes recall bias, assessment bias (those who know the exposure assess the outcome differently) and instrument error.</li>
</ul>
<h3>Confounding</h3>
<p>Confounding occurs when a third factor is associated with the exposure and the outcome and creates, or hides, an association. A confounder (1) is associated with the exposure, (2) is a cause of the outcome and (3) is not on the path between exposure and outcome.</p>
<p>A classic example: coffee consumption seems associated with lung cancer, but smokers drink more coffee and smoking causes cancer. The same mechanism explains the ice cream and shark example: in hot months more ice cream is sold and more people are in the sea, and so there are more shark attacks. Heat is the confounder.</p>
<h3>Worked example (fictional data)</h3>
<table class="data">
<thead><tr><th scope="col">Group</th><th scope="col">Drinks coffee: cases ÷ people</th><th scope="col">Does not drink coffee: cases ÷ people</th><th scope="col">RR</th></tr></thead>
<tbody>
<tr><th scope="row">Everyone</th><td>84 ÷ 1,000 = 8.4%</td><td>36 ÷ 1,000 = 3.6%</td><td>2.33</td></tr>
<tr><th scope="row">Smokers</th><td>80 ÷ 800 = 10%</td><td>20 ÷ 200 = 10%</td><td>1.0</td></tr>
<tr><th scope="row">Non-smokers</th><td>4 ÷ 200 = 2%</td><td>16 ÷ 800 = 2%</td><td>1.0</td></tr>
</tbody></table>
<p>In the whole group, coffee seems to more than double the risk. Separating smokers and non-smokers (stratification), the risk is the same in both coffee groups: the association came from smoking.</p>
<h3>How to deal with confounding</h3>
<ul>
<li><strong>In the design:</strong> randomisation (the most complete, because it also balances what was not measured), restriction (include only non-smokers) and matching.</li>
<li><strong>In the analysis:</strong> stratification and statistical adjustment (multivariable regression). Only what was measured can be adjusted for.</li>
</ul>
<h3>When is an association causal?</h3>
<p>There is no single test. The criteria proposed by Austin Bradford Hill help weigh the evidence: the cause comes before the effect (temporality, the only indispensable one), the association is strong, consistent across studies, has a dose-response gradient, is biologically plausible, is coherent with what is known, there is experimental evidence and analogy with other known causes, and the exposure relates to a specific outcome. No single criterion proves causality.</p>
<h3>Exercise</h3>
<p>An observational study shows that people who take vitamin D have fewer heart attacks. Name a possible confounder and a way to investigate further.</p>
<details class="ans"><summary>See the commented answer</summary><div class="ans__body">
<p>People who take supplements tend to have higher income, a better diet and take more care of themselves, and this alone reduces the risk of heart attack. To separate the effects, we can adjust for these factors in the analysis, but whatever was not measured still confounds. The most convincing design would be a randomised trial.</p>
</div></details>
""")
