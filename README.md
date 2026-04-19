# Jobbie AI - Custom AI-Powered Job Outreach Engine

A full-stack SaaS application with **custom backend AI models** (RAG, embeddings, ranking) that helps job seekers find companies and send personalized cold emails. Built with Next.js, FastAPI, PostgreSQL, and real machine learning—no external AI APIs.

**Status:** Phase 5 Implementation ✅ | 35% Complete

## Key Highlights

🎯 **Custom AI Backend** - Built from scratch with FAISS vectors, sentence-transformers, and fine-tuning pipelines  
🚀 **Full RAG System** - Retrieval, reranking, and generation for intelligent email composition  
💾 **PostgreSQL + Vector DB** - Hybrid search combining SQL and semantic search  
📊 **Real-time Analytics** - Email tracking, response monitoring, and performance metrics  
🔐 **Secure Auth** - JWT-based authentication with resume management  
📱 **Responsive Design** - Modern Next.js frontend with Tailwind CSS & shadcn/ui

## Features

### 🎯 Company Discovery
- Intelligent company search and filtering
- Industry-based matching
- Company size and location filters
- AI-powered relevance scoring

### 📧 Email Generation
- AI-powered personalized email generation
- Company-specific customization
- Email preview and editing
- Template library support

### 📊 Dashboard
- Real-time statistics and metrics
- Email performance tracking
- Response rate monitoring
- Interview scheduling tracker

### 🔐 User Management
- Secure authentication system
- Resume upload and management
- Job preferences configuration
- Account settings and preferences

### 📱 Responsive Design
- Mobile-first design approach
- Beautiful, modern UI with gradients
- Smooth animations and transitions
- Dark mode support ready

## Tech Stack

**Frontend:**
- Next.js 16, React 19, TypeScript
- Tailwind CSS 4, shadcn/ui components
- Lucide React icons
- Responsive, dark mode ready

**Backend:**
- FastAPI with async support
- PostgreSQL with SQLAlchemy ORM
- FAISS vector database
- Sentence Transformers for embeddings
- Docker & Docker Compose

**AI/ML Components:**
- Custom embedding models
- Learning-to-rank reranking
- RAG pipeline (Retriever → Reranker → Generator)
- Fine-tuning infrastructure

**Infrastructure:**
- JWT authentication
- Redis caching ready
- Celery async tasks ready
- Alembic database migrations

## Recent Additions - Phase 5 Implementation ✨

### Backend API Routes & Services
- **Authentication Endpoints** - User registration, login, token refresh
- **Company Management** - Search, filter, fetch company data with embeddings
- **Email Generation** - RAG-powered personalized email composition
- **Model Management** - Endpoints for embeddings, rankings, predictions
- **RAG Endpoints** - Retrieval, reranking, and generation pipelines

### Core Backend Infrastructure
- **Database Layer** - SQLAlchemy models for users, companies, jobs, emails, embeddings
- **Vector Search** - FAISS-based semantic search with metadata tracking
- **Embeddings** - Sentence transformers for text vectorization
- **Reranking** - Learning-to-rank models for improving search precision
- **Email Generation** - Template-based and LLM-powered email composition
- **RAG Orchestrator** - Coordinates retriever → reranker → generator pipeline

### API Dependencies & Utilities
- **Dependency Injection** - FastAPI dependencies for auth, database, models
- **Request/Response Schemas** - Pydantic models for type safety
- **Error Handling** - Proper HTTP exception handling
- **Async Support** - Non-blocking database and model operations

### Database & Initialization
- **12 SQLAlchemy Models** - Users, Companies, JobPostings, Emails, Embeddings, Training Data, Models, Metrics
- **PostgreSQL Integration** - Full ORM with relationships and constraints
- **Migration Ready** - Alembic setup for schema versioning
- **Seeding Scripts** - Initialize database with sample data

## Project Structure

