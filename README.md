# SmartNetQuote Admin App

Web platform for managing network and security solution quotes. Businesses request quotes based on budget and security needs, and the system provides tailored recommendations with cost analysis and security scoring.

## Project Structure

```
SmartNetQuote-Admin-App/
├── backend/              # FastAPI REST API
│   ├── models/          # Database models (User, Quote)
│   ├── schemas/         # Pydantic validation schemas
│   ├── services/        # Business logic layer
│   ├── routes/          # API endpoints
│   └── main.py          # Application entry point
└── frontend/            # React + Vite (coming soon)
```

## Features

- **User Management**: Full CRUD for user accounts with role-based access
- **Quote System**: Request, track, and manage security solution quotes
- **Auto Recommendations**: Calculates cost estimates and security scores
- **RESTful API**: Clean endpoints with OpenAPI documentation
- **Service Architecture**: Separates business logic from routes
- **Password Security**: Bcrypt hashing for user credentials

## Tech Stack

**Backend:**
- FastAPI (Python web framework)
- SQLAlchemy (ORM)
- Pydantic (data validation)
- SQLite (database, easily swappable to PostgreSQL)

**Frontend (planned):**
- React with Vite
- Modern component-based UI
- Dashboard for monitoring quotes and users

## Quick Start

```bash
# Navigate to backend
cd backend

# Setup and run (creates venv, installs deps, starts server)
./run.sh

# Server starts at http://localhost:8000
# API docs at http://localhost:8000/docs
```

### Manual Setup

```bash
cd backend
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
uvicorn main:app --reload
```

## API Examples

### Create User
```bash
curl -X POST http://localhost:8000/users/ \
  -H "Content-Type: application/json" \
  -d '{
    "email": "admin@smartnetquote.com",
    "username": "admin",
    "password": "secure_pass",
    "full_name": "Admin User",
    "role": "admin"
  }'
```

### Create Quote
```bash
curl -X POST http://localhost:8000/quotes/ \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": 1,
    "company_name": "Acme Corp",
    "company_size": "50-100",
    "budget": 10000,
    "security_level": "advanced",
    "solution_type": "firewall"
  }'
```

### Get All Quotes
```bash
curl http://localhost:8000/quotes/
```

## API Endpoints

**Users:**
- `POST /users/` - Create user
- `GET /users/` - List all users
- `GET /users/{id}` - Get user by ID
- `PUT /users/{id}` - Update user
- `DELETE /users/{id}` - Delete user

**Quotes:**
- `POST /quotes/` - Create quote
- `GET /quotes/` - List quotes (filter by status or user)
- `GET /quotes/{id}` - Get quote by ID
- `PUT /quotes/{id}` - Update quote
- `DELETE /quotes/{id}` - Delete quote

## Database Models

**User:**
- Stores user accounts with authentication
- Fields: email, username, password (hashed), role, status
- One user has many quotes

**Quote:**
- Tracks quote requests and recommendations
- Fields: company info, budget, security level, estimated cost, security score
- Belongs to one user

## Security Levels

- **basic**: 1.0x budget multiplier, 50 security score
- **standard**: 1.3x multiplier, 70 score
- **advanced**: 1.7x multiplier, 85 score
- **enterprise**: 2.2x multiplier, 95 score

## Development Roadmap

### Phase 1 (Current)
- [x] FastAPI backend with OOP structure
- [x] User and Quote CRUD operations
- [x] Auto cost estimation logic
- [x] API documentation

### Phase 2 (Next)
- [ ] React frontend with Vite
- [ ] Admin dashboard UI
- [ ] User authentication with JWT
- [ ] Service health monitoring

### Phase 3 (Future)
- [ ] SIEM integration (OpenSearch)
- [ ] Active Directory sync
- [ ] IDS/IPS monitoring dashboard
- [ ] CI/CD pipeline integration

## CIT 480 Capstone Integration

This admin app manages the core quote system. It integrates with:

- **Cloud Infrastructure**: Deployed on AWS/GCP with load balancing
- **SIEM (Member 4)**: Logs all API requests and auth events
- **Active Directory (Member 2)**: User authentication and role management
- **CI/CD (Member 3)**: Automated deployment and security scans

## License

MIT License - see LICENSE file

## Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature_name`)
3. Commit changes (`git commit -m 'Add feature'`)
4. Push to branch (`git push origin feature_name`)
5. Open a Pull Request

## Contact

Rafael J Garcia - CIT 480 Capstone Project
