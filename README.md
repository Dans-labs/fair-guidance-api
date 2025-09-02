# FAIR Guidance API

FAIR Guidance API built with **FastAPI**, **Poetry**, **Dynaconf**, **SQLAlchemy**, and **Alembic**.  
Provides a RESTful API to manage FAIR-related guidance metadata from a PostgreSQL backend.

---

## **Features**
- ✅ FastAPI backend with fully generated OpenAPI schema
- ✅ Uses Dynaconf for configuration and secret management
- ✅ PostgreSQL database with SQLAlchemy ORM
- ✅ Alembic for migrations
- ✅ Modular routers, schemas, and CRUD layers
- ✅ Docker + Docker Compose support
- ✅ Poetry for dependency management
- ✅ Unit testing with Pytest and Httpx

---

## **1. Requirements**
Make sure you have installed:

- [Python 3.11+](https://www.python.org/)
- [Poetry](https://python-poetry.org/)
- [Docker](https://www.docker.com/)
- [Docker Compose](https://docs.docker.com/compose/)

---

## **2. Setup**

### **2.1 Clone the Project**
```bash
git clone https://github.com/your-org/cat_fair.git
cd cat_fair
```

---

### **2.2 Configure Environment**
Dynaconf manages configuration using `.env` and `settings.toml`.

```bash
cp .env.example .env
```

Edit `.env` if needed:
```env
DATABASE_URL=postgresql+psycopg2://postgres:postgres@db:5432/cat_fair
```

---

## **3. Running Locally**

### **3.1 Install Dependencies**
```bash
poetry install
```

### **3.2 Apply Database Migrations**
```bash
poetry run alembic upgrade head
```

### **3.3 Start the Server**
```bash
poetry run uvicorn app.main:app --reload
```

Server will be running at:  
🔗 **http://127.0.0.1:8000**

---

## **4. Running with Docker**

### **4.1 Build & Start**
```bash
docker compose up --build
```

### **4.2 Apply Alembic Migrations**
Run migrations inside the container:
```bash
docker compose exec api poetry run alembic upgrade head
```

---

## **5. API Documentation**
FastAPI automatically generates OpenAPI docs:

- **Swagger UI:** [http://localhost:8000/docs](http://localhost:8000/docs)
- **ReDoc:** [http://localhost:8000/redoc](http://localhost:8000/redoc)
- **OpenAPI Spec:** [http://localhost:8000/openapi.yaml](http://localhost:8000/openapi.yaml)

---

## **6. Running Tests**
```bash
poetry run pytest -v
```

Or via Docker:
```bash
docker compose run --rm api pytest -v
```

---

## **7. Project Structure**
```
cat_fair/
├── app/
│   ├── api/              # Routers per endpoint
│   ├── crud/             # Database operations
│   ├── schemas/          # Pydantic models
│   ├── database.py       # DB connection & session
│   ├── config.py         # Dynaconf configuration
│   └── main.py           # FastAPI app entrypoint
├── alembic/              # Migrations
├── tests/                # Unit tests
├── pyproject.toml        # Poetry config
├── settings.toml         # Dynaconf settings
├── Dockerfile            # Docker build
├── docker-compose.yml    # Docker Compose
└── README.md
```

---

## **8. Useful Commands**

### Create a new Alembic migration:
```bash
poetry run alembic revision --autogenerate -m "add new table"
```

### Apply latest migrations:
```bash
poetry run alembic upgrade head
```

### Roll back last migration:
```bash
poetry run alembic downgrade -1
```

---

## **9. License**
MIT License.  
© 2025 — FAIR Guidance API Team
