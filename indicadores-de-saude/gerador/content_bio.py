# Conteúdo da Parte 2: Bioestatística. Números dos exemplos conferidos em código.
# Marcadores especiais substituídos pelo gerador: {{FIG_NORMAL}} e {{FIG_IC}}.

BIO = []

def add(id_, title_pt, title_en, pt, en, suggested=False):
    BIO.append(dict(id=id_, title=(title_pt, title_en), pt=pt, en=en, suggested=suggested))

# 13 -----------------------------------------------------------------
add("definicao", "Aplicações e definição de bioestatística",
    "Applications and definition of biostatistics",
"""
<p class="lead">Bioestatística é o ramo da estatística que coleta, organiza, resume e interpreta dados de saúde e de biologia, e diz quanta incerteza existe em cada conclusão.</p>
<h3>Para que serve</h3>
<ul>
<li>Saber se um medicamento ou uma intervenção funciona, e o quanto.</li>
<li>Avaliar a qualidade de um exame de diagnóstico.</li>
<li>Planejar um estudo: quantas pessoas incluir e como escolhê-las.</li>
<li>Ler com senso crítico os artigos que justificam uma conduta.</li>
<li>Acompanhar indicadores de saúde de uma população.</li>
</ul>
<h3>Descritiva e inferencial</h3>
<p>A <strong>estatística descritiva</strong> resume os dados que temos: médias, proporções, tabelas, gráficos. A <strong>estatística inferencial</strong> usa uma amostra para tirar conclusões sobre uma população maior, e mede a incerteza dessas conclusões.</p>
<h3>Exemplo resolvido</h3>
<p>Em um estudo fictício com 40 pessoas, 20 receberam um medicamento anti-hipertensivo e 20 receberam placebo. Ao final, a pressão sistólica caiu em média 8 mmHg no grupo do medicamento e 3 mmHg no grupo placebo.</p>
<div class="eq">Diferença observada: 8 − 3 = 5 mmHg</div>
<p>Descrever os dois grupos é estatística descritiva. A pergunta inferencial é outra: uma diferença de 5 mmHg em 40 pessoas é maior do que o acaso costuma produzir? Se o estudo fosse repetido com outras 40 pessoas, o resultado seria parecido? Os próximos tópicos dão as ferramentas para responder.</p>
<h3>Exercício</h3>
<p>Classifique cada afirmação como descritiva ou inferencial: (a) "a idade média dos 200 pacientes deste ambulatório é 54 anos"; (b) "a idade média de todos os pacientes com esta doença no Brasil está entre 52 e 56 anos"; (c) "30% dos participantes tiveram efeito colateral".</p>
<details class="ans"><summary>Ver resposta comentada</summary><div class="ans__body">
<p>(a) descritiva: resume os dados que temos. (b) inferencial: parte de uma amostra para dizer algo sobre uma população maior, e traz a incerteza em forma de intervalo. (c) descritiva, se falar só dos participantes do estudo; seria inferencial se fosse apresentada como estimativa para todos os pacientes.</p>
</div></details>
""",
"""
<p class="lead">Biostatistics is the branch of statistics that collects, organises, summarises and interprets health and biological data, and tells how much uncertainty there is in each conclusion.</p>
<h3>What it is for</h3>
<ul>
<li>Knowing whether a drug or an intervention works, and by how much.</li>
<li>Assessing the quality of a diagnostic test.</li>
<li>Planning a study: how many people to include and how to choose them.</li>
<li>Reading critically the articles that justify a clinical decision.</li>
<li>Monitoring the health indicators of a population.</li>
</ul>
<h3>Descriptive and inferential</h3>
<p><strong>Descriptive statistics</strong> summarise the data we have: means, proportions, tables, charts. <strong>Inferential statistics</strong> use a sample to draw conclusions about a larger population, and measure the uncertainty of those conclusions.</p>
<h3>Worked example</h3>
<p>In a fictional study with 40 people, 20 received an antihypertensive drug and 20 received placebo. At the end, systolic blood pressure fell by 8 mmHg on average in the drug group and 3 mmHg in the placebo group.</p>
<div class="eq">Observed difference: 8 − 3 = 5 mmHg</div>
<p>Describing the two groups is descriptive statistics. The inferential question is different: is a 5 mmHg difference in 40 people larger than chance usually produces? If the study were repeated with another 40 people, would the result be similar? The next topics give the tools to answer.</p>
<h3>Exercise</h3>
<p>Classify each statement as descriptive or inferential: (a) "the mean age of the 200 patients in this clinic is 54 years"; (b) "the mean age of all patients with this disease in Brazil is between 52 and 56 years"; (c) "30% of participants had a side effect".</p>
<details class="ans"><summary>See the commented answer</summary><div class="ans__body">
<p>(a) descriptive: it summarises the data we have. (b) inferential: it starts from a sample to say something about a larger population, and expresses the uncertainty as an interval. (c) descriptive, if it speaks only of the study participants; it would be inferential if presented as an estimate for all patients.</p>
</div></details>
""")

