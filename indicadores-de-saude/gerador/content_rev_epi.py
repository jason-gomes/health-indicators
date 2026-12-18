# Revisão da Parte 1 com base nos slides do professor (Aulas 1 a 4 e transição demográfica).
# Texto reescrito com palavras próprias; números conferidos em código.

REV_EPI = {}

def rev(id_, title_pt, title_en, pt, en):
    REV_EPI[id_] = dict(title=(title_pt, title_en), pt=pt, en=en)

# 1 ------------------------------------------------------------------
rev("introducao", "Introdução e história da epidemiologia",
    "Introduction and history of epidemiology",
"""
<p class="lead">Epidemiologia estuda como os problemas de saúde se distribuem nas populações e por que se distribuem assim. É um trabalho de investigação: quem adoece, onde, quando, e o que explica isso.</p>
<h3>O que a palavra quer dizer</h3>
<p>Vem do grego: <em>epi</em> (sobre), <em>demos</em> (povo) e <em>logos</em> (estudo). Estudo do que acontece sobre o povo. Ela reúne conhecimentos das ciências biológicas, das ciências sociais e da estatística.</p>
<h3>Uma ideia de partida: nada disso é por acaso</h3>
<p>A epidemiologia parte de uma premissa: os problemas de saúde não se distribuem ao acaso entre as pessoas. Se alguns grupos adoecem mais que outros, há fatores que explicam essa diferença, e eles podem ser identificados. É isso que faz do epidemiologista uma espécie de detetive da saúde.</p>
<h3>Para que serve</h3>
<ul>
<li>Descrever e analisar as condições de saúde de uma população.</li>
<li>Investigar os fatores que determinam essas condições.</li>
<li>Avaliar o impacto de ações que buscam mudar a situação de saúde.</li>
<li>Avaliar políticas, programas, práticas e procedimentos.</li>
</ul>
<p>Nos serviços de saúde, isso aparece como vigilância, análise da situação de saúde, resposta rápida a epidemias, planejamento e alocação de recursos, monitoramento do sistema e avaliação de serviços.</p>
<h3>Um percurso histórico</h3>
<ul>
<li><strong>Grécia antiga.</strong> Duas tradições convivem: a medicina que cura o indivíduo (Asclépio e sua filha Panaceia) e a que previne e cuida da saúde coletiva (Higeia, de onde vem a palavra <em>higiene</em>).</li>
<li><strong>Hipócrates (cerca de 460 a 377 a.C.).</strong> Defendeu uma explicação natural para as doenças, valorizou a observação e relacionou saúde a ambiente, águas e lugares. Sua noção de <em>miasma</em> atribuía doenças a emanações de lugares insalubres. Hoje sabemos que estava errada quanto à causa, mas acertou ao olhar para o ambiente.</li>
<li><strong>John Graunt (século XVII).</strong> Tabulou os óbitos de Londres por sexo, região e causa, e mostrou que contar eventos de saúde revela padrões. É lembrado como pioneiro da demografia e das estatísticas vitais.</li>
<li><strong>Pierre Louis (século XIX).</strong> Médico francês que levou a contagem e a comparação para a prática clínica, ao estudar a evolução da pneumonia com e sem sangrias.</li>
<li><strong>Revolução Industrial.</strong> O êxodo rural encheu as cidades de gente em moradias e saneamento precários, e as epidemias cresceram. Em 1850 foi fundada em Londres uma sociedade de epidemiologia.</li>
<li><strong>John Snow (1813 a 1858).</strong> Investigou as epidemias de cólera de Londres entre 1849 e 1854 e defendeu, contra a ideia dominante de que a doença vinha pelo ar, que ela se transmitia pela água contaminada.</li>
</ul>
<h3>Exemplo resolvido: Snow e a bomba da Broad Street</h3>
<p>Em 1854, a cólera atingiu um bairro de Londres em poucos dias. Snow levantou onde os doentes moravam e marcou os casos em um mapa. Listou as bombas de água da região e viu que a maioria das mortes ocorria perto da bomba da rua Broad. Investigou os casos fora do padrão. Uma mulher que morava longe, por exemplo, mandava buscar água daquela bomba todos os dias porque preferia seu gosto. A bomba ficava muito perto de um esgoto a céu aberto, de onde a contaminação podia vazar. Quando a manivela foi retirada, o surto cessou.</p>
<p>A sequência é um modelo de raciocínio: observar o problema, formular uma hipótese, comprová-la e, a partir daí, propor uma medida de controle.</p>
<h3>O raciocínio epidemiológico</h3>
<ol class="steps">
<li><strong>Observar</strong> o problema: descrever quem, onde e quando (epidemiologia descritiva).</li>
<li><strong>Explicar</strong> por meio de hipóteses sobre as causas.</li>
<li><strong>Comprovar</strong> a hipótese, com estudos desenhados para testar se há associação causal (epidemiologia analítica).</li>
</ol>
<h3>Outro exemplo: câncer de pulmão</h3>
<p>Entre 1922 e 1947, as mortes por câncer de pulmão aumentaram muito na Inglaterra e no País de Gales. O epidemiologista Richard Doll e o estatístico Bradford Hill investigaram. A primeira hipótese foi a poluição do ar causada pelo aumento dos carros. Ela perdeu força quando viram que guardas de trânsito, muito expostos à fumaça, não tinham mais câncer de pulmão que outros trabalhadores. A nova hipótese, o tabagismo, já que a maioria dos homens adultos fumava, foi testada comparando pacientes de hospitais de Londres, e a quantidade de cigarros por dia mostrou a associação mais forte.</p>
<h3>Epidemiologia no Brasil</h3>
<ul>
<li><strong>Adolfo Lutz (1855 a 1940)</strong> e <strong>Emílio Ribas (1862 a 1925)</strong> trabalharam no controle da febre amarela e de outras endemias em São Paulo.</li>
<li><strong>Oswaldo Cruz (1872 a 1917)</strong>, sanitarista, fundou o instituto de Manguinhos, hoje Fundação Oswaldo Cruz, e liderou ações contra a febre amarela, a peste e a varíola.</li>
<li><strong>Carlos Chagas (1879 a 1934)</strong> descreveu em 1909 o <em>Trypanosoma cruzi</em> e a doença que leva seu nome.</li>
<li><strong>Elza Berquó</strong>, estatística e demógrafa, é referência nos estudos de fecundidade.</li>
<li><strong>Cesar Victora</strong>, médico e epidemiologista da Universidade Federal de Pelotas, conduz a coorte de nascimentos de Pelotas e participou do estudo que originou as curvas de crescimento infantil da OMS.</li>
</ul>
<h3>Exercício 1</h3>
<p>Em uma escola, 30 crianças tiveram diarreia na mesma semana. Que perguntas sobre pessoa, lugar e tempo você faria antes de qualquer teste de laboratório?</p>
<details class="ans"><summary>Ver resposta comentada</summary><div class="ans__body">
<p><strong>Pessoa:</strong> idade, série, sexo, quem comeu o quê, quem tem doenças de base. <strong>Lugar:</strong> sala de aula, refeitório, bebedouro, casa e bairro das crianças. <strong>Tempo:</strong> data e hora do início dos sintomas de cada criança, o que mostra se houve uma fonte comum e única ou uma transmissão que se espalhou aos poucos.</p>
<p>Só depois dessa descrição aparecem as hipóteses que valem a pena testar.</p>
</div></details>
<h3>Exercício 2</h3>
<p>Por que comparar guardas de trânsito com outros trabalhadores ajudou Doll e Hill a descartar a hipótese da poluição dos carros?</p>
<details class="ans"><summary>Ver resposta comentada</summary><div class="ans__body">
<p>Se a fumaça dos carros fosse a causa, os guardas, muito mais expostos, deveriam ter mais câncer de pulmão que os demais. Não tinham. Uma boa comparação é o que permite derrubar uma hipótese, e isso abre espaço para a próxima.</p>
</div></details>
<p class="note"><strong>Cuidado.</strong> Epidemiologia não é só estudo de epidemias. Ela trata de doenças crônicas, de lesões, de saúde mental e de qualquer problema de saúde que acontece em grupos de pessoas.</p>
""",
"""
<p class="lead">Epidemiology studies how health problems are distributed in populations and why they are distributed that way. It is investigative work: who falls ill, where, when, and what explains it.</p>
<h3>What the word means</h3>
<p>It comes from Greek: <em>epi</em> (upon), <em>demos</em> (people) and <em>logos</em> (study). The study of what happens upon the people. It brings together knowledge from the biological sciences, the social sciences and statistics.</p>
<h3>A starting idea: none of this is by chance</h3>
<p>Epidemiology starts from a premise: health problems are not distributed randomly among people. If some groups fall ill more than others, there are factors that explain the difference, and they can be identified. That is what makes the epidemiologist a kind of health detective.</p>
<h3>What it is for</h3>
<ul>
<li>Describing and analysing the health conditions of a population.</li>
<li>Investigating the factors that determine those conditions.</li>
<li>Evaluating the impact of actions that aim to change the health situation.</li>
<li>Evaluating policies, programmes, practices and procedures.</li>
</ul>
<p>In health services, this shows up as surveillance, analysis of the health situation, rapid response to epidemics, planning and allocation of resources, monitoring of the system and evaluation of services.</p>
<h3>A historical path</h3>
<ul>
<li><strong>Ancient Greece.</strong> Two traditions coexist: the medicine that cures the individual (Asclepius and his daughter Panacea) and the one that prevents and looks after collective health (Hygieia, from whom the word <em>hygiene</em> comes).</li>
<li><strong>Hippocrates (c. 460 to 377 BC).</strong> He argued for a natural explanation of disease, valued observation and linked health to environment, waters and places. His notion of <em>miasma</em> attributed disease to emanations from unhealthy places. We now know he was wrong about the cause, but right to look at the environment.</li>
<li><strong>John Graunt (17th century).</strong> He tabulated the deaths of London by sex, region and cause, and showed that counting health events reveals patterns. He is remembered as a pioneer of demography and vital statistics.</li>
<li><strong>Pierre Louis (19th century).</strong> A French physician who brought counting and comparison into clinical practice, studying the course of pneumonia with and without bloodletting.</li>
<li><strong>The Industrial Revolution.</strong> Rural exodus filled cities with people living in poor housing and sanitation, and epidemics grew. In 1850 an epidemiological society was founded in London.</li>
<li><strong>John Snow (1813 to 1858).</strong> He investigated the cholera epidemics in London between 1849 and 1854 and argued, against the prevailing idea that the disease came through the air, that it was transmitted by contaminated water.</li>
</ul>
<h3>Worked example: Snow and the Broad Street pump</h3>
<p>In 1854, cholera struck a London neighbourhood within a few days. Snow found out where the sick lived and marked the cases on a map. He listed the water pumps in the area and saw that most deaths occurred near the Broad Street pump. He investigated the cases that did not fit. One woman who lived far away, for example, had water brought from that pump every day because she preferred its taste. The pump stood very close to an open sewer, from which contamination could leak. When the handle was removed, the outbreak stopped.</p>
<p>The sequence is a model of reasoning: observe the problem, formulate a hypothesis, prove it and, from there, propose a control measure.</p>
<h3>Epidemiological reasoning</h3>
<ol class="steps">
<li><strong>Observe</strong> the problem: describe who, where and when (descriptive epidemiology).</li>
<li><strong>Explain</strong> through hypotheses about the causes.</li>
<li><strong>Prove</strong> the hypothesis, with studies designed to test whether there is a causal association (analytical epidemiology).</li>
</ol>
<h3>Another example: lung cancer</h3>
<p>Between 1922 and 1947, deaths from lung cancer rose sharply in England and Wales. The epidemiologist Richard Doll and the statistician Bradford Hill investigated. The first hypothesis was air pollution from the growing number of cars. It lost strength when they saw that traffic police, heavily exposed to exhaust, had no more lung cancer than other workers. The new hypothesis, smoking, since most adult men smoked, was tested by comparing patients from London hospitals, and the number of cigarettes per day showed the strongest association.</p>
<h3>Epidemiology in Brazil</h3>
<ul>
<li><strong>Adolfo Lutz (1855 to 1940)</strong> and <strong>Emílio Ribas (1862 to 1925)</strong> worked on controlling yellow fever and other endemic diseases in São Paulo.</li>
<li><strong>Oswaldo Cruz (1872 to 1917)</strong>, a sanitarian, founded the Manguinhos institute, today the Oswaldo Cruz Foundation (Fiocruz), and led actions against yellow fever, plague and smallpox.</li>
<li><strong>Carlos Chagas (1879 to 1934)</strong> described <em>Trypanosoma cruzi</em> and the disease that bears his name in 1909.</li>
<li><strong>Elza Berquó</strong>, a statistician and demographer, is a reference in fertility studies.</li>
<li><strong>Cesar Victora</strong>, a physician and epidemiologist at the Federal University of Pelotas, leads the Pelotas birth cohort and took part in the study that gave rise to the WHO child growth curves.</li>
</ul>
<h3>Exercise 1</h3>
<p>In a school, 30 children had diarrhoea in the same week. What questions about person, place and time would you ask before any laboratory test?</p>
<details class="ans"><summary>See the commented answer</summary><div class="ans__body">
<p><strong>Person:</strong> age, grade, sex, who ate what, who has underlying conditions. <strong>Place:</strong> classroom, canteen, water fountain, the children's homes and neighbourhoods. <strong>Time:</strong> date and hour when each child's symptoms began, which shows whether there was a single common source or a transmission that spread gradually.</p>
<p>Only after this description do the hypotheses worth testing appear.</p>
</div></details>
<h3>Exercise 2</h3>
<p>Why did comparing traffic police with other workers help Doll and Hill discard the car pollution hypothesis?</p>
<details class="ans"><summary>See the commented answer</summary><div class="ans__body">
<p>If car exhaust were the cause, the police, far more exposed, should have had more lung cancer than the others. They did not. A good comparison is what allows a hypothesis to be knocked down, and that opens space for the next one.</p>
</div></details>
<p class="note"><strong>Watch out.</strong> Epidemiology is not only the study of epidemics. It deals with chronic diseases, injuries, mental health and any health problem that happens in groups of people.</p>
""")