```
jobbie/
├── frontend/                    # Next.js Frontend
│   ├── app/
│   │   ├── api/                # Frontend API routes
│   │   ├── auth/               # Auth pages (login, signup)
│   │   ├── dashboard/          # Main dashboard
│   │   ├── emails/             # Email management
│   │   ├── onboarding/         # Signup flow
│   │   ├── search/             # Company search
│   │   ├── settings/           # User settings
│   │   ├── layout.tsx          # Root layout
│   │   └── page.tsx            # Landing page
│   ├── components/
│   │   ├── ui/                 # shadcn/ui components
│   │   ├── layout/             # Header, Sidebar
│   │   ├── dashboard/          # Dashboard components
│   │   ├── emails/             # Email components
│   │   └── search/             # Search components
│   ├── hooks/                  # Custom React hooks
│   ├── lib/                    # Utils, validation, constants
│   ├── package.json
│   └── tsconfig.json
│
├── backend/                     # FastAPI Backend
│   ├── app/
│   │   ├── main.py             # FastAPI application entry
│   │   ├── api/                # REST endpoints
│   │   │   ├── auth.py         # Authentication routes
│   │   │   ├── companies.py    # Company search routes
│   │   │   ├── emails.py       # Email management routes
│   │   │   ├── rag.py          # RAG pipeline routes
│   │   │   ├── models.py       # Model inference routes
│   │   │   └── dependencies.py # FastAPI dependencies
│   │   ├── core/
│   │   │   ├── config.py       # Settings & environment
│   │   │   ├── database.py     # PostgreSQL connection
│   │   │   ├── models.py       # SQLAlchemy ORM models (12 tables)
│   │   │   ├── schemas.py      # Pydantic request/response schemas
│   │   │   ├── jwt.py          # JWT token handling
│   │   │   └── vector_db.py    # FAISS vector database
│   │   ├── models/
│   │   │   ├── embedder.py     # Sentence transformer embeddings
│   │   │   ├── ranker.py       # Learning-to-rank models
│   │   │   └── llm.py          # LLM wrapper for email generation
│   │   ├── rag/
│   │   │   ├── retriever.py    # Vector similarity search
│   │   │   ├── reranker.py     # ML-based reranking
│   │   │   ├── generator.py    # Email generation (template & LLM)
│   │   │   └── orchestrator.py # RAG pipeline coordination
│   │   ├── training/           # Model training pipelines
│   │   ├── automation/         # Scheduling & async workers
│   │   ├── utils/              # Logging, validation
│   │   └── __init__.py
│   ├── scripts/
│   │   ├── init_db.py          # Database initialization
│   │   ├── ingest_data.py      # Data loading & embedding
│   │   ├── train_models.py     # Model fine-tuning
│   │   └── evaluate.py         # Performance evaluation
│   ├── alembic/                # Database migrations
│   ├── tests/                  # Test suite
│   ├── requirements.txt        # Python dependencies
│   ├── .env.example            # Environment variables template
│   ├── Dockerfile              # Docker image definition
│   └── docker-compose.yml      # Local dev environment
│
├── api-gateway/                # API Gateway docs
│   └── API_CONTRACT.md         # API specifications
│
├── ARCHITECTURE.md             # Detailed system architecture
├── IMPLEMENTATION_SUMMARY.md   # Phase implementation status
├── ROADMAP_CHECKLIST.md        # Project roadmap & checklist
├── GETTING_STARTED.md          # Quick start guide
├── README.md                   # This file
├── package.json                # Root workspace config
├── pnpm-lock.yaml              # Dependency lock file
└── .git/                       # Version control
```

## Getting Started

### Prerequisites
- Node.js 18+ & pnpm (Frontend)
- Python 3.10+ (Backend)
- PostgreSQL 14+ (Database)
- Optional: Docker & Docker Compose

### Frontend Setup

```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
pnpm install

# Create .env.local with API endpoints
# API_URL=http://localhost:8000

# Run development server
pnpm dev
```

Frontend runs at `http://localhost:3000`

### Backend Setup

```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python -m venv venv
venv/Scripts/activate  # Windows
source venv/bin/activate  # Mac/Linux

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env with your PostgreSQL URL and settings

# Initialize database
python scripts/init_db.py

# Optional: Ingest sample data and train models (takes 2-3 minutes)
python scripts/ingest_data.py
python scripts/train_models.py

# Start backend server
uvicorn app.main:app --reload
```

Backend API runs at `http://localhost:8000`  
API Documentation at `http://localhost:8000/docs` (Swagger UI)

### Docker Setup

```bash
# Build and run with Docker Compose (includes PostgreSQL + FastAPI)
cd backend
docker-compose up --build

# Frontend still needs to run locally
cd frontend
pnpm dev
```

## Frontend Pages

1. **Landing Page** (`/`) - Marketing landing page with features and CTA
2. **Sign Up** (`/auth/signup`) - User registration with email verification
3. **Login** (`/auth/login`) - User authentication
4. **Resume Upload** (`/onboarding/resume`) - Upload resume for AI analysis
5. **Preferences** (`/onboarding/preferences`) - Set job search preferences
6. **Dashboard** (`/dashboard`) - Main application dashboard with stats
7. **Company Search** (`/search`) - Find and filter companies with AI ranking
8. **Email Preview** (`/emails/preview`) - Preview AI-generated personalized emails
9. **Settings** (`/settings`) - User account settings and preferences