# 14 (sugerido) ------------------------------------------------------
add("amostragem", "Amostragem e randomização",
    "Sampling and randomisation",
"""
<p class="lead">Dois sorteios diferentes sustentam quase tudo o que sabemos sobre tratamentos e populações: o sorteio de <em>quem entra</em> no estudo (amostragem) e o sorteio de <em>quem recebe o quê</em> (randomização). Servem a objetivos diferentes.</p>
<h3>Amostragem: de quem estamos falando?</h3>
<p>A <strong>população</strong> é o grupo sobre o qual queremos falar; a <strong>amostra</strong> é a parte dele que de fato observamos. Se cada pessoa da população tiver uma chance conhecida de ser escolhida, a amostra tende a se parecer com a população e podemos generalizar.</p>
<ul>
<li><strong>Aleatória simples:</strong> todos têm a mesma chance, como em um sorteio.</li>
<li><strong>Estratificada:</strong> separamos grupos (por exemplo, sexo ou região) e sorteamos dentro de cada um, para garantir que todos apareçam.</li>
<li><strong>Por conglomerados:</strong> sorteamos blocos inteiros, como escolas ou unidades de saúde, e estudamos todos dentro deles.</li>
</ul>
<h3>Randomização: quem recebe o quê?</h3>
<p>Em um ensaio clínico, as pessoas são distribuídas por sorteio entre o grupo que recebe o tratamento e o que recebe o comparador (placebo ou o tratamento usual). O sorteio equilibra, em média, os fatores que conhecemos e os que não conhecemos: idade, gravidade, hábitos. Assim, uma diferença no resultado pode ser atribuída ao tratamento com mais segurança. O <strong>mascaramento</strong> (cegamento) evita que a expectativa de pacientes e profissionais influencie a avaliação.</p>
<h3>Exemplo resolvido</h3>
<p>Uma lista tem 1.000 pessoas e queremos uma amostra de 100. Na amostragem aleatória simples, cada pessoa tem 100 ÷ 1.000 = 10% de chance. Se 60% da lista são mulheres e queremos garantir essa proporção, a amostra estratificada traz 60 mulheres e 40 homens.</p>
<p>Agora imagine um ensaio em que os médicos escolhessem quem recebe o novo medicamento. Se, sem querer, escolhessem os pacientes menos graves, o grupo do medicamento pareceria melhor mesmo que o remédio não fizesse nada. O sorteio tira essa escolha das mãos de quem avalia.</p>
<h3>Exercício</h3>
<p>Uma pesquisa de saúde publicada nas redes sociais recebeu 2.000 respostas. Uma amostra de 2.000 é grande. Ela representa a população do município?</p>
<details class="ans"><summary>Ver resposta comentada</summary><div class="ans__body">
<p>Não necessariamente. Quem responde pesquisa nas redes sociais tende a ser diferente de quem não responde: mais jovem, com acesso à internet, mais interessado no tema. Isso é <strong>viés de seleção</strong>, e o tamanho da amostra não o corrige. Uma amostra pequena sorteada com cuidado costuma representar melhor do que uma grande escolhida por quem se oferece.</p>
</div></details>
<p class="note"><strong>Cuidado.</strong> Amostragem aleatória permite <em>generalizar</em>; randomização permite <em>comparar</em>. Um ensaio bem randomizado pode ter feito sua inclusão em um único hospital: o resultado vale para quem se parece com aquelas pessoas, e o efeito pode ser diferente em outras populações, por idade, comorbidades, região ou acesso a cuidados.</p>
""",
"""
<p class="lead">Two different draws underlie almost everything we know about treatments and populations: the draw of <em>who enters</em> the study (sampling) and the draw of <em>who receives what</em> (randomisation). They serve different goals.</p>
<h3>Sampling: who are we talking about?</h3>
<p>The <strong>population</strong> is the group we want to speak about; the <strong>sample</strong> is the part of it we actually observe. If every person in the population has a known chance of being chosen, the sample tends to resemble the population and we can generalise.</p>
<ul>
<li><strong>Simple random:</strong> everyone has the same chance, as in a lottery.</li>
<li><strong>Stratified:</strong> we separate groups (for example sex or region) and draw within each one, to make sure all appear.</li>
<li><strong>Cluster:</strong> we draw whole blocks, such as schools or health units, and study everyone inside them.</li>
</ul>
<h3>Randomisation: who receives what?</h3>
<p>In a clinical trial, people are assigned by lottery to the group that receives the treatment or to the one that receives the comparator (placebo or usual treatment). The draw balances, on average, the factors we know and those we do not: age, severity, habits. So a difference in the outcome can be attributed to the treatment with more confidence. <strong>Blinding</strong> prevents the expectations of patients and professionals from influencing the assessment.</p>
<h3>Worked example</h3>
<p>A list has 1,000 people and we want a sample of 100. In simple random sampling, each person has 100 ÷ 1,000 = 10% chance. If 60% of the list are women and we want to guarantee that proportion, the stratified sample includes 60 women and 40 men.</p>
<p>Now imagine a trial in which doctors chose who receives the new drug. If, without meaning to, they chose the less severe patients, the drug group would look better even if the drug did nothing. The draw takes that choice out of the hands of the people who assess.</p>
<h3>Exercise</h3>
<p>A health survey published on social media received 2,000 answers. A sample of 2,000 is large. Does it represent the population of the municipality?</p>
<details class="ans"><summary>See the commented answer</summary><div class="ans__body">
<p>Not necessarily. People who answer surveys on social media tend to differ from those who do not: younger, with internet access, more interested in the subject. This is <strong>selection bias</strong>, and sample size does not fix it. A small, carefully drawn sample often represents better than a large one chosen by those who volunteer.</p>
</div></details>
<p class="note"><strong>Watch out.</strong> Random sampling lets us <em>generalise</em>; randomisation lets us <em>compare</em>. A well-randomised trial may have recruited in a single hospital: the result holds for people who resemble those participants, and the effect may differ in other populations, by age, comorbidities, region or access to care.</p>
""", suggested=True)

