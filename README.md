# Task Management REST API

A RESTful backend application developed using FastAPI,
PostgreSQL and SQLAlchemy.

## Technologies Used

- Python
- FastAPI
- Uvicorn
- PostgreSQL
- SQLAlchemy
- Pydantic
- Alembic
- Pytest
- Git

## Features

- CRUD operations for tasks
- Searching, filtering and pagination
- Request validation
- Database connection pooling
- Layered backend architecture
- Database migrations
- Automated integration testing
- Centralized exception handling
- HTTP request logging

## Architecture

Client -> Router -> Service -> Repository -> Database

## Installation

1. Create and activate a Python virtual environment.
2. Install the dependencies:

```bash
pip install -r requirements.txt
```

3. Create a PostgreSQL database.
4. Configure the database connection in a local .env file.
5. Apply database migrations:

```bash
python -m alembic upgrade head
```

6. Start the application:

```bash
python -m uvicorn main:app --reload
```

## API Documentation

Swagger UI: http://127.0.0.1:8000/docs

ReDoc: http://127.0.0.1:8000/redoc

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /tasks | Retrieve tasks |
| GET | /tasks/{id} | Retrieve a task |
| POST | /tasks | Create a task |
| PUT | /tasks/{id} | Update a task |
| DELETE | /tasks/{id} | Delete a task |

## Testing

Create a separate PostgreSQL database named
task_management_test before running the tests.

```bash
python -m pytest -v
```

## Author

Aaron Jacob