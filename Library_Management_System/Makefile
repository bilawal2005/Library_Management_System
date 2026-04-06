
up:
	docker-compose up --build

down:
	docker-compose down

restart:
	docker-compose down
	docker-compose up --build

migrate:
	alembic upgrade head

makemigration:
	alembic revision --autogenerate -m "new migration"

run:
	uvicorn app.main:app --reload

install:
	pip install -r requirements.txt

format:
	black .
	isort .

lint:
	flake8