# 15 -----------------------------------------------------------------
add("variaveis", "Tipos de variáveis",
    "Types of variables",
"""
<p class="lead">O tipo de variável decide como resumir os dados, que gráfico usar e que teste aplicar. Por isso a primeira pergunta diante de uma coluna de dados é: que tipo de variável é esta?</p>
<table class="data">
<thead><tr><th>Tipo</th><th>Exemplos</th><th>Como resumir</th></tr></thead>
<tbody>
<tr><th scope="row">Qualitativa nominal</th><td>Tipo sanguíneo, sexo, cor ou raça, município</td><td>Contagem e proporção; gráfico de barras</td></tr>
<tr><th scope="row">Qualitativa ordinal</th><td>Estágio da doença (I a IV), escolaridade, grau de satisfação</td><td>Contagem e proporção, respeitando a ordem; mediana</td></tr>
<tr><th scope="row">Quantitativa discreta</th><td>Número de consultas, de filhos, de internações</td><td>Média ou mediana; barras ou histograma</td></tr>
<tr><th scope="row">Quantitativa contínua</th><td>Pressão arterial, peso, glicemia, tempo</td><td>Média e desvio padrão, ou mediana e quartis; histograma e boxplot</td></tr>
</tbody></table>
<p>As variáveis qualitativas dizem a <em>categoria</em>; as quantitativas dizem <em>quanto</em>. Nas ordinais, as categorias têm ordem, mas a distância entre elas não é conhecida: a diferença entre o estágio I e o II não é igual à diferença entre o III e o IV.</p>
<h3>Exemplo resolvido</h3>
<p>Em uma ficha de atendimento, a variável "pressão sistólica" (em mmHg) é quantitativa contínua: faz sentido calcular média e desvio padrão. A variável "pressão classificada em normal, pré-hipertensão e hipertensão" é ordinal: contamos quantas pessoas há em cada categoria. É a mesma informação em duas formas, e a forma limita o que podemos calcular.</p>
<h3>Exercício</h3>
<p>Classifique: (a) número de filhos; (b) tipo sanguíneo; (c) estágio do câncer, de I a IV; (d) temperatura corporal; (e) código do município, com números.</p>
<details class="ans"><summary>Ver resposta comentada</summary><div class="ans__body">
<p>(a) quantitativa discreta; (b) qualitativa nominal; (c) qualitativa ordinal; (d) quantitativa contínua; (e) qualitativa nominal, apesar dos números: o código identifica o município, e somar ou tirar a média de códigos não faz sentido.</p>
</div></details>
<p class="note"><strong>Cuidado.</strong> Ter números na coluna não torna a variável quantitativa. Pergunte sempre se a soma ou a média tem sentido.</p>
""",
"""
<p class="lead">The type of variable decides how to summarise the data, which chart to use and which test to apply. So the first question when facing a column of data is: what type of variable is this?</p>
<table class="data">
<thead><tr><th>Type</th><th>Examples</th><th>How to summarise</th></tr></thead>
<tbody>
<tr><th scope="row">Qualitative nominal</th><td>Blood type, sex, race or colour, municipality</td><td>Count and proportion; bar chart</td></tr>
<tr><th scope="row">Qualitative ordinal</th><td>Disease stage (I to IV), schooling, satisfaction level</td><td>Count and proportion, respecting the order; median</td></tr>
<tr><th scope="row">Quantitative discrete</th><td>Number of visits, children, admissions</td><td>Mean or median; bars or histogram</td></tr>
<tr><th scope="row">Quantitative continuous</th><td>Blood pressure, weight, blood glucose, time</td><td>Mean and standard deviation, or median and quartiles; histogram and boxplot</td></tr>
</tbody></table>
<p>Qualitative variables tell the <em>category</em>; quantitative ones tell <em>how much</em>. In ordinal variables the categories have an order, but the distance between them is unknown: the difference between stage I and II is not equal to the difference between III and IV.</p>
<h3>Worked example</h3>
<p>On a clinic form, the variable "systolic pressure" (in mmHg) is quantitative continuous: it makes sense to calculate mean and standard deviation. The variable "pressure classified as normal, pre-hypertension and hypertension" is ordinal: we count how many people are in each category. It is the same information in two forms, and the form limits what we can calculate.</p>
<h3>Exercise</h3>
<p>Classify: (a) number of children; (b) blood type; (c) cancer stage, I to IV; (d) body temperature; (e) municipality code, written as numbers.</p>
<details class="ans"><summary>See the commented answer</summary><div class="ans__body">
<p>(a) quantitative discrete; (b) qualitative nominal; (c) qualitative ordinal; (d) quantitative continuous; (e) qualitative nominal, despite the numbers: the code identifies the municipality, and adding or averaging codes makes no sense.</p>
</div></details>
<p class="note"><strong>Watch out.</strong> Having numbers in the column does not make the variable quantitative. Always ask whether the sum or the mean makes sense.</p>
""")

# 16 -----------------------------------------------------------------
add("descritiva-numerica", "Tendência central, dispersão e normalidade",
    "Central tendency, dispersion and normality",
"""
<p class="lead">Para resumir uma variável quantitativa, precisamos de dois números: um que diga onde os valores estão (tendência central) e outro que diga o quanto eles se espalham (dispersão).</p>
<h3>Medidas</h3>
<ul>
<li><strong>Média:</strong> soma dos valores dividida pelo número deles. Sensível a valores extremos.</li>
<li><strong>Mediana:</strong> o valor do meio, depois de ordenar. Pouco afetada por extremos.</li>
<li><strong>Moda:</strong> o valor mais frequente.</li>
<li><strong>Amplitude:</strong> maior valor menos o menor.</li>
<li><strong>Desvio padrão (DP):</strong> o quanto os valores se afastam da média, em média. Na amostra, usa-se n − 1 no denominador.</li>
</ul>
<h3>Exemplo resolvido</h3>
<p>Pressão sistólica (mmHg) de sete pessoas (dados fictícios): 110, 120, 120, 125, 130, 135, 180.</p>
<div class="eq">Média = 920 ÷ 7 = 131,43<br>Mediana = 125 (o quarto valor)<br>Moda = 120<br>Amplitude = 180 − 110 = 70</div>
<p>Para o desvio padrão, subtraímos a média de cada valor, elevamos ao quadrado e somamos: a soma dos quadrados é 3.135,7. Dividimos por n − 1 = 6, o que dá 522,6, e tiramos a raiz quadrada.</p>
<div class="eq">DP = √(3.135,7 ÷ 6) = √522,6 = 22,86 mmHg</div>
<p>Se tirarmos o valor 180, a média cai para 123,33 e a mediana para 122,5. A média mudou 8 mmHg por causa de um único valor; a mediana mudou pouco.</p>
<h3>Normalidade</h3>
<p>Uma variável tem distribuição <strong>normal</strong> quando o histograma tem forma de sino, simétrica, com média e mediana próximas. Muitas medidas biológicas, como a pressão em adultos saudáveis, se aproximam disso. Outras são assimétricas: renda, tempo de internação, número de consultas. Para avaliar, olhamos o histograma e um gráfico de quantis (QQ-plot) e, às vezes, usamos um teste como o de Shapiro-Wilk. Os testes têm limitações: em amostras pequenas quase nunca rejeitam a normalidade, e em amostras enormes rejeitam desvios sem importância. O olhar crítico sobre os gráficos continua necessário.</p>
<h3>Exercício</h3>
<p>A renda mensal de cinco pessoas é 1.500, 1.800, 2.000, 2.200 e 30.000 reais. Que medida resume melhor o "valor típico"?</p>
<details class="ans"><summary>Ver resposta comentada</summary><div class="ans__body">
<p>A média é (1.500 + 1.800 + 2.000 + 2.200 + 30.000) ÷ 5 = 7.500 reais, bem acima do que quatro das cinco pessoas ganham. A mediana é 2.000 reais, e descreve melhor o valor típico. Para variáveis assimétricas, como a renda, use a mediana e os quartis.</p>
</div></details>
""",
"""
<p class="lead">To summarise a quantitative variable we need two numbers: one that says where the values are (central tendency) and another that says how spread out they are (dispersion).</p>
<h3>Measures</h3>
<ul>
<li><strong>Mean:</strong> sum of the values divided by their number. Sensitive to extreme values.</li>
<li><strong>Median:</strong> the middle value after sorting. Little affected by extremes.</li>
<li><strong>Mode:</strong> the most frequent value.</li>
<li><strong>Range:</strong> largest value minus smallest.</li>
<li><strong>Standard deviation (SD):</strong> how far the values lie from the mean, on average. For a sample, n − 1 is used in the denominator.</li>
</ul>
<h3>Worked example</h3>
<p>Systolic pressure (mmHg) of seven people (fictional data): 110, 120, 120, 125, 130, 135, 180.</p>
<div class="eq">Mean = 920 ÷ 7 = 131.43<br>Median = 125 (the fourth value)<br>Mode = 120<br>Range = 180 − 110 = 70</div>
<p>For the standard deviation, we subtract the mean from each value, square the result and add them up: the sum of squares is 3,135.7. We divide by n − 1 = 6, which gives 522.6, and take the square root.</p>
<div class="eq">SD = √(3,135.7 ÷ 6) = √522.6 = 22.86 mmHg</div>
<p>If we remove the value 180, the mean falls to 123.33 and the median to 122.5. The mean changed by 8 mmHg because of one value; the median changed little.</p>
<h3>Normality</h3>
<p>A variable has a <strong>normal</strong> distribution when the histogram is bell-shaped and symmetric, with mean and median close together. Many biological measures, such as blood pressure in healthy adults, come close to this. Others are skewed: income, length of hospital stay, number of visits. To assess, we look at the histogram and a quantile plot (QQ-plot) and sometimes use a test such as Shapiro-Wilk. Tests have limits: in small samples they almost never reject normality, and in huge samples they reject trivial departures. A critical look at the plots is still needed.</p>
<h3>Exercise</h3>
<p>The monthly income of five people is 1,500, 1,800, 2,000, 2,200 and 30,000 reais. Which measure best summarises the "typical value"?</p>
<details class="ans"><summary>See the commented answer</summary><div class="ans__body">
<p>The mean is (1,500 + 1,800 + 2,000 + 2,200 + 30,000) ÷ 5 = 7,500 reais, far above what four of the five people earn. The median is 2,000 reais and describes the typical value better. For skewed variables, such as income, use the median and quartiles.</p>
</div></details>
""")

