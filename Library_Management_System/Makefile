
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
	uvicorn app.main:app --reload

install:
	pip install --upgrade pip
	pip install -e .[dev]
	
format:	
	black .
	isort .

lint:
	flake8