## Backend API Endpoints

### Authentication
- `POST /api/auth/signup` - User registration
- `POST /api/auth/login` - User login
- `POST /api/auth/refresh` - Refresh JWT token
- `POST /api/auth/logout` - User logout

### Companies
- `GET /api/companies/search` - Search companies with filters
- `GET /api/companies/{id}` - Get company details
- `GET /api/companies/{id}/embeddings` - Get company embeddings
- `POST /api/companies/bulk` - Bulk ingest companies

### Emails
- `POST /api/emails/generate` - Generate personalized email
- `GET /api/emails/history` - Get email history
- `POST /api/emails/send` - Send email campaign
- `GET /api/emails/{id}/tracking` - Get email tracking data

### RAG Pipeline
- `POST /api/rag/retrieve` - Retrieve relevant company context
- `POST /api/rag/rerank` - Rerank retrieved results
- `POST /api/rag/generate` - Generate email using RAG
- `POST /api/rag/full` - Full RAG pipeline (retrieve + rerank + generate)

### Models
- `POST /api/models/embed` - Create embeddings
- `POST /api/models/rank` - Rank items using ranking model
- `POST /api/models/predict` - Generic model prediction

## Documentation

- **[ARCHITECTURE.md](ARCHITECTURE.md)** - Detailed system design, components, and data flow
- **[IMPLEMENTATION_SUMMARY.md](IMPLEMENTATION_SUMMARY.md)** - Phase-by-phase implementation status
- **[ROADMAP_CHECKLIST.md](ROADMAP_CHECKLIST.md)** - Project roadmap and feature checklist
- **[GETTING_STARTED.md](GETTING_STARTED.md)** - Quick start guide
- **[api-gateway/API_CONTRACT.md](api-gateway/API_CONTRACT.md)** - API specifications and contracts
9. **Sent Emails** (`/emails`) - Track sent emails and responses
10. **Settings** (`/settings`) - User account and app settings

## API Endpoints

### Authentication
- `POST /api/auth/signup` - Register new user
- `POST /api/auth/login` - Login user
- `POST /api/auth/logout` - Logout user

### Companies
- `GET /api/companies/search` - Search companies with filters

## Color Palette

The app uses a modern professional color scheme:
- **Primary**: Blue/Purple (#3B82F6, #7C3AED)
- **Secondary**: Cyan/Teal variants
- **Background**: Deep Navy (#0F1729)
- **Text**: White and slate grays
- **Accents**: Vibrant gradients

## Database Schema

The application includes SQL migrations for:
- Users table (authentication & profiles)
- Resumes table (resume storage)
- Preferences table (job search preferences)
- Companies table (company database)
- Emails table (email tracking)
- Activity logs table (user activity tracking)

See `scripts/init-db.sql` for the complete schema.

## Components

### Reusable Components
- `StatCard` - Display statistics with icons
- `CompanyCard` - Show company information with match score
- `EmailTemplate` - Email preview and editing
- `Sidebar` - Navigation sidebar
- `Header` - Top navigation bar

### UI Components (shadcn/ui)
- Button
- Card
- Input
- Textarea
- Badge
- Checkbox
- Select
- Toast notifications

## Utilities

- `useAuth` - Authentication hook
- `helpers.ts` - Formatting, validation, and helper functions
- Email validation and formatting
- Password strength validation
- Score color mapping

## Development

### Code Style
- TypeScript for type safety
- Tailwind CSS for styling
- Component-based architecture
- Server and Client components

### Best Practices
- Mobile-first responsive design
- Accessibility with semantic HTML and ARIA
- Proper error handling
- Loading states and feedback

## Deployment

### Deploy to Vercel
1. Click the "Publish" button in v0
2. Connect your GitHub repository
3. Deploy automatically

### Environment Variables
- `DATABASE_URL` - PostgreSQL connection string (when backend ready)
- `API_KEY` - API keys for external services

## Future Enhancements

- Real database integration with PostgreSQL
- AI email generation using OpenAI or similar
- Email sending integration (SendGrid, Mailgun)
- Advanced analytics and reporting
- Email template builder
- Integration with LinkedIn
- Calendar integration for scheduling
- Multi-user team accounts

## License

This project is provided as-is for educational and commercial use.

## Support

For issues or questions, please check the troubleshooting section or contact support.
