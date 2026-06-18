PROJETO BORA!
DESENVOLVIMENTO.md

DESENVOLVIMENTO.md
Bora
Plataforma de gestão de festas e festivais — do aniversário da D. Helena ao festival de 5000+ pessoas em 7 dias

Como usar este documento
Este arquivo existe porque o Claude não possui memória entre conversas diferentes. Cada novo chat começa "do zero". Este documento é o que permite retomar o projeto Bora com segurança, contexto completo e continuidade de raciocínio.
Instrução para o Claude, ao início de qualquer novo chat sobre o Bora: Leia este documento inteiro antes de responder qualquer coisa. Ele contém quem é o autor do projeto, por que o projeto existe, quais decisões já foram tomadas (e por quê), e como o trabalho deve ser conduzido. Trate as decisões aqui registradas como já fechadas, a menos que o Vinicius peça explicitamente para reabrir a discussão. Não repita perguntas já respondidas aqui.
Instrução para o Vinicius: Sempre que finalizar uma sessão de trabalho (ou perceber que o limite de mensagens está perto), peça: "gera o resumo de continuidade do Bora". Esse resumo deve ser incorporado ao Log de Desenvolvimento deste arquivo antes de fechar o chat.

Sobre o autor do projeto
Vinicius Barcellos de Andrade, 37 anos.
    • 6+ anos de telemarketing — base de comunicação, escuta ativa, observação de processo. 
    • Passagens não concluídas em Gemologia e Música (UFES). 
    • Técnico em Rádio e TV (CEET Vasco Coutinho). 
    • Músico desde os 7 anos — bateria, percussão, e atualmente DJ. 
    • Curso de Python (120h) e MySQL (40h) pela plataforma Curso em Vídeo. 
    • Em transição de carreira: do audiovisual/eventos para tecnologia, com foco em Análise de Dados e, no horizonte, Machine Learning. 
    • Sem diploma de nível superior concluído até o momento; busca ingressar em Tecnólogo em ADS. 
    • Trabalha hoje como autodidata, construindo portfólio prático para conseguir uma oportunidade na área de desenvolvimento. 
    • Já trabalha em paralelo em outro projeto (Controle Financeiro pessoal/portfólio) em parceria com o ChatGPT — esse projeto é independente do Bora e não deve ser usado como fonte de código, mesmo em partes que pareçam reaproveitáveis (ex: módulo financeiro). O Bora nasce com identidade técnica própria. 
    • Mantém um repositório GitHub (github.com/viniciussandradee) com projetos como Ficha-Cadastral e camping-artistas-pipeline (este último, um pipeline de inscrição de artistas para festivais, em evolução para uma v3 junto ao GPT — projeto separado do Bora, mas relevante como experiência prévia no domínio). 
Nível técnico real observado (avaliado a partir do código do Controle Financeiro): Vinicius não é iniciante em arquitetura, mesmo sendo iniciante em tempo de experiência. Já demonstra, sem ajuda externa direta: separação em camadas (models/services/persistência/API), uso de Pydantic para validação, uso de Enum para tipos fechados, escrita atômica de arquivos para evitar corrupção de dados, serialização cuidadosa de tipos complexos (date → ISO 8601) pensando em portabilidade futura para SQLite/PostgreSQL. As explicações de código devem respeitar esse nível — não tratar como "abc" de programação, mas explicar com profundidade real os conceitos que são novos (Flask, HTML/CSS/JS, domínio de festivais).
Contexto pessoal relevante para o projeto: a companheira de Vinicius é produtora executiva de eventos e está prestes a trabalhar com o Universo Paralello, festival de referência no Brasil. A ideia do Bora nasceu dela — como forma de transformar a nova habilidade de desenvolvimento de Vinicius em uma oportunidade de geração de renda própria, sem depender de uma vaga de emprego incerta. Ela atuará como consultora de domínio pontual (não colaboradora full-time), com disponibilidade que tende a diminuir conforme se aproximam as datas de festivais reais.

