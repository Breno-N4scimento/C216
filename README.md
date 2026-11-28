# Oficina Fácil

Sistema web de gerenciamento para oficinas mecânicas, desenvolvido como projeto final da disciplina C216.

O Oficina Fácil permite organizar informações de clientes, veículos e peças em um único ambiente, oferecendo operações de cadastro, consulta, atualização e exclusão de registros.

## Demonstração

**Vídeo de apresentação:** https://drive.google.com/file/d/1FpEZZSHH4ncQUQGppepFPQvSIrl58N3X/view?usp=drive_link

## Funcionalidades

- **Clientes:** cadastro, consulta, edição e exclusão de clientes.
- **Veículos:** gerenciamento de veículos, com associação aos respectivos clientes.
- **Peças:** cadastro e gerenciamento de peças, incluindo descrição, código, preço e quantidade em estoque.
- **Interface integrada:** comunicação entre frontend e backend por meio de uma API REST.
- **Persistência:** armazenamento dos dados em banco de dados PostgreSQL.

## Tecnologias utilizadas

### Backend
- Python 3.14
- FastAPI
- SQLAlchemy
- Pydantic
- PostgreSQL
- Alembic
- Poetry
- Pytest
- Ruff

### Frontend
- JavaScript
- React
- Vite
- Tailwind CSS
- Biome
- Vitest
- React Testing Library
- Playwright

### Infraestrutura e ferramentas
- Docker
- Docker Compose
- Git e GitHub
- GitHub Actions

## Arquitetura do projeto

O projeto utiliza uma arquitetura separada entre frontend e backend, com responsabilidades distribuídas em camadas.

### Backend

O backend disponibiliza uma API REST desenvolvida com FastAPI e organizada da seguinte maneira:

- `models/`: representação das tabelas do banco de dados utilizando SQLAlchemy.
- `schemas/`: definição e validação dos dados utilizando Pydantic.
- `repositories/`: operações de acesso e persistência dos dados.
- `services/`: implementação das regras de negócio.
- `routes/`: definição dos endpoints da API.
- `database/`: configuração da conexão com o PostgreSQL.
- `migrations/`: controle de alterações do banco utilizando Alembic.
- `tests/`: testes unitários e de integração.

### Frontend

O frontend foi desenvolvido com React e organizado em componentes reutilizáveis:

- `components/`: componentes da interface.
- `services/`: funções responsáveis pela comunicação HTTP com o backend.
- `App.jsx`: organização dos módulos e navegação da aplicação.
- `main.jsx`: inicialização da aplicação.
- `tests/`: testes unitários, de integração e E2E.

O componente de gerenciamento CRUD é reutilizado nos módulos de clientes, veículos e peças, evitando duplicação de estruturas e facilitando a manutenção.

## Estrutura do repositório

```text
C216/
├── .github/
│   └── workflows/
│       ├── CI_backend.yaml
│       └── CI_frontend.yaml
├── backend/
│   ├── app/
│   ├── migrations/
│   ├── tests/
│   ├── Dockerfile
│   ├── pyproject.toml
│   └── alembic.ini
├── frontend/
│   ├── src/
│   ├── tests/
│   ├── Dockerfile
│   ├── package.json
│   └── vite.config.js
├── docker-compose.yml
├── Makefile
├── .env.example
└── README.md
```

## Requisitos para execução

Para executar o projeto, é necessário ter instalado:

- Docker
- Docker Compose
- Git

Para execução local sem Docker, também são necessários Python, Poetry e Node.js com npm.

## Configuração do ambiente

Clone o repositório:

```bash
git clone https://github.com/Breno-N4scimento/C216.git
cd C216
```

Crie o arquivo de variáveis de ambiente a partir do exemplo:

```bash
cp .env.example .env
```

No Windows PowerShell, também é possível utilizar:

```powershell
Copy-Item .env.example .env
```

As variáveis disponíveis no `.env.example` incluem:

