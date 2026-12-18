# Revisão da Parte 2 com base nos slides do professor (Introdução à bioestatística, Amostragem,
# Análise descritiva e normalidade). Texto reescrito; números conferidos em código.

REV_BIO = {}

def rev(id_, title_pt, title_en, pt, en):
    REV_BIO[id_] = dict(title=(title_pt, title_en), pt=pt, en=en)

# 13 -----------------------------------------------------------------
rev("definicao", "Aplicações e definição de bioestatística",
    "Applications and definition of biostatistics",
"""
<p class="lead">Bioestatística é a estatística aplicada às ciências da vida. Ela coleta, organiza, resume e interpreta dados de saúde e de biologia, e diz quanta incerteza existe em cada conclusão.</p>
<h3>Para que serve</h3>
<ul>
<li>Saber se um medicamento ou uma intervenção funciona, e o quanto.</li>
<li>Avaliar a qualidade de um exame de diagnóstico.</li>
<li>Planejar um estudo: quantas pessoas incluir e como escolhê-las.</li>
<li>Ler com senso crítico os artigos que justificam uma conduta.</li>
<li>Acompanhar indicadores de saúde de uma população.</li>
</ul>
<h3>Dados de estatística não são dados de bioestatística</h3>
<p>A estatística relaciona números entre si, e pode encontrar relações onde não existe nenhuma. Uma série de vendas de sorvete e uma série de ataques de tubarão sobem e descem juntas ao longo do ano. Um gráfico mostraria uma associação forte. Mas o sorvete não atrai tubarões: no verão mais gente toma sorvete e mais gente vai à praia. É o calor que explica as duas, e a associação é <strong>espúria</strong>.</p>
<p>A bioestatística exige mais que a conta. Pede <strong>plausibilidade biológica</strong>: a pergunta da pesquisa e as associações que testamos precisam fazer sentido do ponto de vista da biologia e da saúde. Esse é o ponto em que a estatística, a epidemiologia e a clínica se encontram.</p>
<h3>Etapas de uma pesquisa</h3>
<ol class="steps">
<li>Formular objetivos (ou novos objetivos).</li>
<li>Planejar o estudo e coletar os dados.</li>
<li>Observar os dados.</li>
<li>Fazer a análise descritiva.</li>
<li>Fazer a análise inferencial.</li>
<li>Concluir.</li>
</ol>
<h3>Descritiva e inferencial</h3>
<p>A <strong>estatística descritiva</strong> resume os dados que temos, sem concluir nada sobre um grupo maior: médias, proporções, tabelas, gráficos. A <strong>estatística inferencial</strong> usa a experiência de um grupo pequeno, a amostra, para tirar conclusões sobre um grupo grande, a população, e mede a incerteza dessas conclusões.</p>
<h3>Exemplo resolvido</h3>
<p>Em um estudo fictício com 40 pessoas, 20 receberam um medicamento anti-hipertensivo e 20 receberam placebo. Ao final, a pressão sistólica caiu em média 8 mmHg no grupo do medicamento e 3 mmHg no grupo placebo.</p>
<div class="eq">Diferença observada: 8 − 3 = 5 mmHg</div>
<p>Descrever os dois grupos é estatística descritiva. A pergunta inferencial é outra: uma diferença de 5 mmHg em 40 pessoas é maior do que o acaso costuma produzir? Se o estudo fosse repetido com outras 40 pessoas, o resultado seria parecido? Os próximos tópicos dão as ferramentas para responder.</p>
<h3>Exercício 1</h3>
<p>Classifique cada afirmação como descritiva ou inferencial: (a) "a idade média dos 200 pacientes deste ambulatório é 54 anos"; (b) "a idade média de todos os pacientes com esta doença no Brasil está entre 52 e 56 anos"; (c) "30% dos participantes tiveram efeito colateral".</p>
<details class="ans"><summary>Ver resposta comentada</summary><div class="ans__body">
<p>(a) descritiva: resume os dados que temos. (b) inferencial: parte de uma amostra para dizer algo sobre uma população maior, e traz a incerteza em forma de intervalo. (c) descritiva, se falar só dos participantes do estudo; seria inferencial se fosse apresentada como estimativa para todos os pacientes.</p>
</div></details>
<h3>Exercício 2</h3>
<p>Em uma cidade litorânea, mês a mês, as vendas de sorvete e os ataques de tubarão sobem e descem juntos. Dá para concluir que o sorvete causa ataques?</p>
<details class="ans"><summary>Ver resposta comentada</summary><div class="ans__body">
<p>Não. Há um terceiro fator que explica os dois, o verão: com calor, mais gente toma sorvete e mais gente entra no mar. Além disso, não há plausibilidade biológica para o sorvete provocar ataques. Associação não é causa.</p>
</div></details>
""",
"""
<p class="lead">Biostatistics is statistics applied to the life sciences. It collects, organises, summarises and interprets health and biological data, and tells how much uncertainty there is in each conclusion.</p>
<h3>What it is for</h3>
<ul>
<li>Knowing whether a drug or an intervention works, and by how much.</li>
<li>Assessing the quality of a diagnostic test.</li>
<li>Planning a study: how many people to include and how to choose them.</li>
<li>Reading critically the articles that justify a clinical decision.</li>
<li>Monitoring the health indicators of a population.</li>
</ul>
<h3>Statistical data are not biostatistical data</h3>
<p>Statistics relates numbers to each other, and can find relationships where none exists. A series of ice cream sales and a series of shark attacks rise and fall together over the year. A chart would show a strong association. But ice cream does not attract sharks: in summer more people eat ice cream and more people go to the beach. Heat explains both, and the association is <strong>spurious</strong>.</p>
<p>Biostatistics demands more than calculation. It requires <strong>biological plausibility</strong>: the research question and the associations we test must make sense from the point of view of biology and health. This is where statistics, epidemiology and clinical practice meet.</p>
<h3>Stages of a study</h3>
<ol class="steps">
<li>Formulate objectives (or new objectives).</li>
<li>Plan the study and collect the data.</li>
<li>Observe the data.</li>
<li>Carry out the descriptive analysis.</li>
<li>Carry out the inferential analysis.</li>
<li>Conclude.</li>
</ol>
<h3>Descriptive and inferential</h3>
<p><strong>Descriptive statistics</strong> summarise the data we have, without concluding anything about a larger group: means, proportions, tables, charts. <strong>Inferential statistics</strong> use the experience of a small group, the sample, to draw conclusions about a large group, the population, and measure the uncertainty of those conclusions.</p>
<h3>Worked example</h3>
<p>In a fictional study with 40 people, 20 received an antihypertensive drug and 20 received placebo. At the end, systolic blood pressure fell by 8 mmHg on average in the drug group and 3 mmHg in the placebo group.</p>
<div class="eq">Observed difference: 8 − 3 = 5 mmHg</div>
<p>Describing the two groups is descriptive statistics. The inferential question is different: is a 5 mmHg difference in 40 people larger than chance usually produces? If the study were repeated with another 40 people, would the result be similar? The next topics give the tools to answer.</p>
<h3>Exercise 1</h3>
<p>Classify each statement as descriptive or inferential: (a) "the mean age of the 200 patients in this clinic is 54 years"; (b) "the mean age of all patients with this disease in Brazil is between 52 and 56 years"; (c) "30% of participants had a side effect".</p>
<details class="ans"><summary>See the commented answer</summary><div class="ans__body">
<p>(a) descriptive: it summarises the data we have. (b) inferential: it starts from a sample to say something about a larger population, and expresses the uncertainty as an interval. (c) descriptive, if it speaks only of the study participants; it would be inferential if presented as an estimate for all patients.</p>
</div></details>
<h3>Exercise 2</h3>
<p>In a coastal city, month by month, ice cream sales and shark attacks rise and fall together. Can we conclude that ice cream causes attacks?</p>
<details class="ans"><summary>See the commented answer</summary><div class="ans__body">
<p>No. A third factor explains both, summer: when it is hot, more people eat ice cream and more people go into the sea. Moreover, there is no biological plausibility for ice cream to cause attacks. Association is not causation.</p>
</div></details>
""")