# 17 -----------------------------------------------------------------
add("hipoteses-erros", "Tipos de hipóteses e erros tipo I e II",
    "Types of hypotheses and type I and II errors",
"""
<p class="lead">Um teste estatístico começa por duas hipóteses. A decisão que ele ajuda a tomar pode estar certa ou errada, e há dois tipos de erro.</p>
<h3>Hipóteses</h3>
<ul>
<li><strong>Hipótese nula (H<sub>0</sub>):</strong> não há diferença nem efeito. É o ponto de partida.</li>
<li><strong>Hipótese alternativa (H<sub>1</sub>):</strong> há diferença ou efeito. Pode ser <em>bilateral</em> (o efeito pode ir para qualquer lado) ou <em>unilateral</em> (só em um sentido, definido antes de ver os dados).</li>
</ul>
<h3>Os dois erros</h3>
<table class="data">
<thead><tr><th></th><th>Na realidade, H<sub>0</sub> é verdadeira (não há efeito)</th><th>Na realidade, H<sub>0</sub> é falsa (há efeito)</th></tr></thead>
<tbody>
<tr><th scope="row">Decido que há efeito</th><td>Erro tipo I (falso positivo), probabilidade α</td><td>Acerto, probabilidade 1 − β (poder)</td></tr>
<tr><th scope="row">Decido que não há efeito</th><td>Acerto</td><td>Erro tipo II (falso negativo), probabilidade β</td></tr>
</tbody></table>
<p>Por convenção, α costuma ser fixado em 5% (0,05), e o poder desejado em 80% ou 90%. O poder aumenta com o tamanho da amostra e com o tamanho do efeito.</p>
<h3>Exemplo resolvido</h3>
<p>Para um novo anti-hipertensivo, H<sub>0</sub> é "o medicamento não reduz a pressão mais do que o placebo". Um erro tipo I é concluir que ele funciona quando não funciona: o paciente receberia um remédio inútil. Um erro tipo II é concluir que ele não funciona quando funciona: um tratamento útil seria descartado.</p>
<p>Há ainda o problema dos testes múltiplos. Com α = 0,05, a chance de um falso positivo em um teste é 5%. Se fizermos 20 testes independentes, em que nenhum efeito é real, a chance de pelo menos um falso positivo é:</p>
<div class="eq">1 − 0,95<sup>20</sup> = 1 − 0,3585 = 0,6415 (cerca de 64%)</div>
<h3>Exercício</h3>
<p>Um estudo pequeno, com 12 pessoas por grupo, não encontrou diferença significativa (p = 0,20) entre um medicamento e o placebo. Isso prova que o medicamento não funciona?</p>
<details class="ans"><summary>Ver resposta comentada</summary><div class="ans__body">
<p>Não. Falta de evidência não é evidência de ausência. Com poucas pessoas, o estudo tem pouco poder e a chance de erro tipo II é alta: um efeito real pode passar despercebido. A conclusão honesta é "este estudo não foi capaz de detectar uma diferença". O intervalo de confiança, visto adiante, mostra quais efeitos ainda são compatíveis com os dados.</p>
</div></details>
""",
"""
<p class="lead">A statistical test starts from two hypotheses. The decision it helps to make can be right or wrong, and there are two kinds of error.</p>
<h3>Hypotheses</h3>
<ul>
<li><strong>Null hypothesis (H<sub>0</sub>):</strong> there is no difference or effect. It is the starting point.</li>
<li><strong>Alternative hypothesis (H<sub>1</sub>):</strong> there is a difference or effect. It can be <em>two-sided</em> (the effect may go either way) or <em>one-sided</em> (in one direction only, defined before seeing the data).</li>
</ul>
<h3>The two errors</h3>
<table class="data">
<thead><tr><th></th><th>In reality, H<sub>0</sub> is true (no effect)</th><th>In reality, H<sub>0</sub> is false (there is an effect)</th></tr></thead>
<tbody>
<tr><th scope="row">I decide there is an effect</th><td>Type I error (false positive), probability α</td><td>Correct, probability 1 − β (power)</td></tr>
<tr><th scope="row">I decide there is no effect</th><td>Correct</td><td>Type II error (false negative), probability β</td></tr>
</tbody></table>
<p>By convention, α is usually set at 5% (0.05), and the desired power at 80% or 90%. Power increases with sample size and with effect size.</p>
<h3>Worked example</h3>
<p>For a new antihypertensive, H<sub>0</sub> is "the drug does not lower pressure more than placebo". A type I error is concluding that it works when it does not: the patient would receive a useless drug. A type II error is concluding that it does not work when it does: a useful treatment would be discarded.</p>
<p>There is also the problem of multiple tests. With α = 0.05, the chance of a false positive in one test is 5%. If we run 20 independent tests in which no effect is real, the chance of at least one false positive is:</p>
<div class="eq">1 − 0.95<sup>20</sup> = 1 − 0.3585 = 0.6415 (about 64%)</div>
<h3>Exercise</h3>
<p>A small study, with 12 people per group, found no significant difference (p = 0.20) between a drug and placebo. Does this prove that the drug does not work?</p>
<details class="ans"><summary>See the commented answer</summary><div class="ans__body">
<p>No. Absence of evidence is not evidence of absence. With few people, the study has low power and the chance of a type II error is high: a real effect can go unnoticed. The honest conclusion is "this study was not able to detect a difference". The confidence interval, seen later, shows which effects are still compatible with the data.</p>
</div></details>
""")

