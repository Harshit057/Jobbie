# Project Overview

This project has been restructured to separate the frontend and backend into distinct folders with a clear contract between them.

## Structure

- **frontend/** - Next.js application  
- **backend/** - Python FastAPI Backend (modernized from Java Spring Boot)

## Quick Start

### 1. Start the Backend (Python FastAPI)

**Option A: Using setup script (Recommended)**

```bash
cd backend

# Windows
python setup.py

# Linux/macOS
chmod +x setup.sh
./setup.sh
```

**Option B: Manual setup**

```bash
cd backend
python -m venv venv

# Windows
venv\Scripts\activate
# Linux/macOS
source venv/bin/activate

pip install -r requirements.txt
cp .env.example .env

# Edit .env with your database URL and JWT secret, then:
python -m uvicorn app.main:app --reload
```

API will be available at: http://localhost:8000  
Swagger Documentation: http://localhost:8000/docs  
Health Check: http://localhost:8000/health

### 2. Start the Frontend

```bash
cd frontend
pnpm install
pnpm dev
```

Frontend will be available at: http://localhost:3000

## API Contract

The API contract is documented in [api-gateway/API_CONTRACT.md](api-gateway/API_CONTRACT.md).

All API endpoints are prefixed with `/api`:

- **Users**: `/api/users`
- **Preferences**: `/api/preferences`
- **Companies**: `/api/companies`
- **Emails**: `/api/emails`

## Next Steps

1. Set up PostgreSQL database
2. Update database credentials in `api-gateway/src/main/resources/application.yml`
3. Update frontend environment variables in `frontend/.env.local`
4. Implement database entities and repositories in the backend
5. Connect frontend to real backend endpoints
6. Add external API integrations (OpenAI, email service, etc.)

## Documentation

- [Root README](README.md) - Overview and setup
- [Frontend README](frontend/README.md) - Frontend documentation
- [API Gateway README](api-gateway/README.md) - Backend documentation
- [API Contract](api-gateway/API_CONTRACT.md) - Frontend-Backend contract

## Development Workflow

1. Backend developer: Work in `api-gateway/` folder
2. Frontend developer: Work in `frontend/` folder
3. Both refer to `api-gateway/API_CONTRACT.md` for endpoint specifications
4. Backend exposes endpoints per contract
5. Frontend consumes endpoints per contract
