# 🎉 Bora!

> Plataforma de gestão de festas e festivais — do aniversário da D. Helena ao festival de 5000+ pessoas em 7 dias.

---

## 🚧 Status do Projeto

🟡 **Versão Atual:** `v0.1.0`

✅ Fase 0 concluída — estrutura base do backend  
🚀 Em desenvolvimento ativo.

---

## 🎯 Sobre o Projeto

O **Bora** nasce de uma necessidade real vivida por produtores de eventos de diferentes portes. A plataforma resolve a gestão completa de um evento — do financeiro ao operacional — com a mesma seriedade para uma festa particular de 150 pessoas e para um festival de música eletrônica de 5000+ pessoas durante 7 dias.

A estratégia de atendimento é a segmentação por pacotes de serviço, onde a mesma base de plataforma atende a todos, mas a profundidade funcional disponível varia por pacote.

---

## 🛠️ Tecnologias

| Tecnologia | Utilização |
|---|---|
| 🐍 Python | Linguagem principal |
| 🌶️ Flask | API REST |
| 🗂️ JSON | Persistência inicial |
| 🗄️ SQLite | Persistência — próxima etapa |
| 🐘 PostgreSQL | Persistência — produção |
| 🌱 Git | Versionamento |
| 🐙 GitHub | Publicação |

---

## 🏛️ Arquitetura

backend/

├── models/        # Entidades do domínio

├── services/      # Regras de negócio

├── routes/        # Endpoints da API

├── persistencia/  # Leitura e escrita de dados

├── dados/         # Arquivos de dados (JSON)

├── config.py      # Configurações da aplicação

└── main.py        # Ponto de entrada
---

## 🗺️ Roadmap

### ✅ Fase 0 — Ambientação e Arquitetura Inicial
Estrutura base do backend concluída.

### 🔄 Fase 1 — Núcleo Operacional + Financeiro Básico
Cadastro de eventos, fornecedores, equipe e módulo financeiro básico.

### 📌 Fases Futuras
- Frontend (HTML/CSS/JS)
- Ticketing com QR Code
- Autenticação de usuários
- Deploy em produção

---

## 🚀 Como executar

**1. Clone o projeto**
```bash
git clone https://github.com/viniciussandradee/bora.git
```

**2. Entre na pasta**
```bash
cd bora
```

**3. Crie e ative o ambiente virtual**
```bash
python3 -m venv .venv --without-pip
source .venv/bin/activate
curl https://bootstrap.pypa.io/get-pip.py | python3
```

**4. Instale as dependências**
```bash
pip install -r requirements.txt
```

**5. Execute**
```bash
python3 backend/main.py
```

A API estará disponível em: http://127.0.0.1:5000
---

## 📚 Documentação

- 📜 `DESENVOLVIMENTO.md` — histórico de decisões e log de desenvolvimento
- 🧭 `ROADMAP.md` — fases e evolução do projeto
- 📖 `GLOSSARIO.md` — convenções de nomenclatura

---
## 🤖 Desenvolvimento com IA

Este projeto é desenvolvido em colaboração com **Claude (Anthropic)**, utilizado como parceiro de desenvolvimento — não como gerador automático de código. Cada decisão arquitetural, nomenclatura e linha de código passa pela revisão e aprovação do autor. A IA participa como ferramenta de aprendizado, discussão técnica e aceleração do desenvolvimento.

---

## 👨‍💻 Autor

**Vinicius Andrade**

Projeto desenvolvido como parte do portfólio prático em transição de carreira para Tecnologia — com foco em Análise de Dados e Engenharia de Software.