# 18 -----------------------------------------------------------------
add("valor-z", "Valor Z e gráficos em bioestatística",
    "The Z value and charts in biostatistics",
"""
<p class="lead">O valor Z diz a que distância da média, medida em desvios padrão, está uma observação. É uma régua comum para comparar coisas medidas em unidades diferentes.</p>
<div class="eq">z = (valor − média) ÷ desvio padrão</div>
<h3>A curva normal e a regra 68-95-99,7</h3>
{{FIG_NORMAL}}
<p>Em uma distribuição normal, cerca de 68% dos valores ficam entre z = −1 e z = +1; cerca de 95% ficam entre −2 e +2; e cerca de 99,7% ficam entre −3 e +3. O valor exato que deixa 95% no centro é z = 1,96, e é ele que usaremos nos intervalos de confiança.</p>
<h3>Exemplo resolvido</h3>
<p>Em uma população, a pressão sistólica tem média 120 mmHg e desvio padrão 10 mmHg. Qual é o z de uma pessoa com 140 mmHg, e que fração da população tem pressão maior?</p>
<div class="eq">z = (140 − 120) ÷ 10 = 2,0<br>Fração acima de z = 2: 0,0228, ou cerca de 2,3%</div>
<h3>Exercício</h3>
<p>Uma pessoa tem pressão sistólica de 135 mmHg (média 120, DP 10) e colesterol total de 230 mg/dL (média 200, DP 25). Qual dos dois valores é mais incomum para a população?</p>
<details class="ans"><summary>Ver resposta comentada</summary><div class="ans__body">
<p>Pressão: z = (135 − 120) ÷ 10 = 1,5. Colesterol: z = (230 − 200) ÷ 25 = 1,2. O valor da pressão está mais longe da média, em desvios padrão, e é, portanto, o mais incomum. Sem o z, comparar mmHg com mg/dL não seria possível.</p>
</div></details>
<h3>Escolhendo o gráfico</h3>
<table class="data">
<thead><tr><th>Quero mostrar</th><th>Gráfico</th></tr></thead>
<tbody>
<tr><th scope="row">Categorias e suas frequências</th><td>Barras</td></tr>
<tr><th scope="row">A forma da distribuição de uma variável contínua</th><td>Histograma</td></tr>
<tr><th scope="row">Mediana, quartis e valores extremos; comparar grupos</th><td>Boxplot</td></tr>
<tr><th scope="row">Relação entre duas variáveis contínuas</th><td>Dispersão</td></tr>
<tr><th scope="row">Mudança ao longo do tempo</th><td>Linhas</td></tr>
</tbody></table>
<p class="note"><strong>Cuidado.</strong> Gráficos de pizza e eixos cortados dificultam a leitura e podem enganar. Em dúvida, prefira barras alinhadas a partir do zero.</p>
""",
"""
<p class="lead">The Z value tells how far an observation is from the mean, measured in standard deviations. It is a common ruler for comparing things measured in different units.</p>
<div class="eq">z = (value − mean) ÷ standard deviation</div>
<h3>The normal curve and the 68-95-99.7 rule</h3>
{{FIG_NORMAL}}
<p>In a normal distribution, about 68% of values lie between z = −1 and z = +1; about 95% lie between −2 and +2; and about 99.7% lie between −3 and +3. The exact value that leaves 95% in the centre is z = 1.96, and it is the one we will use in confidence intervals.</p>
<h3>Worked example</h3>
<p>In a population, systolic pressure has mean 120 mmHg and standard deviation 10 mmHg. What is the z of a person with 140 mmHg, and what fraction of the population has higher pressure?</p>
<div class="eq">z = (140 − 120) ÷ 10 = 2.0<br>Fraction above z = 2: 0.0228, or about 2.3%</div>
<h3>Exercise</h3>
<p>A person has systolic pressure of 135 mmHg (mean 120, SD 10) and total cholesterol of 230 mg/dL (mean 200, SD 25). Which of the two values is more unusual for the population?</p>
<details class="ans"><summary>See the commented answer</summary><div class="ans__body">
<p>Pressure: z = (135 − 120) ÷ 10 = 1.5. Cholesterol: z = (230 − 200) ÷ 25 = 1.2. The pressure value is farther from the mean, in standard deviations, and is therefore the more unusual. Without z, comparing mmHg with mg/dL would not be possible.</p>
</div></details>
<h3>Choosing the chart</h3>
<table class="data">
<thead><tr><th>I want to show</th><th>Chart</th></tr></thead>
<tbody>
<tr><th scope="row">Categories and their frequencies</th><td>Bars</td></tr>
<tr><th scope="row">The shape of the distribution of a continuous variable</th><td>Histogram</td></tr>
<tr><th scope="row">Median, quartiles and extreme values; comparing groups</th><td>Boxplot</td></tr>
<tr><th scope="row">Relationship between two continuous variables</th><td>Scatter plot</td></tr>
<tr><th scope="row">Change over time</th><td>Lines</td></tr>
</tbody></table>
<p class="note"><strong>Watch out.</strong> Pie charts and truncated axes make reading harder and can mislead. When in doubt, prefer aligned bars starting from zero.</p>
""")

