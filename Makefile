E2E_COMPOSE := docker compose -p pairsched-e2e -f docker-compose.e2e.yml

dev:
	docker compose up

dev-build:
	docker compose up --build

e2e-up:
	$(E2E_COMPOSE) up -d

e2e-up-build:
	$(E2E_COMPOSE) up -d --build

e2e-down:
	$(E2E_COMPOSE) down

e2e-wipe:
	$(E2E_COMPOSE) down -v

e2e-logs:
	$(E2E_COMPOSE) logs -f

e2e-run: e2e-wipe e2e-up
	@echo "Waiting for backend on :8001..."
	@until curl -sf http://localhost:8001/auth/csrf/ > /dev/null 2>&1; do sleep 1; done
	@echo "Waiting for frontend on :5174..."
	@until curl -sf http://localhost:5174 > /dev/null 2>&1; do sleep 1; done
	cd Frontend && CYPRESS_BASE_URL=http://localhost:5174 CYPRESS_apiUrl=http://localhost:8001 npx cypress run --spec 'cypress/e2e/full-stack/**'
	$(E2E_COMPOSE) down -v

prod:
	docker compose -f docker-compose.yml -f docker-compose.prod.yml up

prod-build:
	docker compose -f docker-compose.yml -f docker-compose.prod.yml up --build

down:
	docker compose down

down-prod:
	docker compose -f docker-compose.yml -f docker-compose.prod.yml down

logs:
	docker compose logs -f

clean:
	docker compose down -v

RUFF := $(shell command -v ruff 2>/dev/null || echo Backend/venv/bin/ruff)

format:
	npx prettier --write .
	$(RUFF) format Backend

format-check:
	npx prettier --check .
	$(RUFF) format --check Backend
	$(RUFF) check Backend

.PHONY: dev dev-build prod prod-build down down-prod logs clean format format-check e2e-up e2e-up-build e2e-down e2e-wipe e2e-logs e2e-run