# 14 -----------------------------------------------------------------
rev("amostragem", "Amostragem e randomização",
    "Sampling and randomisation",
"""
<p class="lead">Dois sorteios diferentes sustentam quase tudo o que sabemos sobre tratamentos e populações: o sorteio de <em>quem entra</em> no estudo (amostragem) e o sorteio de <em>quem recebe o quê</em> (randomização). Servem a objetivos diferentes.</p>
<h3>População e amostra</h3>
<p>A <strong>população</strong> é o conjunto de pessoas (ou de unidades, como animais e culturas de células) que têm a característica que queremos estudar. O que define uma população é o que não varia entre os indivíduos: por exemplo, ter pressão alta. A pergunta da pesquisa é dirigida a essa população. Para saber se um novo anti-hipertensivo funciona, é preciso testá-lo em pessoas com pressão alta.</p>
<p>Não dá para testar em todas, então escolhemos uma <strong>amostra</strong>, qualquer subconjunto da população. Quando se estudam todos os elementos, temos um <em>censo</em>, o que quase nunca é viável. As amostras têm três vantagens: custam menos, dão resultado mais rápido e reduzem o risco (por exemplo, de procedimentos invasivos e efeitos colaterais). É possível tirar várias amostras diferentes da mesma população.</p>
<p>A amostra deve ser <strong>representativa</strong>: uma miniatura da população. Uma amostra que não representa bem a população é <strong>enviesada</strong>. Se quisermos conhecer hábitos de saúde dos adultos de uma cidade e entrevistarmos pessoas só na praça de alimentação de um shopping, é muito provável que a amostra nos leve a conclusões erradas.</p>
<h3>Técnicas de amostragem</h3>
<table class="data">
<thead><tr><th>Grupo</th><th>Técnicas</th></tr></thead>
<tbody>
<tr><th scope="row">Probabilística</th><td>Aleatória simples; estratificada</td></tr>
<tr><th scope="row">Semiprobabilística</th><td>Sistemática; por conglomerados; por cotas</td></tr>
<tr><th scope="row">Não probabilística</th><td>Por conveniência (voluntários)</td></tr>
</tbody></table>
<p>Na amostragem <strong>probabilística</strong>, todos têm a mesma chance de entrar na amostra e a seleção é aleatória. É a forma com maior chance de obter uma amostra representativa, e ela equilibra tanto os fatores que conhecemos como os que não conhecemos e poderiam influenciar o resultado. A desvantagem é prática: em grande parte dos estudos populacionais, é muito difícil, porque nunca é verdade que todos os indivíduos têm a mesma chance de ser sorteados.</p>
<ul>
<li><strong>Aleatória simples:</strong> o sorteio é feito na população inteira. Um fisioterapeuta quer entrevistar 5% dos 1.000 pacientes de sua clínica: sorteia 50, com um gerador de números aleatórios.</li>
<li><strong>Estratificada:</strong> a população é dividida em estratos (sexo, etnia, renda) e sorteia-se em cada estrato uma amostra proporcional ao seu tamanho. Garante que todos os estratos apareçam. Se 60% dos 1.000 pacientes são mulheres, a amostra de 50 terá 30 mulheres e 20 homens.</li>
<li><strong>Sistemática:</strong> os indivíduos são escolhidos por um sistema fixo. Uma nutricionista tem 200 pacientes com diabetes e quer uma amostra de 50: seleciona 1 a cada 4. Ordena a lista, sorteia um número entre os 4 primeiros (digamos, o 2) e segue de 4 em 4: 2, 6, 10, 14, e assim por diante.</li>
<li><strong>Por conglomerados:</strong> sorteiam-se grupos que já existem (escolas, asilos, academias) e estudam-se todos dentro deles. Um médico quer saber o uso de esteroides anabolizantes entre frequentadores de academias: sorteia 10 academias da cidade e entrevista todos os clientes.</li>
<li><strong>Por cotas:</strong> parecida com a estratificada, mas os elementos de cada cota não são sorteados: entram os primeiros que o pesquisador encontra e que cumprem o perfil. Entrevistar na rua 30 homens com mais de 50 anos e 20 mulheres com menos de 30 é um exemplo.</li>
<li><strong>Por conveniência:</strong> participam voluntários, ou os pacientes de um só lugar. É o caso dos estudos de pesquisa clínica, em que apenas voluntários podem participar. A amostra não representa toda a população.</li>
</ul>
<p>Alguns autores classificam a sistemática e a de conglomerados como probabilísticas. O importante é saber o que cada uma garante e o que não garante.</p>
<h3>Randomização: quem recebe o quê?</h3>
<p>Em um ensaio clínico, as pessoas são distribuídas por sorteio entre o grupo que recebe o tratamento e o que recebe o comparador (placebo ou o tratamento usual). O sorteio equilibra, em média, os fatores que conhecemos e os que não conhecemos: idade, gravidade, hábitos. Assim, uma diferença no resultado pode ser atribuída ao tratamento com mais segurança. O <strong>mascaramento</strong> (cegamento) evita que a expectativa de pacientes e profissionais influencie a avaliação.</p>
<p>Imagine um ensaio em que os médicos escolhessem quem recebe o novo medicamento. Se, sem querer, escolhessem os pacientes menos graves, o grupo do medicamento pareceria melhor mesmo que o remédio não fizesse nada. O sorteio tira essa escolha das mãos de quem avalia.</p>
<h3>Exercício 1</h3>
<p>Uma pesquisa de saúde publicada nas redes sociais recebeu 2.000 respostas. Uma amostra de 2.000 é grande. Ela representa a população do município?</p>
<details class="ans"><summary>Ver resposta comentada</summary><div class="ans__body">
<p>Não necessariamente. Quem responde pesquisa nas redes sociais tende a ser diferente de quem não responde: mais jovem, com acesso à internet, mais interessado no tema. Isso é <strong>viés de seleção</strong>, e o tamanho da amostra não o corrige. Uma amostra pequena sorteada com cuidado costuma representar melhor do que uma grande escolhida por quem se oferece.</p>
</div></details>
<h3>Exercício 2</h3>
<p>Classifique a técnica: (a) sortear 10 escolas e entrevistar todos os alunos delas; (b) incluir os voluntários internados no hospital Y; (c) escolher 1 prontuário a cada 5, a partir de um número sorteado; (d) em um bairro com 70% de adultos jovens e 30% de idosos, sortear a amostra dentro de cada grupo, em proporção.</p>
<details class="ans"><summary>Ver resposta comentada</summary><div class="ans__body">
<p>(a) por conglomerados (as escolas são os conglomerados); (b) por conveniência; (c) sistemática; (d) estratificada.</p>
</div></details>
<p class="note"><strong>Cuidado.</strong> Amostragem aleatória permite <em>generalizar</em>; randomização permite <em>comparar</em>. Um ensaio bem randomizado pode ter recrutado em um único hospital: o resultado vale para quem se parece com aquelas pessoas, e o efeito pode ser diferente em outras populações, por idade, comorbidades, região ou acesso a cuidados.</p>
""",
"""
<p class="lead">Two different draws underlie almost everything we know about treatments and populations: the draw of <em>who enters</em> the study (sampling) and the draw of <em>who receives what</em> (randomisation). They serve different goals.</p>
<h3>Population and sample</h3>
<p>The <strong>population</strong> is the set of people (or units, such as animals and cell cultures) that have the characteristic we want to study. What defines a population is what does not vary among individuals: for example, having high blood pressure. The research question is directed at that population. To find out whether a new antihypertensive works, it must be tested in people with high blood pressure.</p>
<p>We cannot test everyone, so we choose a <strong>sample</strong>, any subset of the population. When every element is studied, we have a <em>census</em>, which is almost never feasible. Samples have three advantages: they cost less, give results faster and reduce risk (for example, from invasive procedures and side effects). Several different samples can be drawn from the same population.</p>
<p>The sample should be <strong>representative</strong>: a miniature of the population. A sample that does not represent the population well is <strong>biased</strong>. If we want to know the health habits of the adults of a city and interview people only in a shopping-centre food court, the sample is very likely to lead us to wrong conclusions.</p>
<h3>Sampling techniques</h3>
<table class="data">
<thead><tr><th>Group</th><th>Techniques</th></tr></thead>
<tbody>
<tr><th scope="row">Probability</th><td>Simple random; stratified</td></tr>
<tr><th scope="row">Semi-probability</th><td>Systematic; cluster; quota</td></tr>
<tr><th scope="row">Non-probability</th><td>Convenience (volunteers)</td></tr>
</tbody></table>
<p>In <strong>probability</strong> sampling, everyone has the same chance of entering the sample and selection is random. It is the form with the best chance of producing a representative sample, and it balances both the factors we know and those we do not that could influence the result. The drawback is practical: in most population studies it is very hard, because it is never true that all individuals have the same chance of being drawn.</p>
<ul>
<li><strong>Simple random:</strong> the draw is made over the whole population. A physiotherapist wants to interview 5% of the 1,000 patients of the clinic: draws 50, with a random number generator.</li>
<li><strong>Stratified:</strong> the population is divided into strata (sex, ethnicity, income) and a sample proportional to its size is drawn within each stratum. It guarantees that every stratum appears. If 60% of the 1,000 patients are women, the sample of 50 will have 30 women and 20 men.</li>
<li><strong>Systematic:</strong> individuals are chosen by a fixed system. A nutritionist has 200 patients with diabetes and wants a sample of 50: selects 1 in every 4. She orders the list, draws a number among the first 4 (say, 2) and continues every 4: 2, 6, 10, 14, and so on.</li>
<li><strong>Cluster:</strong> groups that already exist (schools, care homes, gyms) are drawn and everyone within them is studied. A physician wants to know the use of anabolic steroids among gym-goers: draws 10 gyms in the city and interviews all their clients.</li>
<li><strong>Quota:</strong> similar to stratified, but the elements of each quota are not drawn: the first people the researcher meets who fit the profile enter. Interviewing 30 men over 50 and 20 women under 30 in the street is an example.</li>
<li><strong>Convenience:</strong> volunteers take part, or the patients of a single place. This is the case in clinical research studies, in which only volunteers can participate. The sample does not represent the whole population.</li>
</ul>
<p>Some authors classify systematic and cluster sampling as probability sampling. What matters is knowing what each one guarantees and what it does not.</p>
<h3>Randomisation: who receives what?</h3>
<p>In a clinical trial, people are assigned by lottery to the group that receives the treatment or to the one that receives the comparator (placebo or usual treatment). The draw balances, on average, the factors we know and those we do not: age, severity, habits. So a difference in the outcome can be attributed to the treatment with more confidence. <strong>Blinding</strong> prevents the expectations of patients and professionals from influencing the assessment.</p>
<p>Imagine a trial in which doctors chose who receives the new drug. If, without meaning to, they chose the less severe patients, the drug group would look better even if the drug did nothing. The draw takes that choice out of the hands of the people who assess.</p>
<h3>Exercise 1</h3>
<p>A health survey published on social media received 2,000 answers. A sample of 2,000 is large. Does it represent the population of the municipality?</p>
<details class="ans"><summary>See the commented answer</summary><div class="ans__body">
<p>Not necessarily. People who answer surveys on social media tend to differ from those who do not: younger, with internet access, more interested in the subject. This is <strong>selection bias</strong>, and sample size does not fix it. A small, carefully drawn sample often represents better than a large one chosen by those who volunteer.</p>
</div></details>
<h3>Exercise 2</h3>
<p>Classify the technique: (a) drawing 10 schools and interviewing all their pupils; (b) including volunteers admitted to hospital Y; (c) choosing 1 record in every 5, starting from a number drawn; (d) in a neighbourhood with 70% young adults and 30% older people, drawing the sample within each group, in proportion.</p>
<details class="ans"><summary>See the commented answer</summary><div class="ans__body">
<p>(a) cluster (the schools are the clusters); (b) convenience; (c) systematic; (d) stratified.</p>
</div></details>
<p class="note"><strong>Watch out.</strong> Random sampling lets us <em>generalise</em>; randomisation lets us <em>compare</em>. A well-randomised trial may have recruited in a single hospital: the result holds for people who resemble those participants, and the effect may differ in other populations, by age, comorbidities, region or access to care.</p>
""")