| Variável | Descrição |
|---|---|
| `POSTGRES_USER` | Usuário do PostgreSQL |
| `POSTGRES_PASSWORD` | Senha do PostgreSQL |
| `POSTGRES_DB` | Nome do banco de dados |
| `DATABASE_URL` | URL de conexão utilizada pelo backend |
| `VITE_API_URL` | Endereço da API utilizado pelo frontend |

## Executando com Docker

Na raiz do projeto, execute:

```bash
docker compose up -d --build
```

Esse comando constrói as imagens e inicia os serviços principais.

A aplicação ficará disponível nos seguintes endereços:

| Serviço | Endereço |
|---|---|
| Frontend | http://localhost:8080 |
| Backend | http://localhost:8000 |
| Documentação da API (Swagger) | http://localhost:8000/docs |
| PostgreSQL | localhost:5432 |

Para consultar os containers:

```bash
docker compose ps
```

Para visualizar os logs:

```bash
docker compose logs -f
```

Para parar os serviços sem remover os dados persistidos:

```bash
docker compose down
```

## Banco de dados e migrações

O PostgreSQL é utilizado para armazenar os dados da aplicação. O SQLAlchemy realiza o mapeamento entre as entidades Python e as tabelas do banco.

As alterações na estrutura do banco são controladas pelo Alembic.

Para executar as migrações manualmente no ambiente local:

```bash
cd backend
poetry run alembic upgrade head
```

## Testes automatizados

O projeto possui testes em diferentes níveis para verificar o funcionamento das aplicações.

### Backend

Os testes são desenvolvidos com Pytest e divididos em:

- Testes unitários: verificam comportamentos e regras das funcionalidades.
- Testes de integração: verificam a comunicação entre as camadas e a persistência no banco de dados.

Para executar:

```bash
cd backend
poetry run pytest tests/unit -v
poetry run pytest tests/integration -v
```

### Frontend

Os testes utilizam Vitest e React Testing Library para verificar componentes e integração da interface.

```bash
cd frontend
npm install
npm run test
```

Os testes E2E utilizam Playwright para validar o funcionamento da interface integrada à API e ao banco de dados de teste.

O ambiente isolado de testes utiliza os serviços `db-test` e `backend-test`, disponibilizando a API na porta 8001.

Com esses serviços em execução, execute:

```bash
cd frontend
npx playwright test
```

### Verificações de código

O backend utiliza Ruff e o frontend utiliza Biome para análise e padronização do código.

```bash
# Backend
cd backend
poetry run ruff check .

# Frontend
cd frontend
npm run check
```

## Integração contínua

O projeto utiliza GitHub Actions para automatizar verificações a cada push e pull request.

Existem dois workflows:

- **CI - Backend:** verifica a configuração do projeto, executa o Ruff e os testes unitários e de integração.
- **CI - Frontend:** verifica a formatação e qualidade do código, realiza o build e executa os testes unitários e de integração.

## Makefile

O projeto disponibiliza um Makefile na raiz para facilitar a execução de tarefas comuns.

Alguns comandos disponíveis:

| Comando | Descrição |
|---|---|
| `make install` | Instala as dependências do backend |
| `make run` | Executa o backend localmente |
| `make test` | Executa os testes do backend |
| `make lint` | Verifica o backend com Ruff |
| `make frontend-install` | Instala as dependências do frontend |
| `make frontend-run` | Executa o frontend localmente |
| `make frontend-test` | Executa os testes do frontend |
| `make frontend-e2e` | Executa os testes E2E |
| `make docker-up` | Inicia os containers |
| `make docker-down` | Para os containers |
| `make docker-ps` | Exibe o status dos containers |
| `make help` | Exibe os comandos disponíveis |

**Observação:** os comandos do Makefile foram configurados considerando o ambiente Windows utilizado durante o desenvolvimento.

## Considerações finais

O Oficina Fácil foi desenvolvido com o objetivo de aplicar, de maneira integrada, os conceitos de desenvolvimento full-stack, arquitetura em camadas, APIs REST, persistência relacional, testes automatizados, conteinerização e integração contínua trabalhados durante a disciplina C216.
