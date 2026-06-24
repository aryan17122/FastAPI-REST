# FastAPI Product Management API

A production-ready RESTful Product Management API built using FastAPI, PostgreSQL, SQLAlchemy, and Pydantic following Layered Architecture principles. The application is containerized using Docker and demonstrates clean separation of concerns through Router, Service, and Repository layers.

## Features

* Create Product
* Get All Products
* Get Product By ID
* Update Product
* Delete Product
* PostgreSQL Database Integration
* SQLAlchemy ORM
* Pydantic Request Validation
* Response DTOs
* Dependency Injection
* Layered Architecture
* Environment Variable Configuration
* Dockerized Deployment
* Auto-generated Swagger Documentation

## Tech Stack

* Python 3.11
* FastAPI
* PostgreSQL
* SQLAlchemy
* Pydantic
* Uvicorn
* Docker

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
├── config.py
│
├── requirements.txt
├── Dockerfile
└── .dockerignore
```

## Architecture

```text
Client
  │
  ▼
Router Layer
  │
  ▼
Service Layer
  │
  ▼
Repository Layer
  │
  ▼
PostgreSQL Database
```

## Installation

### Clone Repository

```bash
git clone <repository-url>
cd fastapi-product-api
```

### Create Virtual Environment

```bash
python -m venv venv
```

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

Configure the database connection using an environment variable:

```bash
DATABASE_URL=postgresql://postgres:password@localhost:5432/aryan
```

If the environment variable is not provided, the application uses the default configuration defined in `config.py`.

## Run Application Locally

```bash
uvicorn main:app --reload
```

Application URL:

```text
http://127.0.0.1:8000
```

## Docker Support

### Build Docker Image

```bash
docker build -t fastapi-product-api .
```

### Run Docker Container

```bash
docker run -p 8000:8000 fastapi-product-api
```

### Verify Running Container

```bash
docker ps
```

Application URL:

```text
http://localhost:8000
```

## API Endpoints

| Method | Endpoint       | Description       |
| ------ | -------------- | ----------------- |
| POST   | /products      | Create Product    |
| GET    | /products      | Get All Products  |
| GET    | /products/{id} | Get Product By ID |
| PUT    | /products/{id} | Update Product    |
| DELETE | /products/{id} | Delete Product    |

## API Documentation

Swagger UI

```text
http://localhost:8000/docs
```

ReDoc

```text
http://localhost:8000/redoc
```

## Learning Outcomes

* FastAPI Application Development
* REST API Design Principles
* Layered Architecture
* Repository Pattern
* Service Layer Implementation
* Dependency Injection
* SQLAlchemy ORM
* PostgreSQL Integration
* DTO-based Request and Response Validation
* Environment Variable Management
* Docker Fundamentals
* Containerized Application Deployment

## Author

Aryan Singh