Sobre o nome
Bora. Expressão regional do Espírito Santo usada como convite/chamada para sair ("Bora?" / "Bora!"). Escolhido por ser curto, memorável, regional, e por carregar o espírito do produto: simplicidade de convite, robustez de execução.

Objetivo do Produto
O Bora nasce de uma necessidade real e vivida, não de uma hipótese de mercado abstrata: Vinicius já trabalhou com produção/audiovisual de eventos; sua companheira é produtora executiva atuando desde pequenas produções até festivais de grande porte (Universo Paralello). A dor que o produto resolve foi sentida em primeira mão pelos dois.
Visão: uma plataforma de gestão de eventos que atenda, com a mesma seriedade, dois extremos de proporção:
    • Um aniversário particular de D. Helena, para ~150 pessoas, em um salão de festas. 
    • Um festival de música eletrônica no sul da Bahia, para 5000+ pessoas, durante 7 dias. 
A estratégia para resolver essa tensão de escala é a segmentação por pacotes de serviço (ex.: 3 níveis — a nomear quando chegarmos à etapa de produto), em vez de uma única solução "tamanho único". A mesma base de plataforma atende a todos, mas a profundidade funcional disponível varia por pacote.
Referência de mercado estudada: FestivalPro (festivalpro.com) — sistema de gestão de eventos B2B, no mercado desde 2018, usado em mais de 550 eventos, com módulos fortes em gestão de artistas (contratos, acreditação, riders, escalas), programação de palco, gestão de fornecedores e equipe, ticketing com QR code integrado a Stripe, e listas de convidados. É uma referência de maturidade de produto, mas otimizada para produtores profissionais de eventos grandes — o Bora se diferencia justamente por também abraçar a ponta pequena/informal do mercado (festas particulares, eventos comunitários), que o FestivalPro não tem como foco.

Filosofia de Desenvolvimento
Princípios definidos para este projeto (herdados, por escolha consciente do autor, da experiência com o projeto Controle Financeiro, e adaptados ao contexto do Bora):
    • Construção incremental. 
    • Explicação durante o desenvolvimento — Vinicius está aprendendo enquanto constrói; cada trecho de código relevante deve vir com explicação real, não apenas entregue. 
    • Funcionalidade antes de complexidade. 
    • Arquitetura suficiente para crescer, sem sobre-engenharia prematura. 
    • Conceitos acima de ferramentas. 
    • Backend antes do Frontend. 
    • Discussões arquiteturais sempre baseadas em argumentos técnicos. 
    • Decisões encerradas após consenso, evitando rediscussões desnecessárias — só reabrir se houver necessidade técnica comprovada ou pedido explícito do Vinicius. 
    • Documentação técnica permanente e versionada junto ao código (este arquivo + ROADMAP.md vivem dentro do repositório). 
Diretriz pedagógica específica — comparação Flask ↔ FastAPI: Vinicius já construiu o Controle Financeiro em FastAPI (com o GPT) e está aprendendo Flask aqui com o Claude, de forma deliberada e simultânea. Sempre que um conceito novo do Flask for introduzido por primeira vez, fazer um comparativo curto com o equivalente em FastAPI. Nas vezes seguintes, usar apenas uma referência breve entre parênteses, sem repetir a explicação completa — exceto quando a diferença for estruturalmente relevante (ex: Flask não tem validação automática de tipos via Pydantic como o FastAPI; isso precisa de solução explícita).

Stack Tecnológica
Backend: Python + Flask (escolha deliberada sobre Django, para aprender o "por baixo dos panos" antes de usar frameworks mais "mágicos" — alinhado ao objetivo de Vinicius de evoluir até Engenharia de Software e Machine Learning).
Frontend: HTML5 + CSS3 + JavaScript (Vinicius está no início do aprendizado dessas três tecnologias — primeira vez trabalhando com elas de forma prática).
Persistência: Caminho incremental, igual ao padrão já validado no Controle Financeiro:
    1. SQLite (primeira etapa funcional) 
    2. PostgreSQL (etapa de maturidade/produção) 