# 3 ------------------------------------------------------------------
rev("descritiva", "Epidemiologia descritiva: pessoa, lugar e tempo",
    "Descriptive epidemiology: person, place and time",
"""
<p class="lead">A epidemiologia descritiva mostra como um problema de saúde se distribui em função de pessoa, lugar e tempo. Ela dá o perfil do problema, ajuda a planejar ações e levanta hipóteses, que depois precisam ser testadas em estudos analíticos.</p>
<h3>Que perguntas ela responde</h3>
<ul>
<li>Onde, quando e com quem acontece?</li>
<li>Há grupos mais vulneráveis?</li>
<li>O número de casos sobe em alguma época do ano?</li>
<li>Há lugares com mais casos? Que faixa etária é mais atingida?</li>
<li>Pertencer a uma classe social muda o risco?</li>
</ul>
<h3>Pessoa</h3>
<ul>
<li><strong>Características sociodemográficas:</strong> idade, sexo, raça ou cor, estado civil, escolaridade, renda, ocupação, religião, local de nascimento.</li>
<li><strong>Estilo de vida e condições de saúde:</strong> tabagismo, consumo de álcool, alimentação, atividade física.</li>
<li><strong>Variáveis clínicas:</strong> presença de outras doenças, cirurgias, uso de medicamentos.</li>
</ul>
<h3>Lugar</h3>
<p>A pergunta é "onde as taxas de doença são maiores ou menores?". O lugar pode ser definido de várias formas: geográfico (ambiente natural, como clima, solo, fauna; ou artificial, como represas e obras), político-administrativo (país, estado, município, bairro), urbano ou rural, e espaços restritos como escolas, hospitais e quartéis.</p>
<h3>Tempo</h3>
<ul>
<li><strong>Variação cíclica:</strong> um padrão que se repete de intervalo em intervalo.</li>
<li><strong>Variação sazonal:</strong> máximos e mínimos sempre no mesmo período do ano.</li>
<li><strong>Variação atípica:</strong> sem padrão previsível, por exemplo depois de catástrofes ou da ingestão de alimento estragado.</li>
<li><strong>Tendência secular:</strong> como o problema se comporta ao longo de muitos anos. Serve, por exemplo, para avaliar o efeito de uma vacina ou de uma política.</li>
</ul>
<p><strong>Endemia</strong> é o nível habitual de casos de uma doença em um lugar. Costuma-se representá-lo por uma faixa, a <em>faixa endêmica</em>, entre a média histórica menos 2 desvios padrão e a média mais 2 desvios padrão. <strong>Surto</strong> é um aumento de casos restrito a um espaço muito delimitado, como uma escola ou um prédio. <strong>Epidemia</strong> é um número de casos claramente acima do esperado, depois de descartadas a sazonalidade e as flutuações cíclicas. <strong>Pandemia</strong> é uma epidemia de grandes proporções, que atinge extensas áreas e, em geral, mais de um continente.</p>
<p>As epidemias têm padrões. Na <strong>epidemia de fonte comum</strong> (explosiva), muita gente adoece em curto período porque se expôs ao mesmo tempo à mesma fonte, como uma intoxicação alimentar. Na <strong>epidemia progressiva</strong> (por contato), os casos crescem aos poucos: de um caso primário surgem casos secundários, em ondas, como na influenza. Também há epidemias mistas.</p>
<h3>Exemplo resolvido: contagens e taxas</h3>
<table class="data">
<caption>Casos de uma doença em duas cidades (números fictícios)</caption>
<thead><tr><th></th><th class="num">Casos</th><th class="num">População</th><th class="num">Casos por 1.000</th></tr></thead>
<tbody>
<tr><th scope="row">Cidade A</th><td class="num">120</td><td class="num">40.000</td><td class="num">3,0</td></tr>
<tr><th scope="row">Cidade B</th><td class="num">150</td><td class="num">100.000</td><td class="num">1,5</td></tr>
</tbody></table>
<p>A cidade B tem mais casos, mas a cidade A tem o dobro da taxa. Contagens dizem quanto trabalho os serviços terão; taxas dizem como o risco se distribui.</p>
<h3>Exercício 1: a faixa endêmica</h3>
<p>Em uma cidade, o número médio de casos semanais de uma doença nos anos anteriores foi 40, com desvio padrão de 8. Qual é a faixa endêmica? Em uma semana houve 70 casos. O que isso sugere?</p>
<details class="ans"><summary>Ver resposta comentada</summary><div class="ans__body">
<p>Faixa endêmica: 40 − 2 × 8 = 24 até 40 + 2 × 8 = 56 casos por semana. Com 70 casos, o valor está acima do limite superior: sugere uma epidemia. Antes de concluir, é preciso descartar sazonalidade, mudança no registro e erro de notificação, e investigar a fonte.</p>
</div></details>
<h3>Exercício 2: as companhias de água</h3>
<p>Na investigação da cólera em Londres em 1854, Snow comparou distritos abastecidos por duas companhias de água. Em um conjunto de dados de aula, uma companhia atendia 167.654 pessoas e teve 844 mortes por cólera; a outra atendia 19.133 e teve 18 mortes. Calcule as taxas por 1.000 habitantes.</p>
<details class="ans"><summary>Ver resposta comentada</summary><div class="ans__body">
<p>844 ÷ 167.654 × 1.000 = 5,0 por 1.000. 18 ÷ 19.133 × 1.000 = 0,9 por 1.000. A mortalidade foi mais de cinco vezes maior entre os atendidos pela primeira companhia, embora as duas áreas fossem parecidas em muitos aspectos. Essa diferença apontava para a água como fator em jogo.</p>
</div></details>
<p class="note"><strong>Cuidado.</strong> Uma taxa também pode enganar se os grupos têm idades muito diferentes. Veremos isso na padronização, nos tópicos de mortalidade.</p>
""",
"""
<p class="lead">Descriptive epidemiology shows how a health problem is distributed by person, place and time. It gives the profile of the problem, helps plan actions and raises hypotheses, which then need to be tested in analytical studies.</p>
<h3>What questions it answers</h3>
<ul>
<li>Where, when and to whom does it happen?</li>
<li>Are there more vulnerable groups?</li>
<li>Do cases rise at some time of year?</li>
<li>Are there places with more cases? Which age group is most affected?</li>
<li>Does belonging to a social class change the risk?</li>
</ul>
<h3>Person</h3>
<ul>
<li><strong>Sociodemographic characteristics:</strong> age, sex, race or colour, marital status, schooling, income, occupation, religion, place of birth.</li>
<li><strong>Lifestyle and health conditions:</strong> smoking, alcohol use, diet, physical activity.</li>
<li><strong>Clinical variables:</strong> other diseases, surgeries, use of medicines.</li>
</ul>
<h3>Place</h3>
<p>The question is "where are disease rates higher or lower?". Place can be defined in several ways: geographic (natural environment, such as climate, soil, fauna; or artificial, such as dams and construction), political-administrative (country, state, municipality, neighbourhood), urban or rural, and restricted spaces such as schools, hospitals and barracks.</p>
<h3>Time</h3>
<ul>
<li><strong>Cyclical variation:</strong> a pattern that repeats from interval to interval.</li>
<li><strong>Seasonal variation:</strong> peaks and troughs always in the same period of the year.</li>
<li><strong>Atypical variation:</strong> no predictable pattern, for example after disasters or eating spoiled food.</li>
<li><strong>Secular trend:</strong> how the problem behaves over many years. It is used, for example, to assess the effect of a vaccine or a policy.</li>
</ul>
<p><strong>Endemic</strong> is the usual level of cases of a disease in a place. It is often represented by a band, the <em>endemic channel</em>, between the historical mean minus 2 standard deviations and the mean plus 2 standard deviations. An <strong>outbreak</strong> is an increase in cases confined to a very limited space, such as a school or a building. An <strong>epidemic</strong> is a number of cases clearly above what is expected, after seasonality and cyclical fluctuations are ruled out. A <strong>pandemic</strong> is an epidemic of large proportions, reaching wide areas and, usually, more than one continent.</p>
<p>Epidemics have patterns. In the <strong>common-source epidemic</strong> (explosive), many people fall ill in a short period because they were exposed at the same time to the same source, such as food poisoning. In the <strong>progressive epidemic</strong> (by contact), cases grow gradually: from a primary case, secondary cases arise in waves, as in influenza. There are also mixed epidemics.</p>
<h3>Worked example: counts and rates</h3>
<table class="data">
<caption>Cases of a disease in two cities (fictional numbers)</caption>
<thead><tr><th></th><th class="num">Cases</th><th class="num">Population</th><th class="num">Cases per 1,000</th></tr></thead>
<tbody>
<tr><th scope="row">City A</th><td class="num">120</td><td class="num">40,000</td><td class="num">3.0</td></tr>
<tr><th scope="row">City B</th><td class="num">150</td><td class="num">100,000</td><td class="num">1.5</td></tr>
</tbody></table>
<p>City B has more cases, but city A has twice the rate. Counts tell how much work the services will have; rates tell how risk is distributed.</p>
<h3>Exercise 1: the endemic channel</h3>
<p>In a city, the mean number of weekly cases of a disease in previous years was 40, with a standard deviation of 8. What is the endemic channel? In one week there were 70 cases. What does that suggest?</p>
<details class="ans"><summary>See the commented answer</summary><div class="ans__body">
<p>Endemic channel: 40 − 2 × 8 = 24 up to 40 + 2 × 8 = 56 cases per week. With 70 cases, the value is above the upper limit: it suggests an epidemic. Before concluding, seasonality, changes in recording and notification errors must be ruled out, and the source investigated.</p>
</div></details>
<h3>Exercise 2: the water companies</h3>
<p>In the investigation of cholera in London in 1854, Snow compared districts supplied by two water companies. In a classroom dataset, one company served 167,654 people and had 844 cholera deaths; the other served 19,133 and had 18 deaths. Calculate the rates per 1,000 inhabitants.</p>
<details class="ans"><summary>See the commented answer</summary><div class="ans__body">
<p>844 ÷ 167,654 × 1,000 = 5.0 per 1,000. 18 ÷ 19,133 × 1,000 = 0.9 per 1,000. Mortality was more than five times higher among those served by the first company, even though the two areas were similar in many respects. That difference pointed to water as a factor at play.</p>
</div></details>
<p class="note"><strong>Watch out.</strong> A rate can also mislead if the groups have very different ages. We will see this in standardisation, in the mortality topics.</p>
""")