# 16 -----------------------------------------------------------------
rev("descritiva-numerica", "Tendência central, dispersão e normalidade",
    "Central tendency, dispersion and normality",
"""
<p class="lead">A análise descritiva resume os dados antes de qualquer teste. Para variáveis qualitativas, usa-se a distribuição de frequências, absoluta e relativa. Para variáveis quantitativas, precisamos de dois números: um que diga onde os valores estão (tendência central) e outro que diga o quanto se espalham (dispersão).</p>
<h3>Tendência central</h3>
<ul>
<li><strong>Média:</strong> soma dos valores dividida pelo número deles. É sensível a valores extremos. A média da amostra é representada por x̄ e estima a média da população, μ.</li>
<li><strong>Mediana:</strong> o valor do meio, depois de ordenar. Metade dos valores está abaixo dela e metade acima. Quase não é afetada por extremos.</li>
<li><strong>Moda:</strong> o valor mais frequente.</li>
</ul>
<p>Cuidado com a ideia de que a média separa a turma em duas metades iguais: se a nota média da turma é 7,2, não quer dizer que metade tirou menos que 7,2. Essa propriedade é da mediana.</p>
<h3>Exemplo resolvido: média e mediana</h3>
<p>A média de 2, 5, 8, 13, 14, 15, 20, 30, 46 e 47 é 200 ÷ 10 = 20. Se trocarmos o último valor por 207, a soma passa a 360 e a média a 36: um único valor extremo a quase dobrou. A mediana, nos dois casos, fica em (14 + 15) ÷ 2 = 14,5.</p>
<p>Para achar a mediana, ordenamos os dados. Com número ímpar de valores, é o do meio: em 2, 5, 9, 15, 21, 26, 31, 44, 50 (n = 9), é o 5º valor, 21. Com número par, é a média dos dois centrais: em 2, 5, 9, 15, 26, 31, 44, 50 (n = 8), é (15 + 26) ÷ 2 = 20,5.</p>
<p>A moda nem sempre representa a maioria. Em uma turma de 40 estudantes, 9 têm 160 cm, e essa é a moda. Mas 9 de 40 são apenas 22,5%: a maioria não tem 160 cm. Só seria a maioria se mais de 20 dos 40 tivessem essa altura.</p>
<h3>Dispersão</h3>
<ul>
<li><strong>Amplitude:</strong> o maior valor menos o menor.</li>
<li><strong>Variância (s²) e desvio padrão (s):</strong> medem o quanto os valores se afastam da média. Para uma amostra, divide-se por n − 1. O desvio padrão tem a mesma unidade dos dados (por exemplo, mmHg).</li>
<li><strong>Coeficiente de variação (CV):</strong> desvio padrão ÷ média × 100. É a dispersão relativa, sem unidade, e permite comparar variáveis de escalas diferentes.</li>
<li><strong>Intervalo interquartílico:</strong> os quartis dividem os dados ordenados em quatro partes. Q1 deixa 25% dos valores abaixo, Q2 é a mediana, e Q3 deixa 75% abaixo. O intervalo interquartílico vai de Q1 a Q3 e contém a metade central dos dados.</li>
</ul>
<h3>Exemplo resolvido: desvio padrão</h3>
<p>Pressão sistólica (mmHg) de sete pessoas (dados fictícios): 110, 120, 120, 125, 130, 135, 180.</p>
<div class="eq">Média = 920 ÷ 7 = 131,43<br>Mediana = 125 (o quarto valor)<br>Moda = 120<br>Amplitude = 180 − 110 = 70</div>
<p>Para o desvio padrão, subtraímos a média de cada valor, elevamos ao quadrado e somamos: a soma dos quadrados é 3.135,7. Dividimos por n − 1 = 6, o que dá 522,6, e tiramos a raiz quadrada.</p>
<div class="eq">DP = √(3.135,7 ÷ 6) = √522,6 = 22,86 mmHg</div>
<p>Se tirarmos o valor 180, a média cai para 123,33 e a mediana para 122,5. A média mudou 8 mmHg por causa de um único valor; a mediana mudou pouco.</p>
<h3>Aplicação clínica</h3>
<ul>
<li><strong>Variabilidade da glicemia:</strong> com um sensor que mede a glicose por 14 dias, o médico olha a média e o desvio padrão. Um paciente com 120 ± 42 mg/dL tem CV = 42 ÷ 120 × 100 = 35%. Uma meta de referência usada na prática é um CV abaixo de 36%, de modo que a glicemia está perto do limite da estabilidade.</li>
<li><strong>Hemograma:</strong> o VCM é a média do tamanho das hemácias; o RDW expressa a variação desse tamanho (anisocitose, quando está alto). Um é medida de tendência central e o outro, de dispersão.</li>
<li><strong>Valores de referência:</strong> se o exame tem distribuição normal, a faixa de referência costuma ser a média ± 2 desvios padrão, que contém cerca de 95% da população saudável. Se a distribuição não é normal, usam-se a mediana e os percentis 2,5 e 97,5.</li>
</ul>
<h3>Normalidade</h3>
<p>Uma distribuição normal (de Gauss) é simétrica, em forma de sino. Média, mediana e moda coincidem no centro, 50% dos valores ficam abaixo da média e 50% acima, e a curva abriga toda a população. Muitas medidas biológicas se aproximam dessa forma. A razão é que, quando vários fatores independentes atuam sobre uma mesma variável e seus efeitos se somam, a distribuição resultante é aproximadamente normal. Pense em 150 pães feitos pela mesma receita de 500 g: pequenas variações ao acaso na farinha, no leite, no fermento e na temperatura fazem uns pesarem um pouco mais e outros um pouco menos, e os pesos desenham um sino em torno de 500 g.</p>
<p>Para avaliar se os dados são normais, usamos o <strong>histograma</strong> e um <strong>teste de normalidade</strong> (Kolmogorov-Smirnov ou Shapiro-Wilk). O resultado define como apresentar os dados:</p>
<table class="data">
<thead><tr><th>Dados</th><th>Distribuição</th><th>Resumo</th></tr></thead>
<tbody>
<tr><th scope="row">Paramétricos</th><td>Simétrica, segue a curva normal</td><td>Média ± desvio padrão</td></tr>
<tr><th scope="row">Não paramétricos</th><td>Assimétrica, não segue a curva normal</td><td>Mediana (intervalo interquartílico, 25% a 75%)</td></tr>
</tbody></table>
<h3>Exercício 1</h3>
<p>A renda mensal de cinco pessoas é 1.500, 1.800, 2.000, 2.200 e 30.000 reais. Que medida resume melhor o "valor típico"?</p>
<details class="ans"><summary>Ver resposta comentada</summary><div class="ans__body">
<p>A média é (1.500 + 1.800 + 2.000 + 2.200 + 30.000) ÷ 5 = 7.500 reais, bem acima do que quatro das cinco pessoas ganham. A mediana é 2.000 reais, e descreve melhor o valor típico. Para variáveis assimétricas, como a renda, use a mediana e os quartis.</p>
</div></details>
<h3>Exercício 2</h3>
<p>Em uma turma de medicina, o peso corporal tem média de 65 kg e desvio padrão de 5 kg, e segue uma distribuição normal. Em que faixa de peso estão 68% e 95% da turma? E em uma disciplina com média 7,5 e desvio padrão 1,2, em que faixa de notas estão 68% da turma?</p>
<details class="ans"><summary>Ver resposta comentada</summary><div class="ans__body">
<p>Pela regra empírica, cerca de 68% ficam em média ± 1 DP, ou seja, entre 60 e 70 kg; cerca de 95% ficam em média ± 2 DP, entre 55 e 75 kg; e cerca de 99,7% ficam entre 50 e 80 kg. Para as notas, 68% estão entre 7,5 − 1,2 = 6,3 e 7,5 + 1,2 = 8,7.</p>
</div></details>
""",
"""
<p class="lead">Descriptive analysis summarises the data before any test. For qualitative variables, the frequency distribution is used, absolute and relative. For quantitative variables, we need two numbers: one that says where the values are (central tendency) and another that says how spread out they are (dispersion).</p>
<h3>Central tendency</h3>
<ul>
<li><strong>Mean:</strong> sum of the values divided by their number. It is sensitive to extreme values. The sample mean is written x̄ and estimates the population mean, μ.</li>
<li><strong>Median:</strong> the middle value after sorting. Half the values lie below it and half above. It is hardly affected by extremes.</li>
<li><strong>Mode:</strong> the most frequent value.</li>
</ul>
<p>Beware of the idea that the mean splits the class into two equal halves: if the class's mean mark is 7.2, it does not mean that half scored below 7.2. That property belongs to the median.</p>
<h3>Worked example: mean and median</h3>
<p>The mean of 2, 5, 8, 13, 14, 15, 20, 30, 46 and 47 is 200 ÷ 10 = 20. If we replace the last value with 207, the sum becomes 360 and the mean 36: a single extreme value almost doubled it. The median, in both cases, stays at (14 + 15) ÷ 2 = 14.5.</p>
<p>To find the median, we sort the data. With an odd number of values it is the middle one: in 2, 5, 9, 15, 21, 26, 31, 44, 50 (n = 9), it is the 5th value, 21. With an even number, it is the mean of the two central ones: in 2, 5, 9, 15, 26, 31, 44, 50 (n = 8), it is (15 + 26) ÷ 2 = 20.5.</p>
<p>The mode does not always represent the majority. In a class of 40 students, 9 are 160 cm tall, and that is the mode. But 9 of 40 is only 22.5%: most are not 160 cm. It would be the majority only if more than 20 of the 40 had that height.</p>
<h3>Dispersion</h3>
<ul>
<li><strong>Range:</strong> the largest value minus the smallest.</li>
<li><strong>Variance (s²) and standard deviation (s):</strong> measure how far values lie from the mean. For a sample, we divide by n − 1. The standard deviation has the same unit as the data (for example, mmHg).</li>
<li><strong>Coefficient of variation (CV):</strong> standard deviation ÷ mean × 100. It is relative dispersion, unitless, and allows comparing variables on different scales.</li>
<li><strong>Interquartile range:</strong> quartiles divide the sorted data into four parts. Q1 leaves 25% of values below, Q2 is the median, and Q3 leaves 75% below. The interquartile range goes from Q1 to Q3 and contains the central half of the data.</li>
</ul>
<h3>Worked example: standard deviation</h3>
<p>Systolic pressure (mmHg) of seven people (fictional data): 110, 120, 120, 125, 130, 135, 180.</p>
<div class="eq">Mean = 920 ÷ 7 = 131.43<br>Median = 125 (the fourth value)<br>Mode = 120<br>Range = 180 − 110 = 70</div>
<p>For the standard deviation, we subtract the mean from each value, square the result and add them up: the sum of squares is 3,135.7. We divide by n − 1 = 6, which gives 522.6, and take the square root.</p>
<div class="eq">SD = √(3,135.7 ÷ 6) = √522.6 = 22.86 mmHg</div>
<p>If we remove the value 180, the mean falls to 123.33 and the median to 122.5. The mean changed by 8 mmHg because of one value; the median changed little.</p>
<h3>Clinical application</h3>
<ul>
<li><strong>Glucose variability:</strong> with a sensor that measures glucose for 14 days, the physician looks at the mean and the standard deviation. A patient with 120 ± 42 mg/dL has CV = 42 ÷ 120 × 100 = 35%. A reference target used in practice is a CV below 36%, so the glucose is close to the limit of stability.</li>
<li><strong>Blood count:</strong> MCV is the mean size of red blood cells; RDW expresses the variation in that size (anisocytosis, when high). One is a measure of central tendency and the other of dispersion.</li>
<li><strong>Reference values:</strong> if a test has a normal distribution, the reference range is usually the mean ± 2 standard deviations, which contains about 95% of the healthy population. If the distribution is not normal, the median and the 2.5th and 97.5th percentiles are used.</li>
</ul>
<h3>Normality</h3>
<p>A normal (Gaussian) distribution is symmetric, bell-shaped. Mean, median and mode coincide at the centre, 50% of values lie below the mean and 50% above, and the curve holds the whole population. Many biological measures come close to this shape. The reason is that, when several independent factors act on one variable and their effects add up, the resulting distribution is approximately normal. Think of 150 loaves made with the same 500 g recipe: small random variations in flour, milk, yeast and temperature make some weigh a little more and others a little less, and the weights draw a bell around 500 g.</p>
<p>To assess whether data are normal, we use the <strong>histogram</strong> and a <strong>normality test</strong> (Kolmogorov-Smirnov or Shapiro-Wilk). The result defines how to present the data:</p>
<table class="data">
<thead><tr><th>Data</th><th>Distribution</th><th>Summary</th></tr></thead>
<tbody>
<tr><th scope="row">Parametric</th><td>Symmetric, follows the normal curve</td><td>Mean ± standard deviation</td></tr>
<tr><th scope="row">Non-parametric</th><td>Skewed, does not follow the normal curve</td><td>Median (interquartile range, 25% to 75%)</td></tr>
</tbody></table>
<h3>Exercise 1</h3>
<p>The monthly income of five people is 1,500, 1,800, 2,000, 2,200 and 30,000 reais. Which measure best summarises the "typical value"?</p>
<details class="ans"><summary>See the commented answer</summary><div class="ans__body">
<p>The mean is (1,500 + 1,800 + 2,000 + 2,200 + 30,000) ÷ 5 = 7,500 reais, far above what four of the five people earn. The median is 2,000 reais and describes the typical value better. For skewed variables, such as income, use the median and quartiles.</p>
</div></details>
<h3>Exercise 2</h3>
<p>In a medical school class, body weight has a mean of 65 kg and a standard deviation of 5 kg, and follows a normal distribution. In what weight range are 68% and 95% of the class? And in a course with mean mark 7.5 and standard deviation 1.2, in what range of marks are 68% of the class?</p>
<details class="ans"><summary>See the commented answer</summary><div class="ans__body">
<p>By the empirical rule, about 68% lie within mean ± 1 SD, that is, between 60 and 70 kg; about 95% lie within mean ± 2 SD, between 55 and 75 kg; and about 99.7% lie between 50 and 80 kg. For the marks, 68% are between 7.5 − 1.2 = 6.3 and 7.5 + 1.2 = 8.7.</p>
</div></details>
""")