Ambiente de trabalho: VS Code, com Python, MySQL, Git já instalados e funcionando na máquina do Vinicius.
Modelo de negócio do produto (não da forma de trabalho, mas do Bora como produto): início via cobrança por evento (pagamento pontual por evento gerenciado), com potencial de evolução para SaaS por assinatura conforme demanda real. Pacotes de serviço diferenciados por porte/complexidade do evento.
Ferramentas de IA no processo: Claude (Bora) e ChatGPT (Controle Financeiro, camping-artistas-pipeline) são usados em projetos propositalmente separados, para fins de aprendizado comparativo e também para Vinicius decidir, com o tempo, com qual ferramenta prefere seguir investindo sua carreira. Não há mistura de código entre os dois ecossistemas.

Modelo de Trabalho Acordado
    • Sem uso do Claude Code por ora (sem custo adicional); trabalho 100% no chat web/app do Claude, no plano gratuito. 
    • Vinicius está estudando ativação da função de memória do Claude, mas o método principal de continuidade será este arquivo (DESENVOLVIMENTO.md) e o ROADMAP.md, versionados no Git — método já validado e testado por ele com o GPT em outro projeto. 
    • Ritmo de trabalho esperado: sessões diárias ou em intervalos curtos entre dias (exceto fins de semana), em blocos grandes, com fluxo alto — também pensando em geração de portfólio. 
    • Formulários/perguntas de múltipla escolha via ferramenta de UI não funcionam bem na interface do Vinicius — todas as perguntas devem ser feitas em texto corrido, nunca via ferramenta de formulário. 
    • Antes de retomar o Bora, Vinicius vai finalizar (ao menos o backend) do Controle Financeiro e subir no Git. A retomada do Bora começa, portanto, sem pressa de calendário. 

Lições Já Trazidas do Projeto Anterior (Controle Financeiro) — Relevantes para o Bora
    • Separação em camadas (models / services / persistência / API) funcionou bem e deve ser replicada em espírito no Bora (adaptada à realidade do Flask). 
    • Persistência incremental (estrutura simples → SQLite → PostgreSQL) é a estratégia correta, evitando complexidade prematura. 
    • Datas devem ser tratadas com cuidado de serialização desde o início (ISO 8601), pensando em portabilidade entre formatos de armazenamento. 
    • Escrita seguro de dados (evitar corrupção em caso de falha) é uma preocupação válida desde as primeiras versões com armazenamento em arquivo. 
    • Validação de integridade referencial (ex: uma movimentação só existe se a categoria existir) é um padrão de regra de negócio que se repetirá no Bora (ex: uma alocação de fornecedor só existe se o fornecedor e o evento existirem). 
    • Revisão geral de código ao término de cada sprint/etapa é uma prática que vale manter no Bora. 

Log de Desenvolvimento
2026-06-18 — Sessão de Fundação
Primeira conversa entre Vinicius e Claude sobre o projeto Bora. Não houve produção de código nesta sessão — o foco foi conhecimento mútuo, definição de identidade do projeto e alinhamento de processo de trabalho.
Decisões tomadas
    • Nome do projeto: Bora. 
    • Domínio do produto: gestão de festas e festivais, de pequeno a grande porte, via pacotes de serviço segmentados. 
    • Stack: Flask + HTML/CSS/JS + SQLite→PostgreSQL. 
    • MVP conceitual: combinação de módulo Operacional + Financeiro básico como núcleo demonstrável (ticketing entra depois). 
    • Modelo de negócio inicial do produto: cobrança por evento, com possível evolução para SaaS. 
    • Trabalho permanecerá no plano gratuito do Claude por ora; Claude Code avaliado como possível investimento futuro, não imediato. 
    • Continuidade entre chats será via arquivos .md versionados no Git (este arquivo + roadmap), não via memória automática (ainda em avaliação por Vinicius). 
    • Perguntas ao Vinicius devem sempre ser feitas em texto corrido, nunca via formulário de múltipla escolha. 
    • Conceitos novos de Flask devem ser comparados ao FastAPI já conhecido por Vinicius, na primeira aparição de cada conceito. 
    • Código e conteúdo do projeto Controle Financeiro (com o GPT) não serão reaproveitados no Bora, mesmo em módulos financeiros futuros — o Bora é construído do zero. 
