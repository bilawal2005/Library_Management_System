
VENV = .venv/bin/activate
PIP = .venv/bin/pip
PYTHON = .venv/bin/python

BLACK = .venv/bin/black
ISORT = .venv/bin/isort
FLAKE8 = .venv/bin/flake8

VENV:
	python3 -m venv .venv

up:
	docker-compose up --build

down:
	docker-compose down

restart:
	docker-compose down
	docker-compose up --build

migrate:
	docker-compose exec app alembic upgrade head

migration:
	docker-compose exec app alembic revision --autogenerate -m "$(m)"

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