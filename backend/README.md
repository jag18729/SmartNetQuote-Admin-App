# SmartNetQuote Backend API

FastAPI backend with OOP structure for managing users and security solution quotes.

## Project Structure

```
backend/
├── main.py                 # FastAPI app entry point
├── config.py               # App configuration
├── database.py             # Database connection and session
├── models/                 # SQLAlchemy models
│   ├── user.py
│   └── quote.py
├── schemas/                # Pydantic schemas (validation)
│   ├── user.py
│   └── quote.py
├── services/               # Business logic
│   ├── user_service.py
│   └── quote_service.py
└── routes/                 # API endpoints
    ├── user_routes.py
    └── quote_routes.py
```

## Quick Start

```bash
# Clone and navigate to backend
cd guardquote_admin/backend

# Run setup script (creates venv, installs deps, starts server)
./run.sh

# Or manually:
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn main:app --reload
```

Server runs at http://localhost:8000

API docs at http://localhost:8000/docs

## API Endpoints

### Users

**Create User**
```bash
POST /users/
{
  "email": "admin@guardquote.com",
  "username": "admin",
  "full_name": "Admin User",
  "role": "admin",
  "password": "secure_password"
}
```

**Get All Users**
```bash
GET /users/?skip=0&limit=100
```

**Get User by ID**
```bash
GET /users/1
```

**Update User**
```bash
PUT /users/1
{
  "full_name": "Updated Name",
  "role": "user"
}
```

**Delete User**
```bash
DELETE /users/1
```

### Quotes

**Create Quote**
```bash
POST /quotes/
{
  "user_id": 1,
  "company_name": "Acme Corp",
  "company_size": "50-100",
  "budget": 10000,
  "security_level": "advanced",
  "solution_type": "firewall",
  "notes": "Need IDS/IPS integration"
}
```

**Get All Quotes**
```bash
GET /quotes/?skip=0&limit=100
```

**Filter by Status**
```bash
GET /quotes/?status=pending
```

**Filter by User**
```bash
GET /quotes/?user_id=1
```

**Get Quote by ID**
```bash
GET /quotes/1
```

**Update Quote**
```bash
PUT /quotes/1
{
  "status": "approved",
  "notes": "Updated requirements"
}
```

**Delete Quote**
```bash
DELETE /quotes/1
```

## Testing with curl

**Create a user:**
```bash
curl -X POST http://localhost:8000/users/ \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "username": "testuser",
    "password": "password123",
    "role": "user"
  }'
```

**Create a quote:**
```bash
curl -X POST http://localhost:8000/quotes/ \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": 1,
    "company_name": "Test Company",
    "budget": 5000,
    "security_level": "standard"
  }'
```

**Get all users:**
```bash
curl http://localhost:8000/users/
```

## Features

- Full CRUD operations for Users and Quotes
- OOP design with service layer separation
- Password hashing with bcrypt
- Automatic cost estimation and security scoring
- SQLite database (easy to switch to PostgreSQL)
- Input validation with Pydantic
- Auto-generated API docs with Swagger
- CORS enabled for React frontend

## Database Models

**User:**
- id, email, username, hashed_password
- full_name, role, is_active
- created_at, updated_at
- Relationship: one user has many quotes

**Quote:**
- id, user_id, company_name, company_size
- budget, security_level, solution_type
- estimated_cost, security_score, status
- notes, created_at, updated_at
- Relationship: belongs to one user

## Next Steps

1. Add JWT authentication
2. Connect to SIEM (OpenSearch) for logging
3. Add AD integration for user sync
4. Build React frontend
5. Add service health monitoring endpoints