# 4 ------------------------------------------------------------------
rev("incidencia", "Medidas de morbidade: incidência",
    "Measures of morbidity: incidence",
"""
<p class="lead">Morbidade é o conjunto de doenças, lesões e incapacidades de uma população. Incidência e prevalência são as duas medidas básicas. A incidência conta os casos <em>novos</em> e expressa o <strong>risco</strong> de adoecer.</p>
<h3>Por que medir morbidade é mais difícil que medir mortalidade</h3>
<p>A morte é um evento único, com registro obrigatório (a declaração de óbito). Já o adoecimento é feito de vários eventos, em várias ocasiões da vida. Em compensação, a morbidade mostra melhor que a mortalidade o efeito das doenças sobre a vida das pessoas.</p>
<h3>A fórmula</h3>
<div class="eq">Incidência = casos novos no período ÷ pessoas sob risco (sem a doença no início) × 10<sup>n</sup></div>
<p>Casos novos são os que surgem entre pessoas que não tinham a doença no início do período e, portanto, estavam sob risco. A população sob risco é formada por quem pode, de fato, ter o problema. Quem já tem a doença ou não pode tê-la fica de fora do denominador.</p>
<table class="data">
<thead><tr><th>Ocorrência</th><th>Quem está sob risco</th></tr></thead>
<tbody>
<tr><th scope="row">Câncer de próstata</th><td>Homens</td></tr>
<tr><th scope="row">Acidente de trabalho</th><td>Trabalhadores</td></tr>
<tr><th scope="row">Câncer de colo do útero</th><td>Mulheres com colo do útero (excluídas as que fizeram histerectomia)</td></tr>
<tr><th scope="row">Brucelose</th><td>Quem manipula animais infectados, em fazendas e frigoríficos</td></tr>
</tbody></table>
<p>Erros no denominador distorcem a taxa: se mulheres sem útero entram na conta do câncer de útero, o risco parece menor do que é.</p>
<h3>Exemplo resolvido</h3>
<p>Em uma cidade com 20.000 pessoas sob risco, surgiram 50 casos novos em um ano.</p>
<div class="eq">50 ÷ 20.000 × 1.000 = 2,5 casos novos por 1.000 pessoas por ano</div>
<h3>Casos incidentes e taxa de incidência não são a mesma coisa</h3>
<p>O número de casos novos é uma frequência absoluta; a taxa é uma frequência relativa ao tamanho da população. O número absoluto serve para dimensionar os serviços; a taxa, para comparar o risco.</p>
<p>Em um ano, o município Margarida (32.000 habitantes) teve 151 casos novos de um agravo, e o município Orquídea (165.000 habitantes) teve 301.</p>
<div class="eq">Margarida: 151 ÷ 32.000 × 1.000 = 4,72 por 1.000<br>Orquídea: 301 ÷ 165.000 × 1.000 = 1,82 por 1.000</div>
<p>Orquídea tem mais casos, mas em Margarida o risco de adoecer é maior.</p>
<p>Nas taxas anuais, usa-se a população estimada para o meio do período (1º de julho), por convenção. Ela já vem calculada nas bases do DATASUS, e também é usada nas taxas de mortalidade e natalidade.</p>
<h3>Tipos de medida de incidência</h3>
<ul>
<li><strong>Incidência acumulada (risco):</strong> a probabilidade de uma pessoa adoecer em um período, entre quem estava sob risco o tempo todo. Em 10 anos, foram detectados 26 casos de leucemia entre 520 pessoas expostas à radiação de um acidente com césio 137: 26 ÷ 520 × 100 = 5 casos por 100 pessoas expostas em 10 anos.</li>
<li><strong>Densidade de incidência:</strong> usa no denominador o tempo que cada pessoa ficou sob observação (pessoa-tempo), e mede a velocidade com que os casos aparecem. É a medida certa quando as pessoas entram e saem do seguimento em momentos diferentes, como em infecções hospitalares. Em uma classe de 10 alunos, 8 frequentaram 12 meses, 1 frequentou 3 meses e 1 frequentou 1 mês, o que soma 8 × 12 + 3 + 1 = 100 pessoas-mês. Se houve 2 casos de meningite, a densidade foi de 2 ÷ 100 = 2 casos por 100 pessoas-mês.</li>
<li><strong>Taxa de ataque:</strong> usada em surtos, em uma população bem definida (uma creche, uma festa, um quartel): casos novos ÷ população exposta × 100. Em uma creche com 70 crianças, 7 tiveram hepatite A: 7 ÷ 70 × 100 = 10%.</li>
<li><strong>Taxa de ataque secundário:</strong> casos novos entre os contatos de um caso conhecido (o caso-índice). Exemplo fictício: entre 28 contatos domiciliares dessas crianças que não tinham a doença, 4 adoeceram: 4 ÷ 28 × 100 = 14,3%.</li>
</ul>
<h3>Exercício 1</h3>
<p>Em um exercício de aula com dados do Brasil em 2023 (até a semana epidemiológica 26), o estado de São Paulo (44.420.459 habitantes) teve 148 casos de síndrome respiratória aguda grave por COVID-19, e o Distrito Federal (2.817.068 habitantes) teve 107. Calcule a incidência por 100.000 habitantes. Onde há mais casos? Onde o risco foi maior?</p>
<details class="ans"><summary>Ver resposta comentada</summary><div class="ans__body">
<div class="eq">São Paulo: 148 ÷ 44.420.459 × 100.000 = 0,33 por 100.000<br>Distrito Federal: 107 ÷ 2.817.068 × 100.000 = 3,80 por 100.000</div>
<p>São Paulo tem mais casos, mas o risco no Distrito Federal foi cerca de 11 vezes maior. Sempre compare taxas, e não contagens, quando as populações têm tamanhos diferentes.</p>
</div></details>
<h3>Exercício 2</h3>
<p>Em uma cidade de 10.000 habitantes, 500 já tinham a doença no início do ano. Durante o ano, surgiram 95 casos novos. Qual foi a incidência?</p>
<details class="ans"><summary>Ver resposta comentada</summary><div class="ans__body">
<p>Quem já tinha a doença não está sob risco de ter um caso novo. A população sob risco é 10.000 − 500 = 9.500.</p>
<div class="eq">95 ÷ 9.500 × 1.000 = 10 casos novos por 1.000 por ano</div>
<p>Se usássemos 10.000 no denominador, teríamos 9,5 por 1.000, um valor um pouco menor que o correto.</p>
</div></details>
<p class="note"><strong>Cuidado.</strong> Nas doenças crônicas, nem sempre é possível saber quando a doença começou. Nesses casos, considera-se caso novo o primeiro diagnóstico.</p>
""",
"""
<p class="lead">Morbidity is the set of diseases, injuries and disabilities of a population. Incidence and prevalence are the two basic measures. Incidence counts <em>new</em> cases and expresses the <strong>risk</strong> of falling ill.</p>
<h3>Why morbidity is harder to measure than mortality</h3>
<p>Death is a single event, with mandatory registration (the death certificate). Illness is made of several events, on several occasions in life. In return, morbidity shows better than mortality the effect of diseases on people's lives.</p>
<h3>The formula</h3>
<div class="eq">Incidence = new cases in the period ÷ people at risk (without the disease at the start) × 10<sup>n</sup></div>
<p>New cases are those that arise among people who did not have the disease at the start of the period and were therefore at risk. The population at risk consists of those who can actually have the problem. People who already have the disease or cannot have it are left out of the denominator.</p>
<table class="data">
<thead><tr><th>Occurrence</th><th>Who is at risk</th></tr></thead>
<tbody>
<tr><th scope="row">Prostate cancer</th><td>Men</td></tr>
<tr><th scope="row">Work accident</th><td>Workers</td></tr>
<tr><th scope="row">Cervical cancer</th><td>Women with a cervix (excluding those who had a hysterectomy)</td></tr>
<tr><th scope="row">Brucellosis</th><td>People who handle infected animals, on farms and in slaughterhouses</td></tr>
</tbody></table>
<p>Errors in the denominator distort the rate: if women without a uterus are included in the count for uterine cancer, the risk appears lower than it is.</p>
<h3>Worked example</h3>
<p>In a city with 20,000 people at risk, 50 new cases appeared in one year.</p>
<div class="eq">50 ÷ 20,000 × 1,000 = 2.5 new cases per 1,000 people per year</div>
<h3>Incident cases and incidence rate are not the same thing</h3>
<p>The number of new cases is an absolute frequency; the rate is a frequency relative to the size of the population. The absolute number serves to size services; the rate, to compare risk.</p>
<p>In one year, the municipality of Margarida (32,000 inhabitants) had 151 new cases of a condition, and Orquídea (165,000 inhabitants) had 301.</p>
<div class="eq">Margarida: 151 ÷ 32,000 × 1,000 = 4.72 per 1,000<br>Orquídea: 301 ÷ 165,000 × 1,000 = 1.82 per 1,000</div>
<p>Orquídea has more cases, but in Margarida the risk of falling ill is higher.</p>
<p>For annual rates, the estimated mid-period population (1 July) is used, by convention. It is already calculated in the DATASUS databases, and is also used in mortality and birth rates.</p>
<h3>Types of incidence measure</h3>
<ul>
<li><strong>Cumulative incidence (risk):</strong> the probability that a person falls ill in a period, among those at risk the whole time. Over 10 years, 26 cases of leukaemia were detected among 520 people exposed to radiation from a caesium-137 accident: 26 ÷ 520 × 100 = 5 cases per 100 exposed people in 10 years.</li>
<li><strong>Incidence density:</strong> uses in the denominator the time each person was under observation (person-time), and measures the speed at which cases appear. It is the right measure when people enter and leave follow-up at different times, as in hospital infections. In a class of 10 pupils, 8 attended 12 months, 1 attended 3 months and 1 attended 1 month, which adds up to 8 × 12 + 3 + 1 = 100 person-months. If there were 2 cases of meningitis, the density was 2 ÷ 100 = 2 cases per 100 person-months.</li>
<li><strong>Attack rate:</strong> used in outbreaks, in a well-defined population (a nursery, a party, a barracks): new cases ÷ exposed population × 100. In a nursery with 70 children, 7 had hepatitis A: 7 ÷ 70 × 100 = 10%.</li>
<li><strong>Secondary attack rate:</strong> new cases among the contacts of a known case (the index case). Fictional example: among 28 household contacts of those children who did not have the disease, 4 fell ill: 4 ÷ 28 × 100 = 14.3%.</li>
</ul>
<h3>Exercise 1</h3>
<p>In a classroom exercise with Brazilian data for 2023 (up to epidemiological week 26), the state of São Paulo (44,420,459 inhabitants) had 148 cases of severe acute respiratory syndrome due to COVID-19, and the Federal District (2,817,068 inhabitants) had 107. Calculate the incidence per 100,000 inhabitants. Where are there more cases? Where was the risk higher?</p>
<details class="ans"><summary>See the commented answer</summary><div class="ans__body">
<div class="eq">São Paulo: 148 ÷ 44,420,459 × 100,000 = 0.33 per 100,000<br>Federal District: 107 ÷ 2,817,068 × 100,000 = 3.80 per 100,000</div>
<p>São Paulo has more cases, but the risk in the Federal District was about 11 times higher. Always compare rates, not counts, when populations differ in size.</p>
</div></details>
<h3>Exercise 2</h3>
<p>In a city of 10,000 inhabitants, 500 already had the disease at the start of the year. During the year, 95 new cases appeared. What was the incidence?</p>
<details class="ans"><summary>See the commented answer</summary><div class="ans__body">
<p>People who already had the disease are not at risk of a new case. The population at risk is 10,000 − 500 = 9,500.</p>
<div class="eq">95 ÷ 9,500 × 1,000 = 10 new cases per 1,000 per year</div>
<p>If we used 10,000 in the denominator we would get 9.5 per 1,000, a slightly lower value than the correct one.</p>
</div></details>
<p class="note"><strong>Watch out.</strong> In chronic diseases, it is not always possible to know when the disease began. In these cases, the first diagnosis is considered the new case.</p>
""")