# 19 -----------------------------------------------------------------
add("pressao-arterial", "Dinâmica da pressão arterial e normalidade na prática",
    "Blood pressure activity and normality in practice",
"""
<p class="note"><strong>Versão provisória.</strong> Este tópico será montado com a atividade que o professor realiza em aula, com os dados da turma. O texto abaixo é uma base geral, a ser substituída pelo material dele.</p>
<p class="lead">A pressão arterial é um bom laboratório para a bioestatística: todos podemos medi-la, ela varia, e seus valores se aproximam de uma curva normal.</p>
<h3>De onde vem a variação</h3>
<ul>
<li><strong>Entre pessoas:</strong> idade, peso, genética, hábitos.</li>
<li><strong>Na mesma pessoa:</strong> hora do dia, estresse, café, posição do braço, medida repetida.</li>
<li><strong>Do aparelho e de quem mede:</strong> tamanho do manguito, técnica, arredondamento.</li>
</ul>
<h3>Passo a passo de uma atividade em sala</h3>
<ol class="steps">
<li>Cada pessoa tem a pressão medida em condições padronizadas (repouso, posição, aparelho calibrado).</li>
<li>Reunimos os valores da turma em uma só coluna.</li>
<li>Calculamos média, mediana, desvio padrão e amplitude.</li>
<li>Desenhamos o histograma e olhamos a forma: simétrico, em sino?</li>
<li>Calculamos o z de cada pessoa e vemos quem está além de ±2.</li>
</ol>
<h3>Exemplo resolvido</h3>
<p>Se a pressão sistólica de adultos saudáveis de uma população tem distribuição normal com média 120 mmHg e desvio padrão 10 mmHg, a faixa de 100 a 140 mmHg (z entre −2 e +2) contém cerca de 95% das pessoas. Isso mostra um ponto importante: estar fora dessa faixa é raro, mas nada tem de "anormal" em ser raro. Em cada 100 pessoas saudáveis, cerca de cinco ficam fora.</p>
<h3>Exercício</h3>
<p>Uma pessoa mediu 142 mmHg em uma única consulta. Dá para concluir que ela tem hipertensão?</p>
<details class="ans"><summary>Ver resposta comentada</summary><div class="ans__body">
<p>Não só com isso. Uma medida isolada reúne a variação entre pessoas, a variação do dia e o erro de medida. Para o diagnóstico, as diretrizes vigentes pedem medidas repetidas, em ocasiões diferentes e em condições adequadas. O valor de 142 é um sinal para investigar, não um diagnóstico.</p>
</div></details>
""",
"""
<p class="note"><strong>Provisional version.</strong> This topic will be built with the activity the professor runs in class, with the class's own data. The text below is a general base, to be replaced by his material.</p>
<p class="lead">Blood pressure is a good laboratory for biostatistics: we can all measure it, it varies, and its values come close to a normal curve.</p>
<h3>Where the variation comes from</h3>
<ul>
<li><strong>Between people:</strong> age, weight, genetics, habits.</li>
<li><strong>Within the same person:</strong> time of day, stress, coffee, arm position, repeated measurement.</li>
<li><strong>From the device and the person measuring:</strong> cuff size, technique, rounding.</li>
</ul>
<h3>Step by step through an in-class activity</h3>
<ol class="steps">
<li>Each person has their blood pressure measured under standard conditions (rest, position, calibrated device).</li>
<li>We gather the class's values in a single column.</li>
<li>We calculate mean, median, standard deviation and range.</li>
<li>We draw the histogram and look at its shape: symmetric, bell-shaped?</li>
<li>We calculate each person's z and see who lies beyond ±2.</li>
</ol>
<h3>Worked example</h3>
<p>If the systolic pressure of healthy adults in a population is normally distributed with mean 120 mmHg and standard deviation 10 mmHg, the range from 100 to 140 mmHg (z between −2 and +2) contains about 95% of people. This shows an important point: being outside that range is rare, but there is nothing "abnormal" about being rare. Out of every 100 healthy people, about five fall outside.</p>
<h3>Exercise</h3>
<p>A person measured 142 mmHg at a single visit. Can we conclude that they have hypertension?</p>
<details class="ans"><summary>See the commented answer</summary><div class="ans__body">
<p>Not from this alone. A single measurement combines variation between people, variation over the day and measurement error. For diagnosis, current guidelines call for repeated measurements, on different occasions and under proper conditions. The value of 142 is a signal to investigate, not a diagnosis.</p>
</div></details>
""")

# 20 -----------------------------------------------------------------
add("valor-p", "Teste de hipóteses e valor-p",
    "Hypothesis testing and the p-value",
"""
<p class="lead">O teste de hipóteses pergunta: se não houvesse efeito nenhum, com que frequência veríamos, só pelo acaso, um resultado tão distante do esperado quanto o que observamos? Essa frequência é o valor-p.</p>
<h3>Os passos</h3>
<ol class="steps">
<li>Definir H<sub>0</sub> e H<sub>1</sub>, e fixar α (em geral, 0,05).</li>
<li>Calcular a estatística do teste a partir dos dados.</li>
<li>Obter o valor-p.</li>
<li>Se p &lt; α, rejeitar H<sub>0</sub>; caso contrário, não rejeitar.</li>
</ol>
<h3>Exemplo resolvido</h3>
<p>Em uma população de referência, a pressão sistólica média é 120 mmHg. Uma amostra de 36 pessoas de um bairro tem média 126 e DP 12. A diferença de 6 mmHg é só acaso?</p>
<div class="eq">Erro padrão = 12 ÷ √36 = 2,0<br>t = (126 − 120) ÷ 2,0 = 3,0, com 35 graus de liberdade<br>p (bilateral) ≈ 0,005</div>
<p>Se a média verdadeira do bairro fosse 120, só em cerca de 0,5% das amostras de 36 pessoas veríamos uma diferença tão grande ou maior, para cima ou para baixo. Como 0,005 é menor que 0,05, rejeitamos H<sub>0</sub>.</p>
<h3>O que o valor-p não é</h3>
<ul>
<li>Não é a probabilidade de H<sub>0</sub> ser verdadeira.</li>
<li>Não mede o tamanho nem a importância clínica do efeito.</li>
<li>Não é uma prova: p = 0,049 e p = 0,051 contam praticamente a mesma história.</li>
</ul>
<h3>Exercício</h3>
<p>Em um estudo com 20.000 pessoas, uma diferença de 0,5 mmHg entre dois grupos teve p muito pequeno. Isso significa que o tratamento é importante?</p>
<details class="ans"><summary>Ver resposta comentada</summary><div class="ans__body">
<p>Não necessariamente. Com amostras muito grandes, diferenças minúsculas se tornam "estatisticamente significativas". Uma redução de 0,5 mmHg não tem relevância clínica. Significância estatística responde "isso é acaso?"; relevância clínica responde "isso importa para o paciente?". Para saber o tamanho do efeito, olhamos a diferença em si e o seu intervalo de confiança.</p>
</div></details>
""",
"""
<p class="lead">Hypothesis testing asks: if there were no effect at all, how often would we see, by chance alone, a result as far from expected as the one we observed? That frequency is the p-value.</p>
<h3>The steps</h3>
<ol class="steps">
<li>Define H<sub>0</sub> and H<sub>1</sub>, and set α (usually 0.05).</li>
<li>Calculate the test statistic from the data.</li>
<li>Obtain the p-value.</li>
<li>If p &lt; α, reject H<sub>0</sub>; otherwise, do not reject.</li>
</ol>
<h3>Worked example</h3>
<p>In a reference population, mean systolic pressure is 120 mmHg. A sample of 36 people from a neighbourhood has mean 126 and SD 12. Is the 6 mmHg difference just chance?</p>
<div class="eq">Standard error = 12 ÷ √36 = 2.0<br>t = (126 − 120) ÷ 2.0 = 3.0, with 35 degrees of freedom<br>p (two-sided) ≈ 0.005</div>
<p>If the neighbourhood's true mean were 120, only in about 0.5% of samples of 36 people would we see a difference this large or larger, upward or downward. Since 0.005 is smaller than 0.05, we reject H<sub>0</sub>.</p>
<h3>What the p-value is not</h3>
<ul>
<li>It is not the probability that H<sub>0</sub> is true.</li>
<li>It does not measure the size or clinical importance of the effect.</li>
<li>It is not proof: p = 0.049 and p = 0.051 tell practically the same story.</li>
</ul>
<h3>Exercise</h3>
<p>In a study with 20,000 people, a 0.5 mmHg difference between two groups had a very small p. Does that mean the treatment is important?</p>
<details class="ans"><summary>See the commented answer</summary><div class="ans__body">
<p>Not necessarily. With very large samples, tiny differences become "statistically significant". A 0.5 mmHg reduction has no clinical relevance. Statistical significance answers "is this chance?"; clinical relevance answers "does this matter for the patient?". To know the size of the effect, we look at the difference itself and its confidence interval.</p>
</div></details>
""")

