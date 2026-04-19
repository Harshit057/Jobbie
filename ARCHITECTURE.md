# 🏗️ Jobbie AI Architecture - Build From Scratch

## Overview
Complete custom AI backend with model training, RAG pipelines, and automation - **NOT relying on external AI APIs**.

## Core Components

### 1. **Data Architecture**
- **Raw Data Sources**: Job postings, company databases, industry trends
- **Data Pipeline**: Ingestion → Cleaning → Vectorization → Storage
- **Vector Store**: FAISS/Chroma for semantic search
- **SQL Database**: PostgreSQL for structured data

### 2. **Model Training Pipeline**
- **Embedding Model**: Fine-tuned sentence transformers for job/company embeddings
- **Ranking Model**: LTR (Learning to Rank) model for relevance scoring
- **Email Generation Model**: Fine-tuned LLM (using Hugging Face) for personalized emails
- **Candidate Matching Model**: Neural network for job-candidate matching

### 3. **RAG System** (Retrieval Augmented Generation)
- **Retriever**: Vector similarity search from embeddings
- **Reranker**: Learning-to-rank model to improve precision
- **Generator**: Fine-tuned language model for email composition
- **Context Manager**: Manage retrieved documents and company data

### 4. **Backend Services**
- **API Layer**: FastAPI with proper auth and validation
- **RAG Engine**: Orchestrate retrieval and generation
- **Model Inference**: Batch and real-time prediction
- **Task Queue**: Celery for async tasks (email generation, training)
- **Cache Layer**: Redis for performance optimization

### 5. **Database Schema**
- **Users**: Authentication and profiles
- **Companies**: Company data and profiles
- **Job Postings**: Job listings
- **Embeddings**: Vector representations
- **Training Data**: Labeled datasets for model training
- **Email Templates**: Generated and custom templates
- **Metrics**: Performance tracking

### 6. **Training & Optimization**
- **Data Labeling**: Semi-supervised learning pipeline
- **Model Fine-tuning**: Continuous improvement
- **Evaluation**: Metrics like MAP@K, MRR for ranking
- **A/B Testing**: Version comparison

### 7. **Automation**
- **Data Collection**: Web scraping and API integration
- **Model Retraining**: Scheduled fine-tuning
- **Email Campaign Automation**: Sending and tracking
- **Performance Monitoring**: Analytics and alerts

## Directory Structure
```
backend/
├── app/
│   ├── main.py              # FastAPI app entry
│   ├── api/                 # REST endpoints
│   │   ├── auth.py
│   │   ├── companies.py
│   │   ├── emails.py
│   │   ├── search.py
│   │   └── rag.py           # RAG endpoints
│   ├── core/
│   │   ├── config.py        # Settings and env
│   │   ├── database.py      # DB connections
│   │   ├── models.py        # SQLAlchemy models
│   │   └── schemas.py       # Pydantic schemas
│   ├── rag/
│   │   ├── retriever.py     # Vector search logic
│   │   ├── reranker.py      # Ranking model
│   │   ├── generator.py     # LLM for emails
│   │   └── orchestrator.py  # RAG pipeline
│   ├── models/
│   │   ├── embedder.py      # Embedding model
│   │   ├── ranker.py        # Ranking model
│   │   └── llm.py           # LLM wrapper
│   ├── training/
│   │   ├── data_loader.py   # Load training data
│   │   ├── trainer.py       # Model training
│   │   └── evaluator.py     # Performance metrics
│   ├── data/
│   │   ├── scraper.py       # Web scraping
│   │   ├── processor.py     # Data cleaning
│   │   └── loader.py        # Database loading
│   ├── automation/
│   │   ├── scheduler.py     # Task scheduling
│   │   ├── workers.py       # Async workers
│   │   └── pipelines.py     # Data pipelines
│   └── utils/
│       ├── logging.py
│       └── validators.py
├── alembic/                 # Database migrations
├── scripts/
│   ├── init_db.py          # Initialize database
│   ├── train_models.py     # Train all models
│   ├── scrape_data.py      # Collect training data
│   └── evaluate.py         # Model evaluation
├── tests/
├── Dockerfile
├── requirements.txt
├── docker-compose.yml
└── .env.example
```

## Technology Stack
- **FastAPI**: Web framework
- **SQLAlchemy**: ORM
- **PostgreSQL**: Primary database
- **FAISS/Chroma**: Vector database
- **Sentence-Transformers**: Embeddings
- **Transformers (HF)**: Fine-tuned LLM
- **LightGBM/XGBoost**: Ranking model
- **Celery**: Async tasks
- **Redis**: Caching and task queue
- **Pydantic**: Data validation
- **Alembic**: Database migrations

## Implementation Phases

### Phase 1: Foundation (This session)
- [ ] Database schema and models
- [ ] Vector database setup (FAISS)
- [ ] Basic embedding model
- [ ] API structure and auth

### Phase 2: RAG Pipeline
- [ ] Retriever implementation
- [ ] Reranker model
- [ ] Generator (fine-tuned LLM)
- [ ] RAG orchestrator

### Phase 3: Model Training
- [ ] Data collection/scraping
- [ ] Training data loader
- [ ] Fine-tuning pipeline
- [ ] Evaluation framework

### Phase 4: Automation
- [ ] Celery task queue setup
- [ ] Scheduled pipelines
- [ ] Email automation
- [ ] Model monitoring

### Phase 5: Optimization
- [ ] A/B testing framework
- [ ] Performance tuning
- [ ] Production deployment
- [ ] CI/CD pipeline

## Data Flow

```
User Input (Company)
    ↓
[Embedding] → Vector Store
    ↓
[Retriever] → Top-K Companies
    ↓
[Reranker] → Ranked Results
    ↓
[Generator] → Personalized Email
    ↓
[Validation] → Output
```

## Success Metrics
- Email open rates
- Reply rates
- Meeting conversion rates
- Model inference latency
- Relevance score (NDCG@5)
- User satisfaction

## Next Steps
1. Set up PostgreSQL and Vector DB
2. Create database schema
3. Implement basic embeddings
4. Build RAG pipeline foundation
5. Create training data pipeline
