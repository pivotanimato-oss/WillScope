# Textos do site em português (pt) e inglês (en). Depois de editar: python _src/build.py
SITE = "https://willscope.vercel.app"
MARCAS = [("puma","Puma"),("wise","Wise"),("mimosa","Mimosa"),("dove","Dove"),("ergomotion","Ergomotion"),("multiplo","Multiplo"),
          ("sportzone","Sport Zone"),("pikatta","Pikatta"),("shifu","Ramen Shifu")]

UI = {
"pt": dict(
  lang="pt-PT", title="WillScope | Produtora de vídeo em Lisboa",
  desc="Produtora de vídeo em Lisboa. Filmes publicitários, vídeo institucional e conteúdo para redes sociais, do guião à entrega.",
  skip="Saltar para o conteúdo", nav=[("portfolio","Trabalho"),("processo","Processo"),("faq","Perguntas")], cta="Pedir orçamento", menu="Menu", fechar="Fechar",
  h1="Filmes publicitários para marcas e agências", sub="Produtora de vídeo em Lisboa. A mesma equipa trata do guião, da filmagem e da edição.",
  reel="Ver showreel", clientes="Marcas com que já trabalhámos",
  h_work="Trabalho recente", h_proc="Como fazemos um filme", p_proc="São quatro fases. Aprovas o conceito antes da filmagem e a montagem antes da entrega.",
  h_faq="Perguntas frequentes", h_form="Pede o teu orçamento", p_form="Conta-nos o que precisas. Respondemos em 24 horas úteis.",
  alt=[("https://cal.com/willscope/","Agendar uma chamada","cal.com/willscope"),("https://wa.me/351924695405","WhatsApp","+351 924 695 405"),("mailto:willscopelabs@gmail.com","Email","willscopelabs@gmail.com")],
  f=dict(nome="Nome completo",email="Email",telefone="Telefone",empresa="Empresa (opcional)",tipo="Tipo de projeto",orc="Orçamento disponível",data="Data do evento",msg="Sobre o projeto (opcional)",ph="Objetivo, referências, local",sel="Escolhe uma opção",enviar="Enviar pedido",enviando="A enviar"),
  tipos=[("institucional","Vídeo institucional"),("spot","Spot publicitário"),("evento","Cobertura de evento"),("social","Conteúdo para redes sociais"),("outro","Outro")],
  orcs=[("nao-defini","Ainda não defini"),("500-1500","500 € a 1.500 €"),("1500-3500","1.500 € a 3.500 €"),("3500-7000","3.500 € a 7.000 €"),("mais-7000","Mais de 7.000 €")],
  msgs=dict(alta="Obrigado! Recebemos o teu pedido e entramos em contacto ainda hoje.",baixa="Obrigado pelo contacto! Vamos analisar o teu pedido e responder em breve.",validar="Obrigado! Vamos ligar para perceber melhor o orçamento do projeto.",media="Obrigado! Entramos em contacto em 24 horas úteis.",erro="O pedido não seguiu. Verifica a ligação e tenta de novo, ou escreve para willscopelabs@gmail.com."),
  foot="Produtora de vídeo em Lisboa, Portugal", slogan="The right eyes, to your brand.", direitos="© 2026 WillScope", topo="Voltar ao topo",
  voltar="Todos os filmes", play="Ver filme", sobre="O projeto", processo="Como foi feito", mais="Mais filmes desta campanha", prox="Próximo filme",
  cta2="Tens um filme para fazer?", dl=("Cliente","Ano","Tipo","Serviços","Rodagem","Duração"), ano="2026",
  outro_lang="EN", outro_label="Read this page in English"),
"en": dict(
  lang="en", title="WillScope | Video production company in Lisbon",
  desc="Video production company in Lisbon, Portugal. Commercials, corporate films and social content, from script to delivery.",
  skip="Skip to content", nav=[("portfolio","Work"),("processo","Process"),("faq","Questions")], cta="Request a quote", menu="Menu", fechar="Close",
  h1="Commercial films for brands and agencies", sub="A video production company in Lisbon. The same team writes, shoots and edits your film.",
  reel="Watch showreel", clientes="Brands we have worked with",
  h_work="Recent work", h_proc="How we make a film", p_proc="There are four stages. You approve the concept before we shoot and the edit before we deliver.",
  h_faq="Frequently asked questions", h_form="Request a quote", p_form="Tell us what you need. We reply within one working day.",
  alt=[("https://cal.com/willscope/","Book a call","cal.com/willscope"),("https://wa.me/351924695405","WhatsApp","+351 924 695 405"),("mailto:willscopelabs@gmail.com","Email","willscopelabs@gmail.com")],
  f=dict(nome="Full name",email="Email",telefone="Phone",empresa="Company (optional)",tipo="Type of project",orc="Available budget",data="Event date",msg="About the project (optional)",ph="Goal, references, location",sel="Choose an option",enviar="Send request",enviando="Sending"),
  tipos=[("institucional","Corporate film"),("spot","Commercial"),("evento","Event coverage"),("social","Social media content"),("outro","Something else")],
  orcs=[("nao-defini","Not defined yet"),("500-1500","€500 to €1,500"),("1500-3500","€1,500 to €3,500"),("3500-7000","€3,500 to €7,000"),("mais-7000","Over €7,000")],
  msgs=dict(alta="Thank you! We have your request and will get in touch today.",baixa="Thank you for getting in touch! We will review your request and reply soon.",validar="Thank you! We will call you to understand the project budget better.",media="Thank you! We will get in touch within one working day.",erro="Your request was not sent. Check your connection and try again, or write to willscopelabs@gmail.com."),
  foot="Video production company in Lisbon, Portugal", slogan="The right eyes, to your brand.", direitos="© 2026 WillScope", topo="Back to top",
  voltar="All films", play="Watch film", sobre="The project", processo="How it was made", mais="More films from this campaign", prox="Next film",
  cta2="Have a film to make?", dl=("Client","Year","Type","Services","Shoot","Running time"), ano="2026",
  outro_lang="PT", outro_label="Ler esta página em português"),
}

