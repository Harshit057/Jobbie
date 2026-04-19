# Jobbie Backend - Python FastAPI

Clean, modern Python backend for the Jobbie job outreach engine.

## Quick Start

```bash
# Automated setup
cd backend
python setup.py

# Or manual
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env      # Edit with your database URL
python -m uvicorn app.main:app --reload
```

**Access:**
- API: http://localhost:8000/api
- Docs: http://localhost:8000/docs (interactive Swagger UI)
- Health: http://localhost:8000/health

## Project Structure

```
backend/
├── app/
│   ├── core/              # Core functionality (consolidated)
│   │   ├── config.py      # Settings & configuration
│   │   ├── jwt.py         # Authentication & security
│   │   ├── database/      # Database setup
│   │   ├── models/        # SQLAlchemy ORM models
│   │   ├── schemas/       # Pydantic data models
│   │   └── services/      # Business logic
│   ├── api/
│   │   └── routes/        # API endpoints (separate)
│   │       ├── auth.py
│   │       ├── users.py
│   │       ├── preferences.py
│   │       ├── companies.py
│   │       └── emails.py
│   ├── rag/               # RAG pipelines (separate)
│   └── main.py            # FastAPI app factory
├── requirements.txt       # Dependencies
├── .env.example           # Environment template
├── setup.py               # Quick setup
├── Dockerfile             # Container
└── docker-compose.yml     # Full stack
```

## API Endpoints

All endpoints prefixed with `/api`:

| Method | Endpoint | Auth | Purpose |
|--------|----------|------|---------|
| POST | /auth/signup | No | Register user |
| POST | /auth/login | No | Login user |
| GET | /auth/me | Yes | Current user |
| GET | /users/{id} | Yes | User profile |
| POST | /users/resume | Yes | Upload resume |
| POST | /preferences | Yes | Create preferences |
| GET | /preferences/{id} | Yes | Get preferences |
| PUT | /preferences/{id} | Yes | Update preferences |
| POST | /companies/search | Yes | Search companies |
| GET | /companies | Yes | Get companies |
| GET | /companies/{id} | Yes | Get company |
| POST | /emails/generate | Yes | Generate email |
| POST | /emails/send | Yes | Send email |
| GET | /emails/{id} | Yes | Get email |
| PUT | /emails/{id} | Yes | Update email |

## Environment Variables

```bash
# Required
DATABASE_URL=postgresql://user:password@host/database
JWT_SECRET_KEY=your-secret-min-32-characters

# Optional (defaults shown)
JWT_EXPIRATION_HOURS=24
API_HOST=0.0.0.0
API_PORT=8000
DEBUG=False
```

## Features

- ⚡ Fast startup (~100ms)
- 🐍 Low memory (~50MB idle)
- 📚 Auto-generated API docs
- 🔐 JWT + bcrypt authentication
- 🗄️ PostgreSQL with SQLAlchemy ORM
- 🐳 Docker ready
- ✅ Clean, consolidated structure

## Testing

### Interactive (Recommended)
Visit http://localhost:8000/docs and test endpoints directly in Swagger UI.

### Command Line
```bash
# Signup
curl -X POST http://localhost:8000/api/auth/signup \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"Pass123","first_name":"John"}'

# Login
curl -X POST http://localhost:8000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"Pass123"}'

# Protected route
curl -H "Authorization: Bearer TOKEN" \
  http://localhost:8000/api/auth/me
```

## Docker

```bash
# Build
docker build -t jobbie-backend .

# Run
docker run -p 8000:8000 --env-file .env jobbie-backend

# Full stack (with database)
docker-compose up
```

## Tech Stack

- **FastAPI** 0.104+ - Modern async web framework
- **SQLAlchemy** 2.0+ - ORM
- **Pydantic** 2.5+ - Data validation
- **PostgreSQL** - Database
- **Uvicorn** - ASGI server
- **python-jose** - JWT tokens
- **passlib** - Password hashing

## Troubleshooting

| Issue | Solution |
|-------|----------|
| ModuleNotFoundError | Activate venv: `source venv/bin/activate` |
| Connection refused | Check DATABASE_URL in .env |
| Port in use | Use different port: `--port 8001` |
| JWT auth fails | Verify JWT_SECRET_KEY (min 32 chars) |

## Next Steps

1. ✅ Backend setup complete
2. ⏳ OpenAI integration for emails
3. ⏳ Email service (SendGrid/Mailgun)
4. ⏳ File storage (S3/Azure)
5. ⏳ RAG pipelines for smart matching

---

Built with FastAPI and Python 3.9+
