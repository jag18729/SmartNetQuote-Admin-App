# SmartNetQuote Quick Reference

## Start Backend Server
```bash
cd backend
./run.sh
# Or: uvicorn main:app --reload
```

## Test Endpoints
```bash
# Health check
curl http://localhost:8000/health

# Get all users
curl http://localhost:8000/users/

# Get all quotes
curl http://localhost:8000/quotes/

# API docs
open http://localhost:8000/docs
```

## Create Test Data
```bash
# Create user
curl -X POST http://localhost:8000/users/ \
  -H "Content-Type: application/json" \
  -d '{"email":"test@test.com","username":"test","password":"pass","role":"user"}'

# Create quote
curl -X POST http://localhost:8000/quotes/ \
  -H "Content-Type: application/json" \
  -d '{"user_id":1,"company_name":"Test","budget":5000,"security_level":"standard"}'
```

## Git Commands
```bash
# Check status
git status

# Create feature branch
git checkout -b feature_name

# Commit changes
git add .
git commit -m "Description"

# Push to GitHub
git push origin feature_name

# Switch to main
git checkout main

# Pull updates
git pull origin main
```

## Push to GitHub (First Time)
```bash
# Option 1: GitHub CLI
gh repo create SmartNetQuote-Admin-App --public --source=. --remote=origin --push

# Option 2: Manual
git remote add origin https://github.com/YOUR_USERNAME/SmartNetQuote-Admin-App.git
git push -u origin main
```

## Database
```bash
# Location
backend/smartnetquote.db

# Reset (delete and restart server)
rm backend/smartnetquote.db
cd backend && uvicorn main:app --reload
```

## Key Files
```
backend/main.py              # Entry point
backend/models/user.py       # User model
backend/models/quote.py      # Quote model
backend/services/user_service.py   # User logic
backend/services/quote_service.py  # Quote logic
backend/routes/user_routes.py      # User endpoints
backend/routes/quote_routes.py     # Quote endpoints
```

## Environment Setup
```bash
# Create venv
python3 -m venv venv

# Activate venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# Install deps
pip install -r requirements.txt

# Setup env
cp .env.example .env
```

## API Endpoints
```
POST   /users/           Create user
GET    /users/           List users
GET    /users/{id}       Get user
PUT    /users/{id}       Update user
DELETE /users/{id}       Delete user

POST   /quotes/          Create quote
GET    /quotes/          List quotes
GET    /quotes/{id}      Get quote
PUT    /quotes/{id}      Update quote
DELETE /quotes/{id}      Delete quote

GET    /                 API info
GET    /health           Health check
```

## Security Levels
```
basic      → 1.0x budget, 50 score
standard   → 1.3x budget, 70 score
advanced   → 1.7x budget, 85 score
enterprise → 2.2x budget, 95 score
```

## Troubleshooting
```bash
# Port already in use
lsof -ti:8000 | xargs kill -9

# Module not found
pip install -r requirements.txt

# Database locked
rm backend/smartnetquote.db

# Git conflicts
git status
git diff
# Fix conflicts, then:
git add .
git commit -m "Fix conflicts"
```

## URLs
```
API:       http://localhost:8000
Docs:      http://localhost:8000/docs
ReDoc:     http://localhost:8000/redoc
Health:    http://localhost:8000/health
```

## Project Info
```
Name:      SmartNetQuote Admin App
Version:   1.0.0
License:   MIT
Tech:      FastAPI, SQLAlchemy, Pydantic
Database:  SQLite (dev), PostgreSQL (prod)
```