# 21 -----------------------------------------------------------------
add("intervalo-confianca", "Intervalos de confiança",
    "Confidence intervals",
"""
<p class="lead">O intervalo de confiança mostra o valor estimado e a faixa de valores compatíveis com os dados. Diz mais que o valor-p, porque traz o tamanho do efeito e a precisão da estimativa.</p>
<div class="eq">IC 95% da média = média ± t × erro padrão<br>(com amostras grandes, t ≈ 1,96)</div>
<h3>Exemplo resolvido: média</h3>
<p>Com os dados do tópico anterior (n = 36, média 126, DP 12), o erro padrão é 2,0 e o valor crítico de t com 35 graus de liberdade é 2,030.</p>
<div class="eq">126 ± 2,030 × 2,0 = 126 ± 4,06<br>IC 95%: 121,94 a 130,06 mmHg</div>
<p>O valor de referência, 120, está fora do intervalo. Isso combina com o p ≈ 0,005 que obtivemos: <strong>o IC de 95% exclui o valor da hipótese nula se, e somente se, p &lt; 0,05</strong>. E o intervalo ainda diz mais: a média do bairro é provavelmente entre 122 e 130, e a diferença para 120 é de poucos a dez mmHg.</p>
<h3>Exemplo resolvido: proporção</h3>
<p>Em uma amostra de 200 pessoas, 30 têm a doença.</p>
<div class="eq">Proporção = 30 ÷ 200 = 0,15<br>Erro padrão = √(0,15 × 0,85 ÷ 200) = 0,0252<br>IC 95%: 0,15 ± 1,96 × 0,0252 = 0,1005 a 0,1995, ou seja, de 10% a 20%</div>
<h3>O tamanho da amostra muda a precisão</h3>
{{FIG_IC}}
<h3>Como interpretar</h3>
<p>Se repetíssemos o estudo muitas vezes, cerca de 95% dos intervalos calculados dessa forma conteriam o valor verdadeiro. Na prática, lemos o intervalo como a faixa de valores razoavelmente compatíveis com os dados. Um intervalo estreito indica estimativa precisa; um intervalo largo indica incerteza grande.</p>
<h3>Exercício</h3>
<p>O mesmo estudo foi feito com 144 pessoas, com a mesma média (126) e o mesmo DP (12). Calcule o IC 95% e compare.</p>
<details class="ans"><summary>Ver resposta comentada</summary><div class="ans__body">
<p>Erro padrão = 12 ÷ √144 = 1,0; t com 143 graus de liberdade ≈ 1,977. IC 95%: 126 ± 1,977 × 1,0, de 124,02 a 127,98. Com o quádruplo de pessoas, o intervalo ficou duas vezes mais estreito: a largura cai com a raiz do tamanho da amostra. Dobrar a precisão custa quadruplicar a amostra.</p>
</div></details>
""",
"""
<p class="lead">The confidence interval shows the estimated value and the range of values compatible with the data. It says more than the p-value, because it carries the size of the effect and the precision of the estimate.</p>
<div class="eq">95% CI for the mean = mean ± t × standard error<br>(with large samples, t ≈ 1.96)</div>
<h3>Worked example: mean</h3>
<p>With the data from the previous topic (n = 36, mean 126, SD 12), the standard error is 2.0 and the critical t value with 35 degrees of freedom is 2.030.</p>
<div class="eq">126 ± 2.030 × 2.0 = 126 ± 4.06<br>95% CI: 121.94 to 130.06 mmHg</div>
<p>The reference value, 120, lies outside the interval. This matches the p ≈ 0.005 we obtained: <strong>the 95% CI excludes the value of the null hypothesis if, and only if, p &lt; 0.05</strong>. And the interval says more: the neighbourhood mean is probably between 122 and 130, and the difference from 120 is from a few to ten mmHg.</p>
<h3>Worked example: proportion</h3>
<p>In a sample of 200 people, 30 have the disease.</p>
<div class="eq">Proportion = 30 ÷ 200 = 0.15<br>Standard error = √(0.15 × 0.85 ÷ 200) = 0.0252<br>95% CI: 0.15 ± 1.96 × 0.0252 = 0.1005 to 0.1995, that is, from 10% to 20%</div>
<h3>Sample size changes precision</h3>
{{FIG_IC}}
<h3>How to interpret</h3>
<p>If we repeated the study many times, about 95% of intervals calculated this way would contain the true value. In practice, we read the interval as the range of values reasonably compatible with the data. A narrow interval indicates a precise estimate; a wide one indicates great uncertainty.</p>
<h3>Exercise</h3>
<p>The same study was done with 144 people, with the same mean (126) and the same SD (12). Calculate the 95% CI and compare.</p>
<details class="ans"><summary>See the commented answer</summary><div class="ans__body">
<p>Standard error = 12 ÷ √144 = 1.0; t with 143 degrees of freedom ≈ 1.977. 95% CI: 126 ± 1.977 × 1.0, from 124.02 to 127.98. With four times as many people, the interval became twice as narrow: width falls with the square root of the sample size. Doubling precision costs quadrupling the sample.</p>
</div></details>
""")

