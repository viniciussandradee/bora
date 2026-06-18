PROJETO BORA!

ROADMAP.md

ROADMAP.md
Bora — Roadmap
Este roadmap é vivo: deve ser atualizado ao final de cada sprint/etapa, marcando o que foi concluído e ajustando o que vier a seguir. Itens concluídos marcados com ✔, pendentes com ⬜.

Fase 0 — Ambientação e Arquitetura Inicial
Objetivo: sair do zero técnico do Bora com uma base sólida, sem pressa, replicando em espírito as boas decisões já validadas no Controle Financeiro — mas com identidade e código inteiramente novos.
⬜ Definir estrutura de pastas inicial do backend (equivalente a models/, services/, persistência/, mas adaptado às convenções do Flask). ⬜ Configurar ambiente virtual Python para o Bora (separado do Controle Financeiro). ⬜ Primeira aplicação Flask funcional ("Hello, Bora!") — primeiro contato direto com o framework, com comparação a como o mesmo seria feito em FastAPI. ⬜ Definir como o Bora vai lidar com validação de dados no Flask (decisão pendente: Pydantic junto com Flask, ou outra abordagem) — comparar com a validação automática que o FastAPI já dava de graça. ⬜ Modelagem inicial de entidades-núcleo do domínio (rascunho, sujeito a evolução):
    • Evento (nome, datas, porte/pacote, local) 
    • Pacote de Serviço (nível, funcionalidades incluídas) 
    • Fornecedor 
    • Equipe/Staff 
    • Movimentação Financeira do Evento (orçamento, custo, categoria) ⬜ Decisão de persistência inicial: estrutura simples (ex: JSON, como no Controle Financeiro) ou já partir direto para SQLite — a avaliar no momento, conforme energia e tempo disponíveis. ⬜ Criar requirements.txt inicial. ⬜ Primeiro commit do Bora no Git, com este DESENVOLVIMENTO.md e este ROADMAP.md já dentro do repositório. 

Fase 1 — Núcleo Operacional + Financeiro Básico (MVP demonstrável)
Objetivo: ter algo demonstrável em portfólio e usável como piloto real de comercialização (ex: para o primeiro evento real ao alcance do Vinicius/companheira).
⬜ Cadastro de Evento (criar, listar, visualizar). ⬜ Cadastro de Fornecedores vinculados a um Evento. ⬜ Cadastro de Equipe/Staff vinculado a um Evento. ⬜ Cronograma básico (datas/horários de atividades dentro do evento). ⬜ Módulo financeiro básico do evento: orçamento previsto vs. custo real, por categoria. ⬜ Regras de integridade referencial (ex: um fornecedor só pode ser alocado a um evento existente). ⬜ API REST organizada por recurso (Eventos, Fornecedores, Equipe, Financeiro). ⬜ Persistência migrada para SQLite (se a Fase 0 tiver optado por algo mais simples antes). ⬜ Primeira versão dos 3 pacotes de serviço refletida no sistema (mesmo que de forma simples: o pacote escolhido no cadastro do evento habilita/desabilita módulos).

Fase 2 — Frontend
Objetivo: interface web consumindo a API já construída nas fases anteriores.
⬜ Estrutura inicial de páginas HTML. ⬜ Estilização CSS (identidade visual do Bora a definir). ⬜ Integração via JavaScript com os endpoints da API. ⬜ Telas mínimas: criação/listagem de evento, visão de fornecedores/equipe, visão financeira do evento. ⬜ Adaptação de interface conforme pacote de serviço do evento (visual simplificado para D. Helena, visual robusto para eventos grandes).

Fase 3 — Ticketing (entrada planejada, não imediata)
Objetivo: módulo de venda de ingressos e check-in, inspirado no que o FestivalPro oferece, mas avaliado com cautela por envolver pagamentos e compliance.
⬜ Estudo de viabilidade: comissão sobre venda vs. funcionalidade incluída no pacote. ⬜ Geração de ingresso com QR Code. ⬜ Check-in no local (leitura de QR Code). ⬜ Integração com gateway de pagamento (a definir).

Fase 4 — Evoluções Futuras (sem ordem fixa ainda)
A definir conforme necessidade real do produto e validação com usuários (incluindo a companheira de Vinicius como consultora de domínio). Candidatos já considerados:
⬜ Autenticação de usuários (organizador, equipe, fornecedor com acessos diferentes). ⬜ Deploy em produção. ⬜ Containerização (Docker). ⬜ Migração de SQLite para PostgreSQL. ⬜ Testes automatizados. ⬜ Gestão de artistas (contratos, riders, escalas de palco) — funcionalidade-chave observada no FestivalPro, relevante principalmente para o pacote de eventos de maior porte. ⬜ Lista de convidados / controle de acesso para eventos privados (relevante para o perfil "D. Helena"). ⬜ Indicadores e relatórios pós-evento.

Horizonte de Longo Prazo (Machine Learning / Engenharia de Software)
Não faz parte do MVP, mas registrado aqui porque é alinhado ao objetivo de carreira do Vinicius e ao potencial real do domínio do Bora. Candidatos a explorar quando o produto tiver dados reais suficientes:
⬜ Previsão de público por evento (com base em histórico). ⬜ Otimização de alocação de recursos/fornecedores. ⬜ Detecção de padrões anômalos em ticketing (potencial fraude). ⬜ Recomendação de fornecedores com base em eventos similares.

Notas de Uso deste Roadmap
    • Ao final de cada sessão de trabalho relevante, atualizar os itens concluídos (⬜ → ✔) e registrar no Log de Desenvolvimento do DESENVOLVIMENTO.md. 
    • Reordenar fases é permitido se a necessidade real do projeto indicar isso — mas qualquer reordenação deve vir acompanhada de uma justificativa técnica registrada no DESENVOLVIMENTO.md, seguindo a filosofia de "decisões encerradas após consenso". 

✔ Definir estrutura de pastas inicial do backend
✔ Configurar ambiente virtual Python para o Bora
✔ Primeira aplicação Flask funcional ("Hello, Bora!")
✔ Modelagem inicial da entidade Evento
✔ Decisão de persistência: JSON na fase inicial
✔ Criar requirements.txt inicial
✔ Primeiro commit do Bora no Git
⬜ Definir validação de dados no Flask