# 5 ------------------------------------------------------------------
rev("prevalencia", "Medidas de morbidade: prevalência",
    "Measures of morbidity: prevalence",
"""
<p class="lead">Prevalência é a proporção de pessoas de uma população que <em>têm</em> a doença, contando casos novos e antigos. Ela mostra a carga da doença na população.</p>
<div class="eq">Prevalência = casos existentes ÷ população total no mesmo momento × 10<sup>n</sup></div>
<p>Varia sempre entre 0 e 1, e pode ser expressa em porcentagem ou em casos por 1.000, 10.000 ou 100.000. É preciso definir bem o que é "caso": com quais critérios ele será identificado.</p>
<h3>Dois tipos</h3>
<ul>
<li><strong>Prevalência pontual:</strong> uma fotografia de um dia específico. Em um questionário aplicado em 18/02/2017 a 458 alunos de uma escola, 21 responderam que têm asma: 21 ÷ 458 × 100 = 4,6%.</li>
<li><strong>Prevalência no período:</strong> soma os casos que já existiam no início com os novos do período, e divide pela população. Em uma população de 678.901 pessoas, havia 5.217 pessoas vivendo com HIV em 1º de janeiro de 2013, e 32 casos novos foram notificados durante o ano: (5.217 + 32) ÷ 678.901 × 100 = 0,77%, ou cerca de 773 por 100.000.</li>
</ul>
<h3>O que faz a prevalência subir e descer</h3>
<p>A prevalência depende de quantos casos novos surgem (a incidência) e de quanto tempo cada caso dura. Ela aumenta com novos casos, com a chegada de doentes de fora e com tratamentos que prolongam a vida sem curar. Diminui com a cura, com o óbito e com a saída de doentes. Por isso, doenças agudas ou rapidamente fatais têm prevalência baixa, e doenças crônicas, como diabetes e asma, têm prevalência alta.</p>
<h3>A relação com a incidência</h3>
<p>Quando a situação é estável, vale aproximadamente:</p>
<div class="eq">Prevalência = incidência × duração média da doença</div>
<p>Em uma população estável, a prevalência da doença de Parkinson é de 157 por 100.000 e a incidência anual é de 20 por 100.000. A duração média é de 157 ÷ 20 = 7,9 anos.</p>
<h3>Incidência e prevalência lado a lado</h3>
<table class="data">
<thead><tr><th></th><th>Incidência</th><th>Prevalência</th></tr></thead>
<tbody>
<tr><th scope="row">O que mede</th><td>O surgimento da doença; o risco</td><td>A proporção que já tem a doença; a carga</td></tr>
<tr><th scope="row">Numerador</th><td>Só casos novos</td><td>Casos novos e antigos</td></tr>
<tr><th scope="row">Denominador</th><td>População sob risco</td><td>População total</td></tr>
<tr><th scope="row">Precisa de seguimento?</th><td>Sim</td><td>Não</td></tr>
<tr><th scope="row">Depende da duração?</th><td>Não</td><td>Sim</td></tr>
<tr><th scope="row">Para que serve</th><td>Estudar causas; avaliar risco</td><td>Planejar serviços; dimensionar a carga de doença crônica</td></tr>
</tbody></table>
<h3>Exercício 1</h3>
<p>Um novo tratamento não cura a doença, mas faz os pacientes viverem mais tempo com ela. O que acontece com a incidência e com a prevalência?</p>
<details class="ans"><summary>Ver resposta comentada</summary><div class="ans__body">
<p>A incidência não muda: o tratamento não alterou quantas pessoas adoecem. A prevalência aumenta, porque a duração da doença cresce e as pessoas permanecem na contagem por mais tempo. Por isso, uma prevalência maior pode ser uma boa notícia (mais sobrevida) e não um sinal de piora.</p>
</div></details>
<h3>Exercício 2</h3>
<p>Em uma cidade de 20.000 pessoas, 400 têm a doença em uma data de referência, e a incidência foi de 2,5 por 1.000 por ano. Qual é a prevalência, e qual é a duração média da doença, se a situação for estável?</p>
<details class="ans"><summary>Ver resposta comentada</summary><div class="ans__body">
<p>Prevalência: 400 ÷ 20.000 × 100 = 2%, ou 20 por 1.000. Duração: prevalência ÷ incidência = 20 ÷ 2,5 = 8 anos.</p>
</div></details>
<p class="note"><strong>Cuidado.</strong> A prevalência não é uma medida de risco. Para estudar a causa de uma doença, a incidência é, em geral, mais adequada.</p>
""",
"""
<p class="lead">Prevalence is the proportion of people in a population who <em>have</em> the disease, counting new and old cases. It shows the burden of disease in the population.</p>
<div class="eq">Prevalence = existing cases ÷ total population at the same moment × 10<sup>n</sup></div>
<p>It always lies between 0 and 1, and can be expressed as a percentage or as cases per 1,000, 10,000 or 100,000. It is necessary to define clearly what a "case" is: by what criteria it will be identified.</p>
<h3>Two types</h3>
<ul>
<li><strong>Point prevalence:</strong> a photograph of one specific day. In a questionnaire given on 18 February 2017 to 458 pupils in a school, 21 answered that they have asthma: 21 ÷ 458 × 100 = 4.6%.</li>
<li><strong>Period prevalence:</strong> adds the cases that already existed at the start to the new ones in the period, and divides by the population. In a population of 678,901 people, there were 5,217 people living with HIV on 1 January 2013, and 32 new cases were notified during the year: (5,217 + 32) ÷ 678,901 × 100 = 0.77%, or about 773 per 100,000.</li>
</ul>
<h3>What makes prevalence rise and fall</h3>
<p>Prevalence depends on how many new cases appear (incidence) and on how long each case lasts. It rises with new cases, with the arrival of sick people from elsewhere and with treatments that prolong life without curing. It falls with cure, with death and with the departure of sick people. So acute or rapidly fatal diseases have low prevalence, and chronic diseases, such as diabetes and asthma, have high prevalence.</p>
<h3>The relation with incidence</h3>
<p>When the situation is stable, the following holds approximately:</p>
<div class="eq">Prevalence = incidence × mean duration of the disease</div>
<p>In a stable population, the prevalence of Parkinson's disease is 157 per 100,000 and the annual incidence is 20 per 100,000. The mean duration is 157 ÷ 20 = 7.9 years.</p>
<h3>Incidence and prevalence side by side</h3>
<table class="data">
<thead><tr><th></th><th>Incidence</th><th>Prevalence</th></tr></thead>
<tbody>
<tr><th scope="row">What it measures</th><td>The appearance of disease; risk</td><td>The proportion who already have the disease; burden</td></tr>
<tr><th scope="row">Numerator</th><td>New cases only</td><td>New and old cases</td></tr>
<tr><th scope="row">Denominator</th><td>Population at risk</td><td>Total population</td></tr>
<tr><th scope="row">Needs follow-up?</th><td>Yes</td><td>No</td></tr>
<tr><th scope="row">Depends on duration?</th><td>No</td><td>Yes</td></tr>
<tr><th scope="row">What it is for</th><td>Studying causes; assessing risk</td><td>Planning services; sizing the burden of chronic disease</td></tr>
</tbody></table>
<h3>Exercise 1</h3>
<p>A new treatment does not cure the disease but makes patients live longer with it. What happens to incidence and to prevalence?</p>
<details class="ans"><summary>See the commented answer</summary><div class="ans__body">
<p>Incidence does not change: the treatment did not alter how many people fall ill. Prevalence rises, because the duration of the disease grows and people stay in the count for longer. So a higher prevalence can be good news (longer survival) and not a sign of worsening.</p>
</div></details>
<h3>Exercise 2</h3>
<p>In a city of 20,000 people, 400 have the disease on a reference date, and incidence was 2.5 per 1,000 per year. What is the prevalence, and what is the mean duration of the disease if the situation is stable?</p>
<details class="ans"><summary>See the commented answer</summary><div class="ans__body">
<p>Prevalence: 400 ÷ 20,000 × 100 = 2%, or 20 per 1,000. Duration: prevalence ÷ incidence = 20 ÷ 2.5 = 8 years.</p>
</div></details>
<p class="note"><strong>Watch out.</strong> Prevalence is not a measure of risk. To study the cause of a disease, incidence is usually more suitable.</p>
""")