# 22 -----------------------------------------------------------------
add("revisao", "Exercícios de revisão",
    "Review exercises",
"""
<p class="lead">Seis questões que juntam as duas partes. Tente resolver antes de abrir a resposta.</p>
<h3>1. Incidência e prevalência</h3>
<p>Em uma cidade de 50.000 habitantes, 1.000 pessoas têm diabetes no início do ano. Durante o ano, surgem 250 casos novos. Calcule a prevalência no início do ano e a incidência (suponha que quem tem diabetes não entra no denominador da incidência).</p>
<details class="ans"><summary>Ver resposta comentada</summary><div class="ans__body">
<p>Prevalência: 1.000 ÷ 50.000 × 100 = 2%. Incidência: população em risco = 50.000 − 1.000 = 49.000; 250 ÷ 49.000 × 1.000 = 5,1 casos novos por 1.000 por ano.</p>
</div></details>
<h3>2. Comparar sem enganar</h3>
<p>A cidade P tem coeficiente geral de mortalidade de 9 por 1.000 e a cidade Q, de 6 por 1.000. P é menos saudável?</p>
<details class="ans"><summary>Ver resposta comentada</summary><div class="ans__body">
<p>Não dá para saber. Se P tiver mais idosos, o coeficiente geral será maior mesmo com riscos iguais por idade. É preciso comparar taxas por faixa etária ou taxas padronizadas por idade.</p>
</div></details>
<h3>3. Tipo de variável</h3>
<p>Que gráfico e que resumo você usaria para (a) a escolaridade (nenhuma, fundamental, médio, superior) e (b) a glicemia em jejum?</p>
<details class="ans"><summary>Ver resposta comentada</summary><div class="ans__body">
<p>(a) variável ordinal: proporção em cada categoria, em barras ordenadas. (b) quantitativa contínua: média e DP se a forma for simétrica, ou mediana e quartis se for assimétrica; histograma e boxplot.</p>
</div></details>
<h3>4. Valor Z</h3>
<p>A altura de homens adultos de uma população tem média 170 cm e DP 7 cm. Um homem mede 184 cm. Qual é o z, e a que parte da população ele pertence?</p>
<details class="ans"><summary>Ver resposta comentada</summary><div class="ans__body">
<p>z = (184 − 170) ÷ 7 = 2,0. Pela regra 68-95-99,7, cerca de 95% dos homens estão entre z = −2 e +2, então cerca de 2,5% ficam acima de z = 2 (o valor exato é 2,3%).</p>
</div></details>
<h3>5. Ler um resultado</h3>
<p>Um ensaio randomizado relatou que um medicamento reduziu a pressão sistólica 6 mmHg a mais que o placebo (IC 95%: 2 a 10; p = 0,003). Como você descreveria esse resultado a um paciente?</p>
<details class="ans"><summary>Ver resposta comentada</summary><div class="ans__body">
<p>A melhor estimativa é uma redução adicional de 6 mmHg, e os dados são compatíveis com uma redução entre 2 e 10 mmHg. O intervalo não inclui zero, o que combina com p &lt; 0,05: é improvável que seja só acaso. Se 6 mmHg importa para o paciente é uma pergunta clínica. Também convém perguntar quem foi incluído no estudo e se o resultado vale para pessoas como ele.</p>
</div></details>
<h3>6. Indicadores e determinantes</h3>
<p>Um levantamento mostra que a prevalência de hipertensão é maior no bairro A que no bairro B. Que perguntas você faria antes de concluir algo?</p>
<details class="ans"><summary>Ver resposta comentada</summary><div class="ans__body">
<p>Como a amostra foi escolhida e se é representativa dos dois bairros. Se a diferença é maior do que o acaso (intervalo de confiança). Se os bairros têm estruturas de idade diferentes (padronização). Como a pressão foi medida e como a hipertensão foi definida. E, por fim, quais condições sociais podem estar por trás: renda, trabalho, alimentação, acesso à atenção primária. Aqui os três olhares da disciplina trabalham juntos.</p>
</div></details>
""",
"""
<p class="lead">Six questions that bring the two parts together. Try to solve each before opening the answer.</p>
<h3>1. Incidence and prevalence</h3>
<p>In a city of 50,000 inhabitants, 1,000 people have diabetes at the start of the year. During the year, 250 new cases appear. Calculate the prevalence at the start of the year and the incidence (assume that people who already have diabetes are not in the incidence denominator).</p>
<details class="ans"><summary>See the commented answer</summary><div class="ans__body">
<p>Prevalence: 1,000 ÷ 50,000 × 100 = 2%. Incidence: population at risk = 50,000 − 1,000 = 49,000; 250 ÷ 49,000 × 1,000 = 5.1 new cases per 1,000 per year.</p>
</div></details>
<h3>2. Comparing without being misled</h3>
<p>City P has a crude mortality rate of 9 per 1,000 and city Q of 6 per 1,000. Is P less healthy?</p>
<details class="ans"><summary>See the commented answer</summary><div class="ans__body">
<p>We cannot know. If P has more older people, the crude rate will be higher even with equal risks by age. We need to compare age-specific rates or age-standardised rates.</p>
</div></details>
<h3>3. Type of variable</h3>
<p>Which chart and summary would you use for (a) schooling (none, primary, secondary, higher) and (b) fasting blood glucose?</p>
<details class="ans"><summary>See the commented answer</summary><div class="ans__body">
<p>(a) ordinal variable: proportion in each category, in ordered bars. (b) quantitative continuous: mean and SD if the shape is symmetric, or median and quartiles if skewed; histogram and boxplot.</p>
</div></details>
<h3>4. Z value</h3>
<p>The height of adult men in a population has mean 170 cm and SD 7 cm. One man is 184 cm tall. What is his z, and what part of the population does he belong to?</p>
<details class="ans"><summary>See the commented answer</summary><div class="ans__body">
<p>z = (184 − 170) ÷ 7 = 2.0. By the 68-95-99.7 rule, about 95% of men lie between z = −2 and +2, so about 2.5% are above z = 2 (the exact value is 2.3%).</p>
</div></details>
<h3>5. Reading a result</h3>
<p>A randomised trial reported that a drug lowered systolic pressure by 6 mmHg more than placebo (95% CI: 2 to 10; p = 0.003). How would you describe this result to a patient?</p>
<details class="ans"><summary>See the commented answer</summary><div class="ans__body">
<p>The best estimate is an additional reduction of 6 mmHg, and the data are compatible with a reduction between 2 and 10 mmHg. The interval does not include zero, which matches p &lt; 0.05: it is unlikely to be chance alone. Whether 6 mmHg matters to the patient is a clinical question. It is also worth asking who was included in the study and whether the result holds for people like them.</p>
</div></details>
<h3>6. Indicators and determinants</h3>
<p>A survey shows that the prevalence of hypertension is higher in neighbourhood A than in neighbourhood B. What questions would you ask before concluding anything?</p>
<details class="ans"><summary>See the commented answer</summary><div class="ans__body">
<p>How the sample was chosen and whether it represents both neighbourhoods. Whether the difference is larger than chance (confidence interval). Whether the neighbourhoods have different age structures (standardisation). How blood pressure was measured and how hypertension was defined. And, finally, which social conditions may lie behind it: income, work, food, access to primary care. Here the three views of the course work together.</p>
</div></details>
""")
