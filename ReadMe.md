# Girish Sharma – AI Systems & Agentic Portfolio Platform

[![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=FastAPI&logoColor=white)](https://fastapi.tiangolo.com/)
[![React](https://img.shields.io/badge/React-61DAFB?style=for-the-badge&logo=react&logoColor=black)](https://react.dev/)
[![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=for-the-badge&logo=typescript&logoColor=white)](https://www.typescriptlang.org/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)](https://www.postgresql.org/)
[![Apache Kafka](https://img.shields.io/badge/Apache_Kafka-231F20?style=for-the-badge&logo=apachekafka&logoColor=white)](https://kafka.apache.org/)
[![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)](https://www.docker.com/)

An enterprise-grade, agentic AI portfolio platform representing **Girish Sharma** (Computer Science Undergraduate at **NITK Surathkal**, former AI Intern at **Tech Mahindra**). The platform combines real-time RAG vector retrieval, hybrid SQL search (HNSW + TSVector Reciprocal Rank Fusion), asynchronous event streaming, job description alignment evaluation, and an interactive AI proxy agent.

---

## 🌟 Key Features

- **🤖 AI Technical Proxy (RAG Agent)**: Conversational assistant powered by Google Gemini LLM with function calling, grounding queries in PostgreSQL vector embeddings and relational records.
- **📄 Recruiter Lab & JD Alignment Engine**: Parses job descriptions in real time, evaluates technical fit scores (0–100%), extracts matched skill evidence, and identifies potential capability gaps.
- **🔍 Hybrid Vector & Keyword Retrieval**: PostgreSQL `pgvector` HNSW cosine similarity search combined with TSVector full-text search via SQL-level **Reciprocal Rank Fusion (RRF)**.
- **⚡ Async Telemetry & Event Streaming**: Decoupled message pipelines using **Apache Kafka** (AIOKafka) for micro-batch telemetry ingestion and real-time alert dispatching.
- **🛡️ Edge Defense & Rate Limiting**: Atomic **Redis Lua sliding-window rate limiter** enforcing 10 requests per 10-minute sliding window with HTTP 429 status handling.

---

## 🚀 Featured Engineering Projects

1. **OPSight** – AI-Powered Log Intelligence Platform  
   *LangGraph multi-agent RCA pipeline, Neo4j knowledge graph, OpenSearch, Kafka, WireMock service virtualization, and data masking-demasking modules.*
2. **TraceID** – Facial Recognition & Vector Search Platform  
   *Full-stack missing-person investigative platform connecting Next.js to Python Flask microservices for MTCNN facial landmarking and 512-dim FaceNet embeddings on Neon PostgreSQL.*
3. **BidBlitz** – High-Concurrency Auction System  
   *Real-time live auction engine using Node.js, Express.js, PostgreSQL, JWT authentication, and bcrypt salted hashing supporting 1,000+ concurrent simulated requests.*
4. **OS-Visualizer** – Real-Time Operating Systems Simulator  
   *Interactive educational tool visualizing CPU scheduling, process synchronization, deadlock handling, and memory management.*

---

## 🛠️ Technology Stack

| Layer | Technologies |
| :--- | :--- |
| **Frontend** | React 18, TypeScript, Vite, Tailwind CSS, Lucide Icons, Zustand |
| **Backend API** | Python 3.11+, FastAPI, SQLAlchemy (Async), Pydantic v2 |
| **AI / ML & Agents** | Google Gemini API (`gemini-2.5-flash`), LangGraph, MTCNN, FaceNet, OpenCV |
| **Databases** | PostgreSQL (`pgvector`, HNSW, RRF), MongoDB (AsyncIOMotor / Pydantic), Neo4j |
| **Caching & Messaging** | Redis (Lua Scripts, aioredis), Apache Kafka (AIOKafka) |
| **Testing & Virtualization**| WireMock (43 calibrated stubs), K6 Load Testing |
| **DevOps & Tooling** | Docker, Docker Compose, `uv`, Vercel |

---

## 💻 Local Development Setup

### Prerequisites
- [Docker & Docker Compose](https://www.docker.com/)
- [Python 3.11+](https://www.python.org/) & [`uv`](https://github.com/astral-sh/uv) (or standard `pip` / `venv`)
- [Node.js 18+](https://nodejs.org/) & `npm`

### 1. Clone & Environment Configuration
```bash
git clone https://github.com/Girish1101/agentic-portfolio.git
cd agentic-portfolio

# Copy environment variables template
cp .env.example .env
```

### 2. Start Infrastructure Services
Launch PostgreSQL, MongoDB, Redis, Kafka, Zookeeper, and WireMock via Docker Compose:
```bash
docker compose up -d
```

### 3. Database Migration & Vector Seeding
Populate PostgreSQL with canonical skills, experiences, projects, and 768-dim vector embeddings:
```bash
# Using uv:
uv run --directory backend python ../scripts/seed_data.py

# Or using standard python:
python scripts/seed_data.py
```

> **Note**: For production database seeding, pass the confirmation flag:
> ```bash
> python scripts/seed_data.py --confirm-prod
> ```

### 4. Launch Backend API Server
```bash
# From workspace root using uv:
uv run --directory backend uvicorn app.main:app --reload --port 8000

# Or directly in backend directory:
cd backend
uvicorn app.main:app --reload --port 8000
```
Backend API interactive docs will be available at: `http://localhost:8000/docs`

### 5. Launch Frontend Application
In a new terminal:
```bash
cd frontend
npm install
npm run dev
```
Frontend web portal will be accessible at: `http://localhost:5173`

---

## 🌐 Production Deployment Guide (Neon + Vercel + GitHub Pages)

### Step 1: Database Setup (Neon PostgreSQL)
1. Create a PostgreSQL project on [Neon.tech](https://neon.tech/).
2. Copy your connection URI with `sslmode=require` (e.g., `postgresql://neondb_owner:pass@ep-xxx.neon.tech/neondb?sslmode=require`).
3. Seed the Neon database with vector embeddings:
   ```bash
   DATABASE_URL="postgresql://neondb_owner:pass@ep-xxx.neon.tech/neondb?sslmode=require" GEMINI_API_KEY="your_api_key" python scripts/seed_data.py --confirm-prod
   ```

### Step 2: Backend API Deployment (Vercel)
1. Import the repository into [Vercel](https://vercel.com).
2. Set Root Directory to repository root (or `backend`).
3. Add Environment Variables under Vercel Project Settings:
   - `ENVIRONMENT`: `production`
   - `DATABASE_URL`: Your Neon PostgreSQL connection string
   - `GEMINI_API_KEY`: Google Gemini API Key
   - `CORS_ORIGINS`: `https://Girish1101.github.io`
4. Click **Deploy**. Vercel will build the serverless functions via `@vercel/python` using `backend/api/index.py`. Your backend URL will be: `https://<your-vercel-app>.vercel.app`.

### Step 3: Frontend Deployment (GitHub Pages)
1. In `frontend/src/config/api.ts` or as an environment variable, set your Vercel API URL:
   ```bash
   VITE_API_BASE_URL=https://<your-vercel-app>.vercel.app
   ```
2. Deploy to GitHub Pages using the configured npm script:
   ```bash
   cd frontend
   npm run deploy
   ```
3. On GitHub, go to **Repository Settings > Pages** and select `gh-pages` branch as source.

---

## 📡 API Endpoint Overview

- `POST /api/v1/agent/chat` – Interactive AI Proxy stream / function calling endpoint
- `GET /api/v1/portfolio/projects` – List candidate featured projects & metadata
- `GET /api/v1/portfolio/experiences` – List employment & internship history
- `GET /api/v1/portfolio/skills` – Categorized technical skills inventory
- `POST /api/v1/recruiter/analyze-jd` – Analyze job description & compute match fit score
- `GET /api/v1/health` – System & database health status check

---

## 📬 Contact & Links

- **Email**: [sharmagirish0a26z@gmail.com](mailto:sharmagirish0a26z@gmail.com)
- **GitHub**: [github.com/Girish1101](https://github.com/Girish1101)
- **LinkedIn**: [Girish Sharma](https://linkedin.com/in/girish-sharma-)
- **Education**: National Institute of Technology Karnataka (NITK Surathkal) – B.Tech Computer Science ('27)