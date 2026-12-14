# Artigos em HTML simples. Cada um: endereço, título (com <b> no destaque), título curto,
# descrição, resumo, ícone, cor, seções [(id, título, html)] e, opcional, um card de exemplo.
DATA, DATA_ISO = "14 de dezembro de 2026", "2026-12-14"

DUNLOSKY = '<a href="https://doi.org/10.1177/1529100612453266" rel="noopener" target="_blank">Dunlosky e colegas, 2013</a>'
ROEDIGER = '<a href="https://doi.org/10.1111/j.1467-9280.2006.01693.x" rel="noopener" target="_blank">Roediger e Karpicke, 2006</a>'
CEPEDA = '<a href="https://doi.org/10.1111/j.1467-9280.2008.02209.x" rel="noopener" target="_blank">Cepeda e colegas, 2008</a>'

ARTIGOS = [
{
 "slug": "como-revisar-para-concurso", "titulo": "Como revisar para concurso <b>sem esquecer o que estudou</b>", "curto": "Como revisar para concurso",
 "desc": "Um jeito simples de revisar para concurso: responder de memória, conferir o que faltou e voltar ao card no intervalo certo.",
 "resumo": "Tente responder sem olhar o material, confira o que faltou e volte à pergunta em outro dia. Dê prioridade ao que você teve dificuldade de lembrar.",
 "icone": "lightbulb", "cor": "",
 "secoes": [
  ("comece-sem-consultar", "Comece sem consultar", "<p>Você termina de ler uma página e tudo parece claro. No dia seguinte, tenta explicar a ideia e as palavras somem. É mais fácil reconhecer a resposta no texto do que se lembrar dela sem ajuda.</p><p>Na próxima revisão, feche o material antes de começar. Escolha uma pergunta e escreva a resposta em uma frase. Só então abra suas anotações e compare. Qual detalhe ficou de fora?</p>"),
  ("teste-sua-memoria", "Teste sua memória", "<p>Experimente com o card abaixo. Diga a resposta em voz alta ou escreva a palavra exatamente como você a usaria na prova. Depois, vire o card.</p>%DECK%<p>Ao conferir, veja se você acertou de primeira ou se a palavra só pareceu óbvia depois de ler a resposta. No segundo caso, tente de novo mais tarde, sem nenhuma pista.</p>"),
  ("ajuste-os-intervalos", "Ajuste os intervalos", "<p>Se você errou, descubra por quê. Depois de revisar a explicação, intercale outras perguntas antes de tentar de novo. Quando a resposta vier com facilidade, espere mais tempo até a próxima tentativa.</p><p>Por exemplo, se você acertou hoje com alguma dúvida, tente amanhã. Se lembrar sem esforço, espere alguns dias. Use a dificuldade de cada card para ajustar o ritmo.</p>"),
  ("monte-sua-rotina", "Monte sua rotina", "<p>Reserve o início do estudo para os cards que ficaram pendentes. Depois, siga para o conteúdo novo. Antes de encerrar, escolha uma pergunta que você gostaria de conseguir responder amanhã.</p>%NOTA%"),
 ],
 "deck": ("Português", [("Qual é o plural de “cidadão”?", "Cidadãos. É o único plural aceito, diferente de palavras como “anão”, que admite mais de uma forma.")]),
 "nota": ("Para a próxima revisão", "No Revisou, marque “Errei”, “Difícil” ou “Acertei” ao conferir cada resposta. A Revisão Inteligente usa essa informação para decidir quando o card volta."),
},
{
 "slug": "flashcards-funcionam-para-concurso", "titulo": "Flashcards <b>funcionam</b> para concurso?", "curto": "Flashcards funcionam?",
 "desc": "O que a pesquisa sobre memória diz dos flashcards, para que parte do edital eles ajudam e quando outro método é melhor.",
 "resumo": "Funcionam para lembrar, porque obrigam você a buscar a resposta na memória e a voltar a ela em dias diferentes. Não substituem o primeiro estudo nem a resolução de provas.",
 "icone": "graduation-cap", "cor": "vd",
 "secoes": [
  ("o-que-diz-a-pesquisa", "O que diz a pesquisa", f"<p>Uma revisão de dez técnicas de estudo deu a avaliação mais alta a duas delas: testar a si mesmo e distribuir o estudo ao longo do tempo. Reler e grifar ficaram entre as de menor utilidade ({DUNLOSKY}).</p><p>Um flashcard junta as duas técnicas. A pergunta faz você se testar, e a volta em outro dia distribui a revisão.</p>"),
  ("por-que-reler-engana", "Por que reler engana", f"<p>Em um experimento com textos curtos, quem releu foi melhor em uma prova feita cinco minutos depois. Dois dias e uma semana mais tarde, o resultado se inverteu: lembrou mais quem tinha tentado recordar o texto sem consultar ({ROEDIGER}).</p><p>A releitura dá a sensação de domínio justamente porque o texto está na sua frente. A prova, não.</p>"),
  ("onde-eles-ajudam", "Onde eles ajudam mais", "<p>Use flashcards para o que precisa ser lembrado com exatidão:</p><ul><li>conceitos que se parecem e caem trocados;</li><li>prazos, percentuais e quem tem competência para decidir;</li><li>regras que vêm acompanhadas de exceções;</li><li>fórmulas e o momento certo de usá-las.</li></ul>"),
  ("onde-nao-bastam", "Onde não bastam", "<p>Card não ensina um assunto do zero: primeiro entenda a matéria, depois transforme em perguntas. Ele também não treina tempo de prova, interpretação de textos longos nem redação. Para isso, resolva questões e provas anteriores da sua banca.</p>%NOTA%"),
 ],
 "nota": ("Um teste rápido", "Escolha uma matéria que você já estudou e responda 10 cards sem consultar. Os que você errar mostram por onde começar a revisão."),
},
{
 "slug": "quantos-flashcards-por-dia", "titulo": "Quantos flashcards fazer <b>por dia</b>?", "curto": "Quantos flashcards por dia?",
 "desc": "Não existe número mágico de flashcards por dia. Veja como calcular o seu a partir do tempo que você tem e sem acumular revisão.",
 "resumo": "O número certo é o que você consegue manter sem acumular. Meça quantos cards responde em dez minutos, reserve tempo para as revisões pendentes e só depois acrescente cards novos.",
 "icone": "calendar-clock", "cor": "az",
 "secoes": [
  ("meca-o-seu-ritmo", "Meça o seu ritmo", "<p>Responda cards por dez minutos, com calma, e conte quantos fez. Esse é o seu ritmo real, e ele muda de uma matéria para outra: um card de cálculo leva mais tempo do que um de definição.</p><p>Multiplique pelo tempo que você tem por dia. Se fez 20 cards em dez minutos e tem meia hora, cabem perto de 60 respostas.</p>"),
  ("revisao-vem-primeiro", "A revisão vem primeiro", "<p>Todo card novo volta nos dias seguintes. Quem começa com muitos de uma vez descobre, uma semana depois, que a fila de revisões tomou o dia inteiro.</p><p>Por isso, a ordem importa: responda primeiro o que está pendente e use o tempo que sobrar para cards novos. Se não sobrar, não acrescente nada naquele dia.</p>"),
  ("quando-diminuir", "Quando diminuir", "<p>Reduza os cards novos se acontecer uma destas situações por três dias seguidos:</p><ul><li>as pendências aumentam em vez de diminuir;</li><li>você passa a virar o card sem tentar responder;</li><li>os erros se repetem nos mesmos cards.</li></ul>"),
  ("e-perto-da-prova", "E perto da prova?", f"<p>O melhor intervalo entre revisões depende de quanto falta para a prova: quanto mais distante ela está, mais espaçadas as revisões podem ser ({CEPEDA}). Nas últimas semanas, pare de acrescentar cards novos e concentre-se nos que você ainda erra.</p>%NOTA%"),
 ],
 "nota": ("No Revisou", "A aba Hoje mostra o que está para revisar no dia, e a Revisão Inteligente traz mais cedo os cards que você errou."),
},
]
