# E-Commerce Product API

A simple e-commerce product management application built with FastAPI, SQLite, and vanilla HTML/JS.

## Quick Start

```bash
# Install dependencies
pip3 install -r backend/requirements.txt

# Seed the database
python3 -m backend.seed

# Run the server
python3 -m uvicorn backend.main:app --reload

# Open in browser
open http://localhost:8000/static/index.html
```

## Project Structure

```
├── backend/
│   ├── main.py          # FastAPI app with CRUD endpoints
│   ├── models.py        # SQLAlchemy Product model
│   ├── schemas.py       # Pydantic validation schemas
│   ├── database.py      # Database engine and session
│   ├── seed.py          # Seed data script
│   └── requirements.txt # Python dependencies
├── frontend/
│   └── index.html       # Product management UI
├── tests/
│   ├── conftest.py      # Test fixtures
│   ├── test_unit.py     # Schema validation tests
│   └── test_integration.py # API endpoint tests
└── docs/
    └── api.md           # API documentation
```

## Running Tests

```bash
python3 -m pytest tests/ -v
```