# 10 -----------------------------------------------------------------
rev("transicao-demografica", "Transição demográfica e indicadores demográficos",
    "Demographic transition and demographic indicators",
"""
<p class="lead">A transição demográfica é a passagem de uma sociedade rural, com muitos nascimentos e muitas mortes, para uma sociedade urbana, com poucos nascimentos e poucas mortes. No caminho, a população cresce e depois envelhece. Os indicadores demográficos medem cada passo desse processo.</p>
<h3>Os três componentes</h3>
<p>Demografia estuda o tamanho, a distribuição e a composição da população, e as mudanças que ocorrem nela. Essas mudanças vêm de três componentes: a <strong>fecundidade</strong> (nascimentos), a <strong>mortalidade</strong> e a <strong>migração</strong>.</p>
<h3>As fases</h3>
<ol class="steps">
<li><strong>Natalidade e mortalidade altas:</strong> a população cresce pouco.</li>
<li><strong>A mortalidade cai primeiro</strong> (saneamento, vacinas, nutrição) e a natalidade continua alta: a população cresce rápido.</li>
<li><strong>A natalidade também cai:</strong> o crescimento desacelera e a proporção de idosos aumenta. Há um período em que a proporção de pessoas em idade de trabalhar é alta em relação à de dependentes, o que se chama de <em>bônus demográfico</em>.</li>
<li><strong>Natalidade e mortalidade baixas:</strong> população envelhecida, que pode deixar de crescer.</li>
</ol>
<p>A pirâmide etária acompanha a mudança: de uma base larga e topo estreito para um formato mais retangular, com base menor e mais idosos.</p>
<h3>Os principais indicadores</h3>
<table class="data">
<thead><tr><th>Indicador</th><th>Como se calcula</th><th>O que mostra</th></tr></thead>
<tbody>
<tr><th scope="row">Razão de sexos</th><td>Homens ÷ mulheres × 100</td><td>Abaixo de 100, predominam mulheres; acima, homens</td></tr>
<tr><th scope="row">Proporção de idosos</th><td>Pessoas com 60 anos ou mais ÷ população total × 100</td><td>O ritmo de envelhecimento</td></tr>
<tr><th scope="row">Índice de envelhecimento</th><td>Idosos ÷ menores de 15 anos × 100</td><td>Quantos idosos há para cada 100 jovens</td></tr>
<tr><th scope="row">Razão de dependência</th><td>(Menores de 15 + idosos) ÷ população de 15 até a idade limite × 100</td><td>Quantos dependentes há para cada 100 pessoas em idade de trabalhar</td></tr>
<tr><th scope="row">Taxa bruta de natalidade</th><td>Nascidos vivos ÷ população × 1.000</td><td>Quanto a natalidade contribui para o crescimento</td></tr>
<tr><th scope="row">Taxa de fecundidade total</th><td>Soma das taxas específicas por idade das mulheres de 15 a 49 anos</td><td>Número médio de filhos por mulher</td></tr>
<tr><th scope="row">Esperança de vida ao nascer</th><td>Calculada em tábuas de mortalidade</td><td>Anos de vida esperados para um recém-nascido; resume a mortalidade sem sofrer efeito da estrutura etária</td></tr>
</tbody></table>
<p>As fontes são os censos e as projeções do IBGE e os sistemas de informação em saúde, como o SINASC, disponíveis no DATASUS. Em alguns indicadores, o limite de idade para idoso é 60 anos (a definição legal brasileira), e em séries mais recentes o IBGE usa 65. Veja sempre qual limite foi usado antes de comparar números.</p>
<h3>Exemplo resolvido</h3>
<p>Uma população fictícia de 1.000 pessoas tem 480 homens e 520 mulheres, 200 pessoas com menos de 15 anos, 650 de 15 a 64 e 150 com 65 anos ou mais.</p>
<div class="eq">Razão de sexos: 480 ÷ 520 × 100 = 92,3<br>Proporção de idosos: 150 ÷ 1.000 × 100 = 15%<br>Índice de envelhecimento: 150 ÷ 200 × 100 = 75<br>Razão de dependência: (200 + 150) ÷ 650 × 100 = 53,8</div>
<p>Para a fecundidade, suponha que as taxas específicas por 1.000 mulheres, nas faixas de 15 a 19, 20 a 24, 25 a 29, 30 a 34, 35 a 39, 40 a 44 e 45 a 49 anos, sejam 55, 90, 85, 70, 40, 10 e 1. A soma é 351. Como cada faixa tem 5 anos, multiplica-se por 5 e divide-se por 1.000:</p>
<div class="eq">Taxa de fecundidade total = 351 × 5 ÷ 1.000 = 1,76 filho por mulher</div>
<p>Valores abaixo de 2,1 sugerem fecundidade insuficiente para repor a população.</p>
<h3>Exercício 1</h3>
<p>Uma população tem 500 pessoas com menos de 15 anos, 1.200 de 15 a 64 e 300 com 65 anos ou mais. Calcule a proporção de idosos, o índice de envelhecimento e a razão de dependência.</p>
<details class="ans"><summary>Ver resposta comentada</summary><div class="ans__body">
<p>População total: 2.000. Proporção de idosos: 300 ÷ 2.000 × 100 = 15%. Índice de envelhecimento: 300 ÷ 500 × 100 = 60. Razão de dependência: (500 + 300) ÷ 1.200 × 100 = 66,7. Há cerca de 67 dependentes para cada 100 pessoas em idade de trabalhar. Se a proporção de jovens cai e a de idosos sobe, o índice de envelhecimento aumenta, e a pressão passa de creches e escolas para serviços de saúde e previdência.</p>
</div></details>
<h3>Exercício 2</h3>
<p>Em que fase está uma população com natalidade de 40 e mortalidade de 35 por 1.000? E outra com natalidade de 38 e mortalidade de 15?</p>
<details class="ans"><summary>Ver resposta comentada</summary><div class="ans__body">
<p>A primeira (40 e 35) está na fase 1: ambas altas, crescimento natural de apenas 5 por 1.000. A segunda (38 e 15) está na fase 2: a mortalidade já caiu, a natalidade ainda não, e o crescimento natural é de 23 por 1.000. A transição, portanto, não é só envelhecimento: começa pela queda da mortalidade.</p>
</div></details>
<p class="note"><strong>Por que importa ao médico.</strong> O envelhecimento e a mudança no perfil das doenças aumentam a demanda por cuidado prolongado e pelo manejo de condições crônicas. Entender os indicadores demográficos ajuda a ler o contexto, planejar ações e dimensionar serviços.</p>
""",
"""
<p class="lead">The demographic transition is the passage from a rural society, with many births and many deaths, to an urban society, with few births and few deaths. On the way, the population grows and then ages. Demographic indicators measure each step of this process.</p>
<h3>The three components</h3>
<p>Demography studies the size, distribution and composition of the population, and the changes that occur in it. These changes come from three components: <strong>fertility</strong> (births), <strong>mortality</strong> and <strong>migration</strong>.</p>
<h3>The stages</h3>
<ol class="steps">
<li><strong>High birth and death rates:</strong> the population grows little.</li>
<li><strong>Mortality falls first</strong> (sanitation, vaccines, nutrition) while the birth rate stays high: the population grows fast.</li>
<li><strong>The birth rate falls too:</strong> growth slows and the proportion of older people rises. There is a period in which the proportion of people of working age is high relative to dependents, which is called the <em>demographic dividend</em>.</li>
<li><strong>Low birth and death rates:</strong> an aged population, which may stop growing.</li>
</ol>
<p>The age pyramid follows the change: from a wide base and narrow top to a more rectangular shape, with a smaller base and more older people.</p>
<h3>The main indicators</h3>
<table class="data">
<thead><tr><th>Indicator</th><th>How it is calculated</th><th>What it shows</th></tr></thead>
<tbody>
<tr><th scope="row">Sex ratio</th><td>Men ÷ women × 100</td><td>Below 100, women predominate; above, men</td></tr>
<tr><th scope="row">Proportion of older people</th><td>People aged 60 or more ÷ total population × 100</td><td>The pace of ageing</td></tr>
<tr><th scope="row">Ageing index</th><td>Older people ÷ under-15s × 100</td><td>How many older people for every 100 young</td></tr>
<tr><th scope="row">Dependency ratio</th><td>(Under-15s + older people) ÷ population from 15 to the age limit × 100</td><td>How many dependants for every 100 people of working age</td></tr>
<tr><th scope="row">Crude birth rate</th><td>Live births ÷ population × 1,000</td><td>How much births contribute to growth</td></tr>
<tr><th scope="row">Total fertility rate</th><td>Sum of age-specific rates of women aged 15 to 49</td><td>Mean number of children per woman</td></tr>
<tr><th scope="row">Life expectancy at birth</th><td>Calculated from life tables</td><td>Years of life expected for a newborn; summarises mortality without being affected by age structure</td></tr>
</tbody></table>
<p>The sources are the censuses and projections of IBGE and the health information systems, such as SINASC, available in DATASUS. For some indicators, the age limit for "older person" is 60 (the Brazilian legal definition), and in more recent series IBGE uses 65. Always check which limit was used before comparing numbers.</p>
<h3>Worked example</h3>
<p>A fictional population of 1,000 people has 480 men and 520 women, 200 people under 15, 650 aged 15 to 64 and 150 aged 65 or more.</p>
<div class="eq">Sex ratio: 480 ÷ 520 × 100 = 92.3<br>Proportion of older people: 150 ÷ 1,000 × 100 = 15%<br>Ageing index: 150 ÷ 200 × 100 = 75<br>Dependency ratio: (200 + 150) ÷ 650 × 100 = 53.8</div>
<p>For fertility, suppose the age-specific rates per 1,000 women, in the groups 15 to 19, 20 to 24, 25 to 29, 30 to 34, 35 to 39, 40 to 44 and 45 to 49, are 55, 90, 85, 70, 40, 10 and 1. The sum is 351. Since each group spans 5 years, multiply by 5 and divide by 1,000:</p>
<div class="eq">Total fertility rate = 351 × 5 ÷ 1,000 = 1.76 children per woman</div>
<p>Values below 2.1 suggest fertility insufficient to replace the population.</p>
<h3>Exercise 1</h3>
<p>A population has 500 people under 15, 1,200 aged 15 to 64 and 300 aged 65 or more. Calculate the proportion of older people, the ageing index and the dependency ratio.</p>
<details class="ans"><summary>See the commented answer</summary><div class="ans__body">
<p>Total population: 2,000. Proportion of older people: 300 ÷ 2,000 × 100 = 15%. Ageing index: 300 ÷ 500 × 100 = 60. Dependency ratio: (500 + 300) ÷ 1,200 × 100 = 66.7. There are about 67 dependants for every 100 people of working age. If the proportion of young people falls and that of older people rises, the ageing index increases, and the pressure shifts from nurseries and schools to health services and pensions.</p>
</div></details>
<h3>Exercise 2</h3>
<p>At what stage is a population with a birth rate of 40 and a death rate of 35 per 1,000? And another with 38 and 15?</p>
<details class="ans"><summary>See the commented answer</summary><div class="ans__body">
<p>The first (40 and 35) is at stage 1: both high, natural growth of only 5 per 1,000. The second (38 and 15) is at stage 2: mortality has already fallen, the birth rate has not, and natural growth is 23 per 1,000. The transition, then, is not only ageing: it starts with the fall in mortality.</p>
</div></details>
<p class="note"><strong>Why it matters to the physician.</strong> Ageing and the change in the profile of diseases raise the demand for long-term care and the management of chronic conditions. Understanding demographic indicators helps to read the context, plan actions and size services.</p>
""")
