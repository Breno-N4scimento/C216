
PYTHON = python
POETRY = $(PYTHON) -m poetry
BACKEND_DIR = backend
FRONTEND_DIR = frontend
NPM = npm.cmd
NPX = npx.cmd

# Backend

install:
	cd $(BACKEND_DIR) && $(POETRY) install

run:
	cd $(BACKEND_DIR) && $(POETRY) run uvicorn app.main:app --reload

test: test-db
	cd $(BACKEND_DIR) && $(POETRY) run pytest -v

test-db:
	docker compose up -d --wait db
	$(PYTHON) -c "import subprocess; result = subprocess.run(['docker', 'compose', 'exec', '-T', 'db', 'psql', '-U', 'postgres', '-d', 'postgres', '-tAc', \"SELECT 1 FROM pg_database WHERE datname = 'backend_test_db'\"], capture_output=True, text=True, check=True); exists = result.stdout.strip() == '1'; print('Banco de testes já existe.' if exists else 'Criando banco de testes...'); subprocess.run(['docker', 'compose', 'exec', '-T', 'db', 'psql', '-U', 'postgres', '-d', 'postgres', '-c', 'CREATE DATABASE backend_test_db;'], check=True) if not exists else None"

lint:
	cd $(BACKEND_DIR) && $(POETRY) run ruff check .

format:
	cd $(BACKEND_DIR) && $(POETRY) run ruff format .

clean:
	cd $(BACKEND_DIR) && $(PYTHON) -c "import shutil; shutil.rmtree('__pycache__', ignore_errors=True)"


# Frontend

frontend-install:
	cd $(FRONTEND_DIR) && $(NPM) ci

frontend-run:
	cd $(FRONTEND_DIR) && $(NPM) run dev

frontend-build:
	cd $(FRONTEND_DIR) && $(NPM) run build

frontend-test:
	cd $(FRONTEND_DIR) && $(NPM) run test

frontend-lint:
	cd $(FRONTEND_DIR) && $(NPM) run lint

frontend-format:
	cd $(FRONTEND_DIR) && $(NPM) run format

frontend-check:
	cd $(FRONTEND_DIR) && $(NPM) run check

frontend-e2e:
	cd $(FRONTEND_DIR) && $(NPX) playwright test


# Docker

docker-build:
	docker compose build

docker-up:
	docker compose up -d

up-build:
	docker compose up -d --build

docker-down:
	docker compose down

docker-logs:
	docker compose logs -f

docker-restart:
	docker compose restart

docker-ps:
	docker compose ps

docker-clean:
	docker compose down


# Testes E2E

e2e-up:
	docker compose up -d --build backend-test

e2e:
	docker compose up -d --build backend-test
	cd $(FRONTEND_DIR) && $(NPX) playwright test


# Verificações gerais

check:
	cd $(BACKEND_DIR) && $(POETRY) run ruff check .
	cd $(BACKEND_DIR) && $(POETRY) run pytest -v
	cd $(FRONTEND_DIR) && $(NPM) run check
	cd $(FRONTEND_DIR) && $(NPM) run test
	cd $(FRONTEND_DIR) && $(NPM) run build
	docker compose up -d --build backend-test
	cd $(FRONTEND_DIR) && $(NPX) playwright test


# Ajuda

help:
	@echo "Comandos disponíveis:"
	@echo ""
	@echo "Backend:"
	@echo "  make install          - Instala dependências"
	@echo "  make run              - Executa o backend"
	@echo "  make test             - Executa os testes do backend"
	@echo "  make lint             - Verifica o backend com Ruff"
	@echo "  make format           - Formata o backend"
	@echo ""
	@echo "Frontend:"
	@echo "  make frontend-install - Instala dependências"
	@echo "  make frontend-run     - Executa o frontend"
	@echo "  make frontend-build   - Gera o build"
	@echo "  make frontend-test    - Executa testes unitários e integração"
	@echo "  make frontend-check   - Verifica o código com Biome"
	@echo "  make frontend-e2e     - Executa testes E2E"
	@echo ""
	@echo "Docker:"
	@echo "  make docker-build     - Constrói as imagens"
	@echo "  make docker-up        - Inicia os containers"
	@echo "  make up-build         - Constrói e inicia os serviços"
	@echo "  make docker-down      - Para os containers"
	@echo "  make docker-logs      - Exibe os logs"
	@echo "  make docker-ps        - Mostra o status"
	@echo "  make docker-clean     - Para os containers sem apagar volumes"
	@echo ""
	@echo "Testes e verificações:"
	@echo "  make e2e-up           - Inicia o ambiente de testes E2E"
	@echo "  make e2e              - Inicia o ambiente e executa E2E"
	@echo "  make check            - Executa as verificações gerais"


.PHONY: install run test test-db lint format clean \
frontend-install frontend-run frontend-build frontend-test \
frontend-lint frontend-format frontend-check frontend-e2e \
docker-build docker-up up-build docker-down docker-logs \
docker-restart docker-ps docker-clean e2e-up e2e check help
