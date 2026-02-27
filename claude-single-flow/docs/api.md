# API Documentation

Base URL: `http://localhost:8000`

## Endpoints

### List Products

```
GET /api/products?skip=0&limit=100
```

**Response:** `200 OK`
```json
[
  {
    "id": 1,
    "name": "Wireless Headphones",
    "price": 79.99,
    "description": "Bluetooth over-ear headphones",
    "stock": 150
  }
]
```

### Get Product

```
GET /api/products/{id}
```

**Response:** `200 OK` | `404 Not Found`

### Create Product

```
POST /api/products
Content-Type: application/json

{
  "name": "string (required, 1-255 chars)",
  "price": "number (required, > 0)",
  "description": "string (optional, max 1000 chars)",
  "stock": "integer (required, >= 0)"
}
```

**Response:** `201 Created`

### Update Product

```
PUT /api/products/{id}
Content-Type: application/json

{
  "name": "string (optional)",
  "price": "number (optional)",
  "description": "string (optional)",
  "stock": "integer (optional)"
}
```

**Response:** `200 OK` | `404 Not Found`

Only provided fields are updated (partial update).

### Delete Product

```
DELETE /api/products/{id}
```

**Response:** `204 No Content` | `404 Not Found`

## Validation Rules

| Field | Type | Rules |
|---|---|---|
| name | string | Required, 1-255 characters |
| price | float | Required, must be > 0 |
| description | string | Optional, max 1000 characters |
| stock | integer | Required, must be >= 0 |

## Interactive Docs

FastAPI auto-generates interactive docs at:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`
