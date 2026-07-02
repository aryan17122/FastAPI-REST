# FastAPI Product Management API

A production-ready RESTful Product Management API built using **FastAPI**, **PostgreSQL**, **SQLAlchemy**, and **Pydantic** following **Layered Architecture** principles.

The application supports multiple deployment options:

- ✅ Local Development
- ✅ Docker
- ✅ Docker Compose
- ✅ Kubernetes
- ✅ Helm Chart Deployment

This project demonstrates how to build and deploy a production-style FastAPI application from development to container orchestration.

---

# Features

- CRUD Product APIs
- PostgreSQL Integration
- SQLAlchemy ORM
- Pydantic Validation
- Layered Architecture
- Repository Pattern
- Service Layer
- Dependency Injection
- Environment Variable Configuration
- Docker Support
- Docker Compose Support
- Kubernetes Deployment
- Helm Chart Deployment
- Persistent Storage using StatefulSet
- Kubernetes Secrets & ConfigMaps
- Auto-generated Swagger Documentation

---

# Tech Stack

### Backend

- Python 3.11
- FastAPI
- SQLAlchemy
- Pydantic
- Uvicorn

### Database

- PostgreSQL

### DevOps

- Docker
- Docker Compose
- Kubernetes
- Helm
- Minikube

---

# Project Structure

```text
Fast_api/
│
├── database/
│
├── models/
│
├── repositories/
│
├── routers/
│
├── schemas/
│
├── services/
│
├── fastapi-chart/
│   │
│   ├── Chart.yaml
│   ├── values.yaml
│   ├── .helmignore
│   │
│   └── templates/
│       ├── _helpers.tpl
│       ├── 01-namespace.yaml
│       ├── 02-secret.yaml
│       ├── 03-configmap.yaml
│       ├── 04-postgres-service.yaml
│       ├── 05-postgres-statefulset.yaml
│       ├── 06-fastapi-deployment.yaml
│       └── 07-fastapi-service.yaml
│
├── k8s/
│   ├── 01-namespace.yaml
│   ├── 02-secret.yaml
│   ├── 03-configmap.yaml
│   ├── 04-postgres-service.yaml
│   ├── 05-postgres-statefulset.yaml
│   ├── 06-fastapi-deployment.yaml
│   └── 07-fastapi-service.yaml
│
├── main.py
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── .dockerignore
├── .gitignore
└── README.md
```

---

# Architecture

```
                    Client
                       │
                       ▼
                FastAPI Router
                       │
                       ▼
                Service Layer
                       │
                       ▼
             Repository Layer
                       │
                       ▼
               SQLAlchemy ORM
                       │
                       ▼
                 PostgreSQL
```

---

# Layered Architecture

```
Client
   │
   ▼
Router
   │
   ▼
Service
   │
   ▼
Repository
   │
   ▼
Database
```

Each layer has a single responsibility.

- **Router**
  - Handles HTTP Requests
  - Request Validation
  - Response Models

- **Service**
  - Business Logic

- **Repository**
  - Database Operations

- **Database**
  - PostgreSQL

---

# Installation

Clone Repository

```bash
git clone https://github.com/<username>/fastapi-product-api.git

cd fastapi-product-api
```

Create Virtual Environment

```bash
python -m venv myenv
```

Windows

```bash
myenv\Scripts\activate
```

Linux / Mac

```bash
source myenv/bin/activate
```

Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Environment Variables

```text
DATABASE_URL=postgresql://postgres:12345678@localhost:5432/aryan
```

---

# Run Locally

```bash
uvicorn main:app --reload
```

Open

```
http://127.0.0.1:8000/docs
```

---

# Docker

Build Image

```bash
docker build -t fastapi-rest .
```

Run Container

```bash
docker run -p 8000:8000 fastapi-rest
```

Verify

```bash
docker ps
```

---

# Docker Compose

Start

```bash
docker compose up -d
```

Stop

```bash
docker compose down
```

---

# Kubernetes Deployment

Apply Kubernetes Manifests

```bash
kubectl apply -f k8s/
```

Verify Resources

```bash
kubectl get all -n fastapi-app
```

Verify PVC

```bash
kubectl get pvc -n fastapi-app
```

Open Application

```bash
minikube service fastapi-service -n fastapi-app
```

---

# Helm Deployment

Lint Chart

```bash
helm lint ./fastapi-chart
```

Preview Templates

```bash
helm template fastapi ./fastapi-chart
```

Install Chart

```bash
helm install fastapi ./fastapi-chart
```

Upgrade

```bash
helm upgrade fastapi ./fastapi-chart
```

List Releases

```bash
helm list
```

Uninstall

```bash
helm uninstall fastapi
```

---

# Kubernetes Resources Used

- Namespace
- Secret
- ConfigMap
- StatefulSet
- Deployment
- Service
- Persistent Volume Claim
- Helm Templates

---

# API Endpoints

| Method | Endpoint | Description |
|----------|----------------|----------------|
| GET | /products | Get All Products |
| GET | /products/{id} | Get Product By ID |
| POST | /products | Create Product |
| PUT | /products/{id} | Update Product |
| DELETE | /products/{id} | Delete Product |

---

# Swagger Documentation

Swagger UI

```
http://localhost:8000/docs
```

ReDoc

```
http://localhost:8000/redoc
```

---

# Learning Outcomes

Through this project I learned:

- FastAPI
- REST API Design
- SQLAlchemy ORM
- Pydantic
- Repository Pattern
- Layered Architecture
- Dependency Injection
- PostgreSQL
- Docker
- Docker Networking
- Docker Compose
- Kubernetes Architecture
- Deployment
- StatefulSet
- Services
- ConfigMaps
- Secrets
- Persistent Volumes
- Helm Chart Development
- Helm Templates

---

# Author

**Aryan Singh**

