
VENV = .venv
PYTHON = ${VENV}/bin/python
PIP = ${PYTHON} -m pip

BLACK = ${PYTHON} -m black
ISORT = ${PYTHON} -m isort
FLAKE8 = ${PYTHON} -m flake8

venv:
	python3 -m venv ${VENV}

up:
	docker compose up --build -d

down:
	docker compose down

restart:
	docker compose down
	docker compose up --build -d

migrate:
	docker compose exec app alembic upgrade head

migration:
	docker compose exec app alembic revision --autogenerate -m "$(m)"

env-init:
	cp .env.example .env

run:
	${PYTHON} -m uvicorn app.main:app --reload

install:

	${PIP} install --upgrade pip
	${PIP} install -e .[dev]
	
format:	
	${BLACK} .
	${ISORT} .

lint:
	${FLAKE8} .
