# Library Management System API

## Project Overview

This is a **Library Management System** built using **FastAPI**.
It allows managing authors, books, members, borrow records, reviews, and notifications.

The project follows a **clean architecture** with separate layers for API, services, repositories, and models.

---

## Technologies Used

* **FastAPI** – Backend framework
* **PostgreSQL + SQLAlchemy** – Relational database
* **MongoDB + Beanie** – NoSQL database (logs, reviews, notifications)
* **Alembic** – Database migrations
* **Docker & Docker Compose** – Containerization
* **Pydantic** – Data validation

---

## Project Structure

```
library-management/
│
├── app/
│   ├── api/
│   ├── models/
│   ├── schemas/
│   ├── repositories/
│   ├── services/
│   ├── documents/
│   ├── utils/
│   ├── dependencies/
│   └── main.py
│
├── docker/
├── migrations/
├── docker-compose.yml
├── requirements.txt
├── pyproject.toml
├── Makefile
└── README.md
```

---

## Setup Instructions

### 🔹 1. Clone the Repository

```
git clone <your-repo-link>
cd library-management
```

---

### 🔹 2. Create `.env` File

```
DATABASE_URL=postgresql://<username>:<password>@<host>:5432/<db_name>
MONGO_URL=mongodb://<host>:27017
```

---

### 🔹 3. Run with Docker

```
docker-compose up --build
```

---

### 🔹 4. Access API

Open browser:

```
http://localhost:8000/docs
```

Swagger UI will open

---

## Available Commands (Makefile)

```
make up        # Run project
make down      # Stop project
make restart   # Restart project
make migrate   # Run migrations
make run       # Run locally without Docker
```

---

## Features

* Author Management (CRUD)
* Book Management
* Member Management
* Borrow & Return System
* Reviews (MongoDB)
* Notifications System
* Activity Logging

---

## Error Handling

* Custom `AppException` used for business errors
* Global exception handlers for safe responses
* Database errors handled with rollback

---

##  Author

**Bilawal Khan**
BS Computer Science Student

---

## License

This project is for educational purposes.
