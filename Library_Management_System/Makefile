
VENV = .venv
PYTHON = ${VENV}\Scripts\python.exe
PIP = ${PYTHON} -m pip

BLACK = ${PYTHON} -m black
ISORT = ${PYTHON} -m isort
FLAKE8 = ${PYTHON} -m flake8

venv:
	python3 -m venv ${VENV}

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
	copy .env.example .env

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