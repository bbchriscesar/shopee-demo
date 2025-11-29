# Shopee-like eCommerce API

A production-grade FastAPI application for a mini e-commerce platform.

## Requirements

- Python 3.8+
- PostgreSQL (running on Raspberry Pi)

## Setup Instructions

### 1. Create and Activate Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure Database

Open `app/database.py` and replace `<PI_IP>` with your Raspberry Pi's IP address:

```python
SQLALCHEMY_DATABASE_URL = "postgresql://pi:181818@<PI_IP>:5432/myappdb"
```

### 4. Initialize Database and Seed Data

```bash
python init_db.py
```

### 5. Run the Server

```bash
uvicorn app.main:app --reload
```

## API Documentation

Once the server is running, visit:
- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## Project Structure

- `app/`: Main application package
    - `models.py`: SQLAlchemy ORM models
    - `schemas.py`: Pydantic schemas
    - `crud.py`: Database operations
    - `routers/`: API route handlers
- `init_db.py`: Database seeding script