# 19 -----------------------------------------------------------------
rev("pressao-arterial", "Dinâmica da pressão arterial e normalidade na prática",
    "Blood pressure activity and normality in practice",
"""
<p class="note"><strong>Versão provisória.</strong> O texto abaixo usa os exemplos e a atividade de normalidade com dados das turmas. O roteiro da dinâmica de pressão arterial propriamente dita [por exemplo, a comparação entre medidas no início e no fim da aula] ainda precisa ser confirmado com o professor.</p>
<p class="lead">Na prática, a pergunta é: estes dados são normais? A resposta decide como resumi-los. Vale olhar o histograma, calcular média, mediana e desvio padrão, e comparar.</p>
<h3>Exemplo 1: pressão sistólica de 113 homens</h3>
<p>Em uma amostra de 113 homens, a média da pressão sistólica foi 123,6 mmHg, o desvio padrão foi 12,9 mmHg e a mediana foi 123,0 mmHg. O histograma tem a forma de um sino, e a média e a mediana praticamente coincidem. Esses são os sinais de uma distribuição aproximadamente normal. Resumimos com média ± desvio padrão, e o coeficiente de variação é 12,9 ÷ 123,6 × 100 = 10,4%.</p>
<h3>Exemplo 2: tempo de internação</h3>
<p>Em um banco de 12.928 internações de pelo menos um dia, a média do tempo de permanência foi 4,3 dias, o desvio padrão foi 4,9 dias e a mediana foi 2 dias. O histograma tem uma cauda longa à direita: a maioria fica pouco tempo, e poucos ficam muito. Aqui a média engana, porque é puxada pelos casos longos, e o desvio padrão é maior que a própria média (um sinal clássico de assimetria). A mediana de 2 dias descreve melhor o paciente típico, e o resumo apropriado é a mediana com o intervalo interquartílico.</p>
<h3>Atividade com os dados da turma</h3>
<ol class="steps">
<li>Reúna os dados da turma (por exemplo, idade, altura e peso) em uma planilha.</li>
<li>Desenhe o histograma de cada variável e observe a forma.</li>
<li>Calcule média, mediana e desvio padrão e compare.</li>
<li>Aplique um teste de normalidade (Shapiro-Wilk).</li>
<li>Escolha o resumo adequado: média e desvio padrão, ou mediana e intervalo interquartílico.</li>
</ol>
<p>Em geral, a idade de uma turma de graduação se concentra em uma faixa estreita, com alguns alunos mais velhos, e forma uma distribuição assimétrica. A altura costuma ser a variável que mais se aproxima do sino.</p>
<h3>Exercício 1</h3>
<p>Um exame tem distribuição normal na população saudável, com média 100 e desvio padrão 15. Qual é a faixa de referência (média ± 2 desvios padrão)? Que proporção de pessoas saudáveis fica fora dela?</p>
<details class="ans"><summary>Ver resposta comentada</summary><div class="ans__body">
<p>100 − 2 × 15 = 70 até 100 + 2 × 15 = 130. Cerca de 95% das pessoas saudáveis ficam dentro desse intervalo, e cerca de 5% ficam fora, 2,5% abaixo e 2,5% acima. Estar fora da faixa é raro, mas nada tem de anormal em ser raro: cinco entre cem saudáveis ficam de fora.</p>
</div></details>
<h3>Exercício 2</h3>
<p>Uma pessoa mediu 142 mmHg em uma única consulta. Dá para concluir que ela tem hipertensão?</p>
<details class="ans"><summary>Ver resposta comentada</summary><div class="ans__body">
<p>Não só com isso. Uma medida isolada reúne a variação entre pessoas, a variação do dia e o erro de medida. Para o diagnóstico, as diretrizes vigentes pedem medidas repetidas, em ocasiões diferentes e em condições adequadas. O valor de 142 é um sinal para investigar, não um diagnóstico.</p>
</div></details>
""",
"""
<p class="note"><strong>Provisional version.</strong> The text below uses the examples and the normality activity with class data. The script of the blood pressure activity itself [for example, comparing measurements at the start and at the end of the class] still needs to be confirmed with the professor.</p>
<p class="lead">In practice the question is: are these data normal? The answer decides how to summarise them. It is worth looking at the histogram, calculating mean, median and standard deviation, and comparing.</p>
<h3>Example 1: systolic pressure of 113 men</h3>
<p>In a sample of 113 men, the mean systolic pressure was 123.6 mmHg, the standard deviation was 12.9 mmHg and the median was 123.0 mmHg. The histogram is bell-shaped, and mean and median practically coincide. These are the signs of an approximately normal distribution. We summarise with mean ± standard deviation, and the coefficient of variation is 12.9 ÷ 123.6 × 100 = 10.4%.</p>
<h3>Example 2: length of hospital stay</h3>
<p>In a database of 12,928 admissions of at least one day, mean length of stay was 4.3 days, the standard deviation was 4.9 days and the median was 2 days. The histogram has a long right tail: most stay briefly, and a few stay a long time. Here the mean misleads, because it is pulled by long stays, and the standard deviation is larger than the mean itself (a classic sign of skewness). The median of 2 days describes the typical patient better, and the appropriate summary is the median with the interquartile range.</p>
<h3>Activity with the class data</h3>
<ol class="steps">
<li>Gather the class's data (for example age, height and weight) in a spreadsheet.</li>
<li>Draw the histogram of each variable and observe its shape.</li>
<li>Calculate mean, median and standard deviation and compare.</li>
<li>Apply a normality test (Shapiro-Wilk).</li>
<li>Choose the right summary: mean and standard deviation, or median and interquartile range.</li>
</ol>
<p>In general, the age of an undergraduate class is concentrated in a narrow band, with a few older students, and forms a skewed distribution. Height is usually the variable that comes closest to the bell.</p>
<h3>Exercise 1</h3>
<p>A test has a normal distribution in the healthy population, with mean 100 and standard deviation 15. What is the reference range (mean ± 2 standard deviations)? What proportion of healthy people falls outside it?</p>
<details class="ans"><summary>See the commented answer</summary><div class="ans__body">
<p>100 − 2 × 15 = 70 up to 100 + 2 × 15 = 130. About 95% of healthy people fall within this interval, and about 5% fall outside, 2.5% below and 2.5% above. Being outside the range is rare, but there is nothing abnormal about being rare: five in a hundred healthy people fall outside.</p>
</div></details>
<h3>Exercise 2</h3>
<p>A person measured 142 mmHg at a single visit. Can we conclude that they have hypertension?</p>
<details class="ans"><summary>See the commented answer</summary><div class="ans__body">
<p>Not from this alone. A single measurement combines variation between people, variation over the day and measurement error. For diagnosis, current guidelines call for repeated measurements, on different occasions and under proper conditions. The value of 142 is a signal to investigate, not a diagnosis.</p>
</div></details>
""")
