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