PROCESSO = [
 ("01","Diagnóstico e conceito","Estudamos a marca, o mercado onde compete e o público que precisa de alcançar. A partir daí apresentamos um conceito e uma direção para aprovares.",
       "Diagnosis and concept","We study the brand, the market it competes in and the audience it needs to reach. From there we present a concept and a direction for you to approve."),
 ("02","Pré-produção","Guião, moodboard, lista de planos e agenda de filmagem ficam fechados antes de ligarmos as câmaras.",
       "Pre-production","Script, moodboard, shot list and shooting schedule are locked before the cameras roll."),
 ("03","Filmagem","Filmamos cada plano segundo a direção e o planeamento que aprovaste.",
       "Shoot","We shoot every frame to the direction and plan you approved."),
 ("04","Pós-produção e entrega","Montagem, cor, som e acabamento. Recebes uma primeira versão para rever e o orçamento inclui uma ronda de alterações.",
       "Post-production and delivery","Edit, colour, sound and finishing. You get a first cut to review, and one round of changes is included in the quote."),
]

FAQ = [
 ("Geral","General",[
  ("Quanto tempo demora do briefing até à entrega final?","Depende do tipo de projeto. Um conteúdo para redes sociais fica pronto em 3 a 5 dias úteis após a filmagem. Vídeos institucionais levam 1 a 2 semanas, e campanhas maiores com várias fases podem chegar a 3 semanas. O prazo fica fechado no orçamento, antes de começarmos.",
   "How long does it take from brief to final delivery?","It depends on the project. Social media content is ready 3 to 5 working days after the shoot. Corporate films take 1 to 2 weeks, and larger campaigns with several stages can take up to 3 weeks. The deadline is fixed in the quote, before we start."),
  ("Qual é o diferencial da WillScope?","O diferencial está na direção, na estratégia e na organização do processo, do guião à entrega final, sem intermediários. Tratamos cada projeto como uma história para contar, pensada e planeada antes de qualquer câmara ligar. O foco está na narrativa e no impacto real para o negócio do cliente.",
   "What sets WillScope apart?","Direction, strategy and a well-organised process, from script to final delivery, with no middlemen. We treat each project as a story to tell, thought through and planned before any camera rolls. The focus is on the narrative and on real impact for the client's business."),
  ("Como funciona a fase de pós-produção e revisões?","Depois da filmagem entramos na pós-produção: montagem, color grading e mistura de áudio. Enviamos uma primeira versão para aprovação. O orçamento inclui uma ronda de alterações para ajustar detalhes antes da entrega final.",
   "How do post-production and revisions work?","After the shoot we move into post-production: editing, colour grading and audio mix. We send a first version for approval. The quote includes one round of changes to adjust details before final delivery."),
 ]),
 ("Para agências","For agencies",[
  ("Qual é a diferença entre contratar a WillScope e um freelancer?","Um freelancer entrega um vídeo. A WillScope entrega uma peça com direção visual e narrativa, o tipo de trabalho que a agência apresenta ao cliente como produção. É isso que protege a reputação da agência perante o cliente final.",
   "What is the difference between hiring WillScope and a freelancer?","A freelancer delivers a video. WillScope delivers a piece with visual direction and narrative, the kind of work an agency presents to its client as a production. That is what protects the agency's reputation with the end client."),
  ("Como funciona o acompanhamento do projeto?","O processo tem 4 fases fixas: diagnóstico e conceito, pré-produção, filmagem e pós-produção. Validamos a direção criativa com a agência antes de avançar para a filmagem, e enviamos a primeira versão editada para aprovação antes da entrega final. Isso dá pontos de controlo claros para acompanhar o projeto sem depender de reunião constante. Em breve teremos também uma plataforma do cliente, para acompanhar cada fase em tempo real.",
   "How do we follow the project's progress?","The process has 4 fixed stages: diagnosis and concept, pre-production, shoot and post-production. We validate the creative direction with the agency before moving to the shoot, and send the first edit for approval before final delivery. That gives you clear checkpoints without constant meetings. A client platform to follow each stage in real time is coming soon."),
 ]),
 ("Para empresas com necessidade regular","For companies with regular needs",[
  ("Trabalham com contrato recorrente ou só por projeto?","As duas formas. Para empresas que precisam de conteúdo com regularidade, montamos um plano mensal ou trimestral, com volume e prazo definidos à partida.",
   "Do you work on retainer or only per project?","Both. For companies that need content regularly, we set up a monthly or quarterly plan, with volume and deadlines defined from the start."),
  ("Qual é a vantagem de uma produtora externa face a alguém fixo na equipa?","Não há custo de contratação nem de formação de equipa. Tratamos cada vídeo com cuidado cinematográfico, com direção e organização já testadas em vários projetos.",
   "Why hire an outside production company instead of someone in-house?","There is no hiring or training cost. We give every video cinematic care, with direction and organisation already proven across many projects."),
 ]),
 ("Para marcas em lançamento","For brands launching",[
  ("Porque é que um lançamento precisa de vídeo cinematográfico?","A primeira impressão de uma marca nova é o vídeo que ela mostra no lançamento. Quando esse vídeo é cinematográfico e bem pensado, é assim que o público vai lembrar a marca desde o primeiro dia.",
   "Why does a launch need cinematic video?","The first impression of a new brand is the video it shows at launch. When that video is cinematic and well thought out, that is how people will remember the brand from day one."),
  ("Conseguem garantir que tudo fica pronto a tempo do lançamento?","Montamos o calendário de produção a partir da data de lançamento, a contar para trás, para garantir que cada peça fica pronta a tempo.",
   "Can you guarantee everything is ready in time for the launch?","We build the production calendar backwards from the launch date, so that every piece is ready on time."),
  ("Fazem só o vídeo, ou ajudam também na estratégia?","As duas coisas. O vídeo funciona melhor dentro de um plano maior, por isso ajudamos a pensar posicionamento visual, que conteúdo lançar, em que ordem e em que plataformas, antes de chegar à fase de filmagem.",
   "Do you only make the video, or help with strategy too?","Both. Video works best inside a bigger plan, so we help you think through visual positioning, what content to launch, in what order and on which platforms, before we get to the shoot."),
 ]),
]

