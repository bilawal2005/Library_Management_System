
up:
	docker-compose up --build

down:
	docker-compose down

restart:
	docker-compose down
	docker-compose up --build

migrate:
	alembic upgrade head

migration:
	alembic revision --autogenerate -m "new migration"

env-init:
	cp .env.example .env

run:
	uvicorn app.main:app --reload

install:
	pip install --upgrade pip
	pip install -e .[dev]
	
format:
	black .
	isort .

lint:
	flake8