Material analisado nesta sessão
    • Site de referência FestivalPro (festivalpro.com) — estudo de mercado comparável. 
    • Repositório GitHub de Vinicius (Ficha-Cadastral, camping-artistas-pipeline). 
    • Documentação e código completos do projeto Controle Financeiro (FastAPI), usados como avaliação de nível técnico real do autor. 
Situação do Projeto
Projeto na fase de concepção. Nenhuma linha de código do Bora foi escrita ainda. Próxima sessão começará a estrutura inicial do projeto (ver ROADMAP.md).
Próximo ciclo
Vinicius vai finalizar o backend do Controle Financeiro e subir ao Git antes de retomar o Bora. Quando retomar, a primeira tarefa técnica é a definida na Fase 0 do ROADMAP.md.

Aqui está o resumo de continuidade — cola no DESENVOLVIMENTO.md no bloco do Log de Desenvolvimento:

2026-06-18 — Sessão de Desenvolvimento — Fase 0
Primeira sessão de código do Bora. Saímos do zero e construímos a base completa do backend.
O que foi feito:
Ambiente: .venv criado em /home/catraca/Documentos/VSCODE/bora/.venv, pip instalado via curl, Flask 3.1.3 instalado, requirements.txt gerado.
Estrutura de pastas criada:
bora/
├── backend/
│   ├── models/
│   ├── services/
│   ├── routes/
│   ├── persistencia/
│   ├── dados/
│   ├── config.py
│   └── main.py
├── DESENVOLVIMENTO.md
├── ROADMAP.md
├── GLOSSARIO.md
└── .gitignore
Arquivos escritos:

backend/main.py — aplicação Flask com Blueprint registrado, "Hello, Bora!" confirmado no navegador
backend/config.py — classes Config, DesenvolvimentoConfig, ProducaoConfig
backend/models/evento.py — entidade Evento com @dataclass, Porte como Enum, métodos para_dict() e de_dict()
backend/persistencia/eventos_persistencia.py — funções _carregar_dados(), _salvar_dados(), salvar_evento(), listar_eventos()
backend/services/eventos_service.py — funções criar_evento() e listar_eventos(), geração de UUID
backend/routes/eventos_routes.py — Blueprint eventos_bp, rotas GET e POST para /eventos
GLOSSARIO.md — convenções de nomenclatura definidas

Decisões tomadas nesta sessão:

Padrão de nomenclatura de arquivos: evento.py em models, eventos_service.py em services, eventos_persistencia.py em persistencia, eventos_routes.py em routes
Português-BR para nomenclaturas de domínio e escolhas do projeto; inglês mantido para convenções universais de dev (config, default, debug, models, services)
Underscore _ antes de funções internas de módulo (_carregar_dados, _salvar_dados) — padrão adotado a partir desta sessão
dataclass como solução de modelagem no lugar do Pydantic
Persistência inicial em JSON com escrita segura via arquivo .tmp
Glossário criado e será atualizado conforme o projeto evoluir

Encerramento da sessão 2026-06-18:
- v0.1.0 commitada e publicada no GitHub
- Repositório: https://github.com/viniciussandradee/bora
- Branch principal: main
- README.md criado com seção de colaboração com IA
- Próxima sessão começa pela decisão de validação de dados no Flask (único item pendente da Fase 0)