COM = ("Comercial","Commercial")
SERV = ("Guião, filmagem, edição, color grading","Script, shoot, edit, colour grading")
UM = ("1 dia","1 day")
# logo = (marca, largura % da capa, altura do centro %); a da Dove já vem na imagem.
# r = proporção do filme. linha = posição na grelha da home.
FILMES = [
 dict(id="dove", nome="Dove", r=(16,9), dur="0:40", linha=1, tipo=COM, serv=SERV, rod=UM,
  facto=("“E se eu tivesse desistido do triplo salto?”","“What if I had given up the triple jump?”"),
  sobre=(["Pensámos este projeto para a Dove com uma imagem cuidada e próxima, fiel ao território de beleza real da marca.","Planeámos a captação e a pós-produção para manter o mesmo padrão visual em todos os cortes do projeto."],
         ["We conceived this project for Dove with a careful, close image, true to the brand's real beauty territory.","We planned the shoot and post-production to keep the same visual standard across every cut."]),
  proc=("Filmámos e fechámos a edição e o color grading com foco em transmitir cuidado e naturalidade, o tom que a Dove pede em cada peça.","We shot, edited and graded with a focus on care and naturalness, the tone Dove asks for in every piece.")),
 dict(id="puma", logo=('puma', 46, 50), nome="Puma", r=(9,16), dur="0:51", linha=1, tipo=COM, serv=SERV, rod=UM,
  facto=("Velocity Nitro Elite 4","Velocity Nitro Elite 4"),
  sobre=(["Pensámos este projeto para a Puma como o lançamento do ténis Velocity Nitro Elite 4, com qualidade de imagem de cinema para dar o peso certo ao lançamento.","Planeámos vários reels diferentes a partir do mesmo material, cada um focado num público específico."],
         ["We conceived this project for Puma as the launch of the Velocity Nitro Elite 4 running shoe, with cinema image quality to give the launch its proper weight.","We planned several different reels from the same footage, each one aimed at a specific audience."]),
  proc=("Centrámos o conceito em energia e movimento. Filmámos com a câmara sempre em movimento e fechámos vários cortes em edição e color grading, todos com o mesmo padrão visual.","We centred the concept on energy and movement. We kept the camera moving throughout and finished several cuts in the edit and grade, all to the same visual standard.")),
 dict(id="ergomotion", logo=('ergomotion', 25, 50), nome="Ergomotion", r=(16,9), dur="0:56", linha=2, tipo=COM, serv=SERV, rod=("2 dias, 2 sets","2 days, 2 sets"),
  facto=("Camas tecnológicas para atletas","Smart beds for athletes"),
  sobre=(["A Ergomotion faz camas tecnológicas para atletas, e a pré-produção deste projeto foi minuciosa para acertar essa mensagem antes de filmar.","Pensámos o spot para mostrar o conforto e a funcionalidade do produto em uso real."],
         ["Ergomotion makes smart beds for athletes, and pre-production on this project was meticulous, to get that message right before shooting.","We designed the spot to show the comfort and function of the product in real use."]),
  proc=("Filmámos em 2 sets diferentes ao longo de 2 dias. Chegámos a essa qualidade em tão pouco tempo graças à pré-produção bem feita.","We shot on 2 different sets over 2 days. Careful pre-production is what made that quality possible in so little time.")),
 dict(id="multiplo", logo=('multiplo', 34, 74), nome="Multiplo", r=(3,2), dur="0:38", linha=2, tipo=COM, serv=SERV, rod=("Vários dias","Several days"),
  facto=("Lançamento da marca, cinco filmes","Brand launch, five films"),
  sobre=(["Pensámos este projeto para a Multiplo como o lançamento de uma marca de roupa multifuncional, feita para qualquer utilidade, mas com uma só mensagem por trás de cada peça: força.","Planeámos uma série de spots, cada um a mostrar um uso diferente da roupa."],
         ["We conceived this project for Multiplo as the launch of a multifunctional clothing brand, made for any use but with a single message behind every piece: strength.","We planned a series of spots, each showing a different use for the clothes."]),
  proc=("Resumimos o conceito numa frase: várias formas de uso, uma só força. Filmámos em vários dias, com equipa reduzida, e fechámos a identidade visual em edição e color grading.","We summed up the concept in one line: many ways to wear it, one strength. We shot over several days with a small crew, and settled the visual identity in the edit and grade."),
  mais=[("multiplo-gymwear",("Gymwear","Gymwear"),"0:49"),("multiplo-atletico",("Atlético","Athletic"),"0:56"),("multiplo-corrida",("Corrida intensa","Intense run"),"0:54"),("multiplo-casual",("Casual corrida","Casual run"),"0:35")]),
 dict(id="mimosa-01", logo=('mimosa', 21, 56), nome="Mimosa Proteína", r=(16,9), dur="0:40", linha=3, tipo=COM, serv=SERV, rod=UM,
  facto=("Mais prático do que montar um shake","Easier than making a shake"),
  sobre=(["Pensámos este projeto para a Mimosa Proteína com uma mensagem simples: é muito mais prático abrir uma Mimosa Proteína do que montar um shake proteico em casa.","Construímos o vídeo em cima dessa comparação, com close-ups que valorizam a textura e a cor do produto."],
         ["We conceived this project for Mimosa Proteína around a simple message: opening a Mimosa Proteína is far easier than making a protein shake at home.","We built the film on that comparison, with close-ups that bring out the texture and colour of the product."]),
  proc=("Filmámos num dia, com equipa reduzida e fotografia macro, e fechámos a edição para deixar essa comparação clara em poucos segundos.","We shot in one day with a small crew and macro photography, and edited it so the comparison lands within seconds.")),
 dict(id="mimosa-02", logo=('mimosa', 21, 76), nome="Mimosa É Natural", r=(16,9), dur="0:17", linha=4, tipo=COM, serv=SERV, rod=UM,
  facto=("Campanha do Dia das Crianças","Children's Day campaign"),
  sobre=(["Na segunda campanha para a Mimosa, celebrámos o Dia das Crianças e destacámos novos produtos, mantendo a linguagem visual criada na primeira."],
         ["In our second campaign for Mimosa, we celebrated Children's Day and featured new products, keeping the visual language created in the first."]),
  proc=("Mantivemos o conceito visual da primeira campanha e adaptámos para o Dia das Crianças. Filmámos num dia com equipa reduzida.","We kept the visual concept of the first campaign and adapted it for Children's Day. We shot in one day with a small crew."),
  mais=[("mimosa-02-cao",("Foi o cão","It was the dog"),"0:17")]),
 dict(id="wise", logo=('wise', 26, 62), nome="Wise", r=(16,9), dur="0:52", linha=4, tipo=COM, serv=SERV, rod=UM,
  facto=("The wisest thing you can do","The wisest thing you can do"),
  sobre=(["A pré-produção deste filme foi longa, porque a mensagem precisava de ficar exata antes de filmar. “The wisest thing you can do” ficou como a frase principal.","Pensámos o vídeo para o público mais jovem, com um ritmo marcante que sustenta essa frase do início ao fim. Funciona em formato longo e cortado para redes sociais."],
         ["Pre-production on this film was long, because the message had to be exact before we shot. “The wisest thing you can do” became the main line.","We designed it for a younger audience, with a strong rhythm that carries that line from start to finish. It works in long form and cut down for social media."]),
  proc=("Filmámos num dia com equipa reduzida para manter agilidade, e fechámos a identidade visual em edição e color grading.","We shot in one day with a small crew to stay agile, and settled the visual identity in the edit and grade.")),
]
