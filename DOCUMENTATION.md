# Project Documentation

## Overview

SmartNetQuote is a web platform for managing network and security solution quotes. It allows businesses to request quotes based on their budget and security requirements, then provides automated recommendations with cost estimates and security ratings.

## System Architecture

### Backend (Current)
- **Framework**: FastAPI (Python)
- **Database**: SQLite (development), PostgreSQL (production)
- **ORM**: SQLAlchemy
- **Validation**: Pydantic
- **Authentication**: Bcrypt password hashing

### Frontend (Planned)
- **Framework**: React with Vite
- **UI Components**: Modern component library
- **State Management**: React hooks
- **API Client**: Fetch API or Axios

## Database Design

### User Table
Stores user accounts with authentication credentials and role information.

**Fields:**
- id: Primary key
- email: Unique email address
- username: Unique username
- hashed_password: Bcrypt hashed password
- full_name: User's full name
- role: User role (user, admin, etc.)
- is_active: Account status
- created_at: Account creation timestamp
- updated_at: Last modification timestamp

**Relationships:**
- One user has many quotes

### Quote Table
Stores quote requests and system-generated recommendations.

**Fields:**
- id: Primary key
- user_id: Foreign key to users table
- company_name: Client company name
- company_size: Company size range
- budget: Client's stated budget
- security_level: Requested security tier
- solution_type: Type of solution needed
- estimated_cost: System-calculated cost estimate
- security_score: Security rating (1-100)
- status: Quote status (pending, approved, rejected)
- notes: Additional information
- created_at: Quote creation timestamp
- updated_at: Last modification timestamp

**Relationships:**
- Belongs to one user

## API Design

All endpoints follow RESTful conventions:

### Resource Naming
- Plural nouns for collections: `/users/`, `/quotes/`
- ID-based access: `/users/{id}`, `/quotes/{id}`

### HTTP Methods
- GET: Retrieve resources
- POST: Create new resources
- PUT: Update existing resources
- DELETE: Remove resources

### Response Codes
- 200: Success (GET, PUT)
- 201: Created (POST)
- 204: No Content (DELETE)
- 400: Bad Request (validation error)
- 404: Not Found
- 500: Internal Server Error

## Business Logic

### Cost Estimation Algorithm

The system calculates estimated costs based on security level multipliers:

```
estimated_cost = budget * security_multiplier

Security Levels:
- basic: 1.0x multiplier (baseline)
- standard: 1.3x multiplier
- advanced: 1.7x multiplier
- enterprise: 2.2x multiplier
```

### Security Scoring

Each security level has an associated security score:

```
Security Scores:
- basic: 50 (minimal protection)
- standard: 70 (standard protection)
- advanced: 85 (enhanced protection)
- enterprise: 95 (maximum protection)
```

## Security Considerations

### Password Security
- All passwords are hashed using bcrypt
- Passwords never stored in plain text
- Minimum password requirements enforced via validation

### Input Validation
- All inputs validated using Pydantic schemas
- Type checking and format validation
- SQL injection prevention via ORM

### Future Security Enhancements
- JWT token authentication
- Role-based access control (RBAC)
- API rate limiting
- Request logging to SIEM
- Audit trail for all operations

## Deployment

### Development
```bash
cd backend
./run.sh
```

### Production Considerations
- Use PostgreSQL instead of SQLite
- Set strong SECRET_KEY in environment
- Enable HTTPS
- Configure proper CORS origins
- Set up logging and monitoring
- Use production WSGI server (Gunicorn + Uvicorn)

### Environment Variables
```env
APP_NAME=SmartNetQuote Admin API
DATABASE_URL=postgresql://user:pass@host/db
SECRET_KEY=strong-random-key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

## Testing Strategy

### Manual Testing
Use the interactive API docs at `/docs` or curl commands.

### Future Automated Testing
- Unit tests for services
- Integration tests for routes
- End-to-end tests for workflows
- Load testing for performance

## Integration Points

### SIEM Integration (Planned)
- Log all API requests
- Track authentication events
- Monitor for suspicious activity
- Send logs to OpenSearch

### Active Directory (Planned)
- Sync user accounts
- Authenticate against AD
- Map AD groups to roles
- Forward auth events to SIEM

### CI/CD Pipeline (Planned)
- Automated testing on commit
- Security scanning
- Container builds
- Automated deployment

## Monitoring and Observability

### Health Checks
- `/health` endpoint for uptime monitoring
- Database connection checks
- Service dependency checks

### Metrics (Planned)
- Request count and latency
- Error rates
- Active users
- Quote creation rate

### Logging (Planned)
- Structured logging
- Log levels (DEBUG, INFO, WARNING, ERROR)
- Centralized log aggregation
- SIEM integration

## Development Guidelines

### Code Style
- Follow PEP 8 for Python code
- Use descriptive variable names
- Keep functions small and focused
- Add docstrings to classes and methods

### Project Structure
- Models: Database table definitions
- Schemas: Request/response validation
- Services: Business logic layer
- Routes: API endpoint definitions

### Git Workflow
1. Create feature branch
2. Make changes
3. Test changes
4. Commit with clear message
5. Push and create PR
6. Code review
7. Merge to main

## Future Roadmap

### Phase 1 (Complete)
- FastAPI backend structure
- User and Quote CRUD
- Basic recommendation engine

### Phase 2 (Next)
- React frontend
- JWT authentication
- Admin dashboard

### Phase 3
- SIEM integration
- AD authentication
- Service monitoring

### Phase 4
- ML-based recommendations
- Advanced analytics
- Reporting features
