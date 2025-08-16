# Backend Intern CRUD – FastAPI Blog API

A FastAPI-based backend for a blog management system with full CRUD operations, JWT authentication, likes, and comments.

## Features
- **User Authentication** (JWT)
- **Blog Post CRUD** – Create, Read, Update, Delete posts
- **Like & Comment Functionality** – with protection against duplicate likes
- **SQLite Database** (easily switchable to others)
- **Swagger UI** documentation at `/docs`

---

## Tech Stack
- **Python** 3.9+
- **FastAPI**
- **SQLAlchemy**
- **SQLite**
- **JWT Authentication**

---

## Project Structure
```bash
backend-intern-crud/
│── src/
│ ├── main.py # Entry point
│ ├── database.py # DB config
│ ├── models.py # SQLAlchemy models
│ ├── schemas.py # Pydantic schemas
│ ├── crud.py # DB operations
│ ├── dependencies.py # Auth dependencies
│ ├── auth.py # JWT handling
│ ├── routes/
│ ├── users.py # User endpoints
│ ├── posts.py # Post endpoints
│
│── requirements.txt
│── README.md
│── app.db (auto-generated)
│── postman_collection.json
```


---

## Setup Instructions

### 1️. Clone the Repository
```bash
git clone https://github.com/your-username/backend-intern-crud.git
cd backend-intern-crud
```
### 2. Create and Activate Virtual Environment
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# Mac/Linux
source venv/bin/activate
```
### 3. Install Dependencies
```bash
pip install -r requirements.txt
```
### 4. Create Database Tables
Run the following in Python shell to create tables:
```bash
from src.database import Base, engine
from src import models
Base.metadata.create_all(bind=engine)
```
### 5. Run the Application
```bash
uvicorn src.main:app --reload
```
