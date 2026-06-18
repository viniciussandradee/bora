# Glossário — Projeto Bora

## Regra Geral de Nomenclatura

O Bora adota português-BR como língua padrão para nomenclaturas que são escolhas
do projeto. Inglês é mantido quando for convenção universal reconhecida por qualquer
desenvolvedor, independente de origem.

## O que permanece em inglês

- Palavras-chave do Python: `class`, `def`, `return`, `import`, `if`, `True`, `False`
- Nomes de bibliotecas: `flask`, `os`, `json` e similares
- Convenções universais de arquitetura: `models/`, `services/`
- Termos universais no vocabulário de dev: `config`, `default`, `debug`, `testing`, `routes`
- Atributos e métodos exigidos pelo Flask internamente

## O que vai em português-BR

- Nomes de classes de domínio do negócio: `Evento`, `Fornecedor`, `Equipe`
- Nomes de configurações próprias do projeto: `DesenvolvimentoConfig`, `ProducaoConfig`
- Variáveis de ambiente próprias: `CHAVE_SECRETA`
- Comentários e docstrings
- Nomes de arquivos que são particularidades do projeto

## Camadas da Arquitetura

| Pasta | Responsabilidade | Padrão de nome do arquivo |
|---|---|---|
| `models/` | Definição das entidades do domínio | `entidade.py` |
| `services/` | Regras de negócio | `entidade_service.py` |
| `routes/` | Endpoints da API | `entidade_routes.py` |
| `persistencia/` | Leitura e escrita de dados | `entidade_persistencia.py` |
| `dados/` | Arquivos de dados (JSON na fase inicial) | `entidade.json` |

## Convenções de código

- Funções internas de um módulo (não destinadas a uso externo) levam `_` antes do nome: `_carregar_dados()`, `_salvar_dados()`
- Funções públicas do módulo (destinadas a outros arquivos) ficam sem `_`: `salvar_evento()`, `listar_eventos()`

## Entidades do Domínio

| Entidade | Arquivo | Status |
|---|---|---|
| `Evento` | `models/evento.py` | ✔ Criado |
| `Fornecedor` | `models/fornecedor.py` | ⬜ Pendente |
| `Equipe` | `models/equipe.py` | ⬜ Pendente |

