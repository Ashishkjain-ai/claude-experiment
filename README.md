# Claude Agent Experiment: Single vs. Multi-Agent Code Generation

An experiment comparing two execution modes for building identical applications using Claude AI — **single-agent** (sequential) vs. **multi-agent** (parallel orchestration with 4 sub-agents).

Conducted on February 26, 2026 using Claude Opus 4.6.

## Project Structure

```
claude-experiment/
├── comparison-report.md            # Executive analysis of both approaches
│
├── claude-single-flow/             # Single-agent implementation
│   ├── backend/
│   │   ├── main.py                 # FastAPI app with 5 CRUD endpoints
│   │   ├── models.py               # SQLAlchemy Product model
│   │   ├── schemas.py              # Pydantic validation schemas
│   │   ├── database.py             # SQLite engine setup
│   │   ├── seed.py                 # Database seeder (5 sample products)
│   │   └── requirements.txt        # Python dependencies
│   ├── frontend/
│   │   └── index.html              # Vanilla JS product management UI
│   ├── tests/
│   │   ├── conftest.py             # pytest fixtures
│   │   ├── test_unit.py            # 8 schema validation tests
│   │   └── test_integration.py     # 10 API endpoint tests
│   ├── docs/
│   │   └── api.md                  # API documentation
│   ├── metrics.md                  # Performance metrics & timeline
│   └── README.md
│
├── claude-parallel-flow/           # Multi-agent implementation (identical output)
│   ├── backend/                    # Same structure as single-flow
│   ├── frontend/
│   ├── tests/
│   ├── docs/
│   ├── metrics.md
│   └── README.md
│
└── README.md                       # This file
```

## The Application

Both flows produce the same app: an **E-Commerce Product Management API** with full CRUD operations.

### Tech Stack

| Layer    | Technology                          |
|----------|-------------------------------------|
| Backend  | FastAPI 0.115.0, SQLAlchemy 2.0.35  |
| Database | SQLite                              |
| Validation | Pydantic 2.9.2                    |
| Frontend | Vanilla HTML/CSS/JS                 |
| Testing  | pytest 8.3.3, pytest-asyncio        |
| Server   | Uvicorn 0.30.6                      |

### API Endpoints

| Method   | Endpoint              | Description              |
|----------|-----------------------|--------------------------|
| `GET`    | `/api/products`       | List products (paginated)|
| `GET`    | `/api/products/{id}`  | Get a single product     |
| `POST`   | `/api/products`       | Create a product         |
| `PUT`    | `/api/products/{id}`  | Update a product         |
| `DELETE` | `/api/products/{id}`  | Delete a product         |

### Data Model

```
Product
├── id          (Integer, primary key)
├── name        (String, 1-255 chars, required)
├── price       (Float, > 0, required)
├── description (String, 0-1000 chars, optional)
└── stock       (Integer, >= 0, required)
```

## Quick Start

```bash
cd claude-single-flow   # or claude-parallel-flow

# Install dependencies
pip3 install -r backend/requirements.txt

# Seed the database
python3 -m backend.seed

# Run the server
python3 -m uvicorn backend.main:app --reload

# Open the UI
open http://localhost:8000/static/index.html

# Run tests (18 total)
python3 -m pytest tests/ -v
```

## Experiment Results

| Metric                  | Single Agent | Multi Agent | Winner       |
|-------------------------|--------------|-------------|--------------|
| Build time (actual)     | 6m 56s       | 4m 30s      | Multi (-35%) |
| Total tokens used       | ~41k         | ~118k       | Single (-65%)|
| Context window used     | 20%          | 31%         | Single       |
| Files created           | 15           | 15          | Tie          |
| Tests passing           | 18/18        | 18/18       | Tie          |
| Code quality            | Excellent    | Identical   | Tie          |
| Issues encountered      | 2 minor      | 3 (incl. permission denials) | Single |
| Rate limit hit          | No           | Yes (~20m pause) | Single  |
| **Overall score**       | **4.2/5.0**  | **3.5/5.0** | **Single**   |

### Key Findings

1. **Single-agent wins for small projects** (~15 files) — lower overhead and token cost
2. **Multi-agent is faster but expensive** — 35% speed gain at 188% more tokens
3. **Permission model is a bottleneck** — 50% of sub-agents were denied write access
4. **Output is identical** — both approaches produced the same code and test results
5. **Multi-agent shows promise at scale** — likely better for 50+ file projects with truly independent tasks

## Documentation

- [`comparison-report.md`](comparison-report.md) — Full executive comparison of both approaches
- [`claude-single-flow/docs/api.md`](claude-single-flow/docs/api.md) — API endpoint documentation
- [`claude-single-flow/metrics.md`](claude-single-flow/metrics.md) — Single-agent performance metrics
- [`claude-parallel-flow/metrics.md`](claude-parallel-flow/metrics.md) — Multi-agent performance metrics
