# FastAPI Product Management API

A RESTful Product Management API built using FastAPI, PostgreSQL, SQLAlchemy, and Pydantic following Layered Architecture principles.

## Features

- Create Product
- Get All Products
- Get Product By ID
- Update Product
- Delete Product
- PostgreSQL Database Integration
- SQLAlchemy ORM
- Pydantic Request Validation
- Response DTOs
- Dependency Injection
- Layered Architecture

## Tech Stack

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- Pydantic
- Uvicorn

## Project Structure

```text
app/
│
├── main.py
│
├── routers/
│   └── product_router.py
│
├── services/
│   └── product_service.py
│
├── repositories/
│   └── product_repository.py
│
├── schemas/
│   └── product_schema.py
│
├── models/
│   └── product_model.py
│
├── database.py
│
└── config.py
```

## Installation

### Clone Repository

```bash
git clone <repository-url>
```

### Create Virtual Environment

```bash
python -m venv venv
```

Activate Environment

Windows:

```bash
venv\Scripts\activate
```

Linux/Mac:

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

## Database Configuration

Update PostgreSQL connection string inside:

```python
DATABASE_URL = "postgresql://username:password@localhost/dbname"
```

## Run Application

```bash
uvicorn main:app --reload
```

## API Endpoints

| Method | Endpoint | Description |
|----------|------------|-------------|
| POST | /products | Create Product |
| GET | /products | Get All Products |
| GET | /products/{id} | Get Product By ID |
| PUT | /products/{id} | Update Product |
| DELETE | /products/{id} | Delete Product |

## API Documentation

Swagger UI:

```
http://127.0.0.1:8000/docs
```

ReDoc:

```
http://127.0.0.1:8000/redoc
```

## Learning Objectives

- FastAPI Development
- Layered Architecture
- Repository Pattern
- Service Layer
- SQLAlchemy ORM
- PostgreSQL Integration
- Pydantic DTO Validation
- REST API Design

## Author

Aryan Singh