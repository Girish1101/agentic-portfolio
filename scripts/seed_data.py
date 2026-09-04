import asyncio
import json
import uuid
import math
import os
import sys
from datetime import date
from dotenv import load_dotenv
import asyncpg
from google import genai

# Load .env.local first if available, else .env
load_dotenv(".env.local")
load_dotenv(".env")

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://postgres:postgres@localhost:5432/portfolio_db")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "gemini-embedding-001")
ENVIRONMENT = os.getenv("ENVIRONMENT", "development")

# Strip async driver prefix if present for raw asyncpg connection
if "postgresql+asyncpg://" in DATABASE_URL:
    DATABASE_URL = DATABASE_URL.replace("postgresql+asyncpg://", "postgresql://")

def is_production_db(url: str) -> bool:
    cloud_indicators = ["neon.tech", "amazonaws.com", "supabase.co", "render.com", "elephantsql.com"]
    return any(indicator in url for indicator in cloud_indicators) or ENVIRONMENT.lower() == "production"


def get_embedding(text: str) -> list[float]:
    """Generates 768-dim embedding via Gemini or deterministic fallback vector."""
    if GEMINI_API_KEY:
        try:
            client = genai.Client(api_key=GEMINI_API_KEY)
            from google.genai import types
            response = client.models.embed_content(
                model=EMBEDDING_MODEL,
                contents=text,
                config=types.EmbedContentConfig(output_dimensionality=768)
            )
            if response.embeddings and len(response.embeddings) > 0:
                emb = response.embeddings[0].values
                if len(emb) == 768:
                    return list(emb)
        except Exception as e:
            print(f"Gemini API embed fallback triggered: {e}")
    
    # Deterministic pseudo-random normalized 768-dim embedding based on text hash
    h = hash(text)
    raw = [math.sin(h + i) for i in range(768)]
    norm = math.sqrt(sum(x * x for x in raw))
    return [x / norm for x in raw]

SEED_SKILLS = [
    # Languages
    ("Python", "Programming Language", "Expert"),
    ("JavaScript", "Programming Language", "Expert"),
    ("TypeScript", "Programming Language", "Advanced"),
    ("C", "Programming Language", "Expert"),
    ("C++", "Programming Language", "Expert"),
    ("HTML5 / CSS3", "Web Frontend", "Expert"),
    ("SQL", "Programming Language", "Expert"),
    
    # Frameworks & Technologies
    ("Next.js & React.js", "Web Frontend", "Expert"),
    ("Node.js & Express.js", "Backend Framework", "Expert"),
    ("Flask", "Backend Framework", "Advanced"),
    ("FastAPI", "Backend Framework", "Expert"),
    ("Tailwind CSS", "Web Frontend", "Advanced"),
    ("REST APIs & JWT", "API & Security", "Expert"),
    ("FaceNet & MTCNN", "Computer Vision & Deep Learning", "Advanced"),
    ("OpenCV", "Computer Vision", "Advanced"),
    ("LangGraph", "Multi-Agent Systems & AI Orchestration", "Expert"),
    ("Apache Kafka", "Event Streaming", "Advanced"),
    ("OpenSearch", "Search & Analytics", "Advanced"),
    ("Neo4j", "Graph Database", "Advanced"),
    ("Docker", "Containerization & DevOps", "Advanced"),
    
    # Databases & Developer Tools
    ("PostgreSQL & MySQL", "Database Systems", "Expert"),
    ("MongoDB & Mongoose", "Database Systems", "Advanced"),
    ("Pinecone (Vector DB)", "Vector Database", "Advanced"),
    ("Cloudinary", "Cloud Media Management", "Intermediate"),
    ("WireMock & K6", "Service Virtualization & Load Testing", "Advanced"),
    ("Git & GitHub", "Developer Tools & Version Control", "Expert"),
    ("Postman & VS Code", "Developer Tools", "Expert"),
    ("Jupyter Lab & Poetry", "Developer Tools & Data Science", "Advanced"),
    
    # Coursework & Soft Skills
    ("Data Structures & Algorithms", "Relevant Coursework", "Expert"),
    ("Operating Systems & Computer Architecture", "Relevant Coursework", "Expert"),
    ("DBMS & Object Oriented Programming", "Relevant Coursework", "Expert"),
    ("Discrete Mathematics & Digital Systems Design", "Relevant Coursework", "Advanced"),
    ("Linear Algebra & Probability Theory", "Relevant Coursework", "Advanced"),
    ("Problem Solving & Adaptability", "Soft Skills", "Expert"),
    ("Teamwork & Project Management", "Soft Skills", "Expert"),
]

SEED_PROJECTS = [
    {
        "slug": "opsight",
        "title": "OPSight",
        "tagline": "AI-powered log intelligence platform for real-time anomaly detection & root-cause analysis",
        "problem_statement": "Millions of raw operational log events overwhelm DevOps and reliability teams, making root-cause diagnosis slow (40+ minutes) and prone to human error.",
        "solution_overview": "Engineered core modules of an AI-driven observability platform – LangGraph multi-agent RCA pipeline, Neo4j-backed knowledge graph, automated log correlation, service stub virtualization, and a Masking-DeMasking module for secure data handling.",
        "architecture_metadata": {
            "agent_orchestration": "LangGraph multi-agent RCA pipeline + Neo4j Knowledge Graph",
            "ingestion_stack": "Python, Kafka, OpenSearch, FastAPI, Docker",
            "testing_privacy": "WireMock service stubs, K6 load testing, Masking-DeMasking module"
        },
        "impact_metrics": [
            "Cut root-cause diagnosis time from 40+ minutes to seconds by correlating 1.12M+ requests (87% confidence)",
            "Validated reliability across 161,931 diagnostic checks (94.6% pass rate)",
            "Zero-risk secure data handling via Masking-DeMasking privacy module"
        ],
        "github_url": "https://github.com/Girish1101/OPSight",
        "live_demo_url": "https://github.com/Girish1101/OPSight",
        "is_featured": True,
        "display_order": 1
    },
    {
        "slug": "traceid",
        "title": "TraceID",
        "tagline": "Full-stack investigative platform cross-referencing field photos with missing-person dossiers using facial detection & vector similarity",
        "problem_statement": "Field operations and missing-person investigations require cross-referencing field photography against thousands of dossiers without high search latency or false positive candidate matches.",
        "solution_overview": "Architected TraceID, a full-stack investigative platform that cross-references field photography against missing-person dossiers using multi-box face detection and vector similarity matching. Connected a Next.js frontend to Python Flask microservices for real-time MTCNN facial landmarking and 512-dim FaceNet embeddings against a Neon PostgreSQL database.",
        "architecture_metadata": {
            "frontend": "Next.js frontend interface",
            "microservices": "Python Flask microservices architecture",
            "computer_vision": "MTCNN facial landmarking & 512-dim FaceNet embeddings",
            "vector_database": "Neon PostgreSQL with L2-normalized feature vector indexing"
        },
        "impact_metrics": [
            "Achieved >96% candidate retrieval accuracy across missing-person dossiers",
            "Reduced search latency to <120ms per query through L2-normalized feature vector indexing",
            "Connected Next.js frontend to Python Flask microservices for real-time MTCNN landmarking and 512-dim FaceNet embeddings"
        ],
        "github_url": "https://github.com/Girish1101/TraceID",
        "live_demo_url": "https://github.com/Girish1101/TraceID",
        "is_featured": True,
        "display_order": 2
    },
    {
        "slug": "bidblitz",
        "title": "BidBlitz – Live Auction System",
        "tagline": "High-concurrency auction engine using Node.js, Express.js, PostgreSQL, JWT & bcrypt",
        "problem_statement": "Traditional e-commerce auction platforms suffer from race conditions, sluggish session handling, and high database query retrieval latency under concurrent bidding workloads.",
        "solution_overview": "Architected a high-concurrency auction engine using Node.js, Express, and PostgreSQL, enabling sub-200ms bid updates and supporting 1,000+ concurrent simulated requests. Engineered a secure authentication pipeline with JWT and bcrypt salted hashing, and designed a normalized relational database schema with optimized indexing.",
        "architecture_metadata": {
            "backend": "Node.js, Express.js, JWT Authentication, bcrypt salted hashing",
            "database": "PostgreSQL normalized relational schema with optimized indexing & FK constraints",
            "concurrency": "Sub-200ms bid updates supporting 1,000+ concurrent simulated requests"
        },
        "impact_metrics": [
            "Architected high-concurrency auction engine enabling sub-200ms bid updates for 1,000+ concurrent simulated requests",
            "Engineered secure authentication pipeline with JWT and bcrypt salted hashing, mitigating unauthorized access by 100%",
            "Designed normalized relational database schema with optimized indexing, reducing average query retrieval time by 35%"
        ],
        "github_url": "https://github.com/Girish1101/BidBlitz",
        "live_demo_url": "https://github.com/Girish1101/BidBlitz",
        "is_featured": True,
        "display_order": 3
    },
    {
        "slug": "os-visualizer",
        "title": "OS-Visualizer",
        "tagline": "Interactive realtime Operating Systems simulator visualizing scheduling, memory & concurrency",
        "problem_statement": "Abstract operating system concepts like synchronization, deadlock handling, memory allocation, and CPU scheduling are difficult to conceptualize without real-time visual step-throughs.",
        "solution_overview": "Built an interactive realtime Operating Systems simulator visualizing core OS concepts including system calls, CPU scheduling algorithms, process synchronization, deadlock prevention/handling, memory management, disk scheduling, and file allocation.",
        "architecture_metadata": {
            "tech_stack": "Python, HTML, CSS, JavaScript",
            "core_features": "CPU scheduling, Deadlocks, Memory management, System calls, Disk scheduling",
            "team": "Collaborated with a 10-member team for modular architecture"
        },
        "impact_metrics": [
            "Interactive realtime visualization for all core OS algorithms & concurrency concepts",
            "Modular architecture extending simulator into an interactive web-based educational tool"
        ],
        "github_url": "https://github.com/Girish1101/OS-Visualizer",
        "live_demo_url": "https://github.com/Girish1101/OS-Visualizer",
        "is_featured": True,
        "display_order": 4
    }
]

SEED_EXPERIENCES = [
    {
        "company": "Tech Mahindra",
        "role": "Artificial Intelligence (AI) Intern",
        "location": "Bangalore / Remote",
        "employment_type": "Internship",
        "start_date": date(2026, 5, 1),
        "end_date": date(2026, 7, 31),
        "summary": "Architected an end-to-end AI-driven observability platform using FastAPI and Kafka, automating log parsing, real-time anomaly detection, and incident remediation across distributed systems.",
        "achievements": [
            "Architected an end-to-end AI-driven observability platform using FastAPI and Kafka, automating log parsing, real-time anomaly detection, and incident remediation across distributed systems.",
            "Engineered an autonomous Root-Cause Analysis (RCA) engine with LangGraph multi-agent orchestration and a Neo4j knowledge graph, slashing MTTR from 40+ minutes to seconds across 1.12M+ requests (87% confidence).",
            "Developed a self-monitoring telemetry framework with 14 real-time health detectors and secure data masking-demasking modules to monitor LLM gateways, vector indices, and relational databases.",
            "Built a WireMock service-virtualization suite of 43 calibrated stubs from 1.5M+ production logs, achieving zero-risk CI pipeline testing under loads of 400 requests/sec with a 94.6% pass rate across 160k+ checks."
        ]
    }
]

SEED_FAQS = [
    {
        "question": "What is Girish's background, education, and target career roles?",
        "answer": "Girish Sharma is a Computer Science undergraduate at the National Institute of Technology Karnataka (NITK Surathkal, B.Tech '27, GPA: 7.70). He targets AI/ML Engineer and Software Engineer roles. He brings hands-on experience in AI Agents, computer vision (FaceNet/MTCNN), vector similarity search, service virtualization, backend APIs, RAG, and self-monitoring platform health systems.",
        "category": "general",
        "related_project_slug": None,
        "related_company_slug": None,
    },
    {
        "question": "What did Girish build during his AI Internship at Tech Mahindra?",
        "answer": "At Tech Mahindra, Girish architected an AI-driven observability platform using FastAPI and Kafka, engineered a LangGraph multi-agent RCA engine with Neo4j (slashing MTTR from 40+ min to seconds across 1.12M+ requests), developed a telemetry framework with 14 live health detectors and privacy masking-demasking, and built a WireMock virtualization layer of 43 stubs supporting load testing up to 400 req/sec (94.6% pass rate across 160k+ checks).",
        "category": "technical_tradeoff",
        "related_project_slug": None,
        "related_company_slug": "tech-mahindra",
    },
    {
        "question": "How does Girish's TraceID missing-person investigative platform work?",
        "answer": "TraceID cross-references field photography against missing-person dossiers using multi-box face detection and vector similarity matching. It connects a Next.js frontend to Python Flask microservices for real-time MTCNN facial landmarking and 512-dim FaceNet embeddings against a Neon PostgreSQL database with L2-normalized feature vector indexing, achieving >96% retrieval accuracy and <120ms latency.",
        "category": "architecture",
        "related_project_slug": "traceid",
        "related_company_slug": None,
    },
    {
        "question": "How does Girish's OPSight log intelligence platform work?",
        "answer": "OPSight transforms raw operational logs into real-time anomaly detection and root-cause analysis using a LangGraph multi-agent pipeline, Neo4j knowledge graph, OpenSearch, Kafka, and WireMock. It cut diagnosis time from 40+ minutes to seconds by correlating 1.12M+ requests with 87% confidence.",
        "category": "architecture",
        "related_project_slug": "opsight",
        "related_company_slug": None,
    },
    {
        "question": "What are Girish's major competitive achievements and academic background?",
        "answer": "Girish is pursuing B.Tech in Computer Science at NITK Surathkal (GPA 7.70). He secured All India Rank 1883 in JEE Mains 2023 out of over 1 million candidates, and All India Rank 2616 in JEE Advanced 2023 among top aspirants nationwide.",
        "category": "general",
        "related_project_slug": None,
        "related_company_slug": None,
    },
    {
        "question": "What tech stack was used for BidBlitz auction platform?",
        "answer": "BidBlitz is built with Node.js, Express.js, bcrypt, JWT authentication, and PostgreSQL for relational schema management. It enables sub-200ms bid updates, supports 1,000+ concurrent simulated requests, and reduces average query retrieval time by 35%.",
        "category": "architecture",
        "related_project_slug": "bidblitz",
        "related_company_slug": None,
    },
    {
        "question": "What does OS-Visualizer simulate?",
        "answer": "OS-Visualizer is an interactive realtime Operating Systems simulator built with Python, HTML, CSS, and JavaScript. It visualizes CPU scheduling, process synchronization, deadlock prevention/handling, memory management, disk scheduling, and system calls.",
        "category": "architecture",
        "related_project_slug": "os-visualizer",
        "related_company_slug": None,
    },
    {
        "question": "What leadership and extracurricular activities is Girish involved in?",
        "answer": "Girish served as Co-Convener of the Yoga Club at NITK (Feb 2024 – Feb 2026), overseeing event planning and engagement for 150+ active members. He is also Event Planner & Publicity Coordinator for SPICMACAY (March 2024 – Present), promoting awareness of India's rich cultural heritage.",
        "category": "general",
        "related_project_slug": None,
        "related_company_slug": None,
    },
    {
        "question": "What contact details and professional links are available for Girish Sharma?",
        "answer": "Girish Sharma can be reached via email at sharmagirish0a26z@gmail.com, phone at +91-8949758239, GitHub at https://github.com/Girish1101, and LinkedIn at Girish Sharma. He is currently based at NITK Surathkal, Karnataka.",
        "category": "general",
        "related_project_slug": None,
        "related_company_slug": None,
    }
]

SEED_TRADEOFFS = [
    {
        "topic": "Service Virtualization: WireMock Stubs vs Live System Testing",
        "context_slug": "tech-mahindra",
        "decision": "Built a WireMock-based service-virtualization layer of 43 stubs calibrated from 1.5M+ real production log events instead of running load tests directly against live systems.",
        "alternatives_considered": ["Direct Live Environment Testing", "Mock Server Hardcoded Data"],
        "rationale": "WireMock stubs enabled zero-risk CI automation and load testing up to 400 requests/sec without risking outage or data corruption on production environments (achieving a 94.6% pass rate across 160k+ checks).",
        "tradeoffs_accepted": "Requires calibrating stub behaviors periodically against updated production log events."
    },
    {
        "topic": "Log Observability: LangGraph Multi-Agent RCA vs Static Rule Correlation",
        "context_slug": "opsight",
        "decision": "Engineered a LangGraph multi-agent RCA pipeline paired with a Neo4j knowledge graph for log anomaly diagnosis.",
        "alternatives_considered": ["Static Regex Log Parsers", "Single-prompt LLM Summarization"],
        "rationale": "Multi-agent graph correlation reduced root-cause diagnosis time from 40+ minutes to seconds across 1.12M+ requests with 87% confidence.",
        "tradeoffs_accepted": "Slightly higher compute cost for LLM agent steps compensated by drastic reduction in downtime and manual developer triage."
    },
    {
        "topic": "Facial Feature Vector Search: L2-Normalized Indexing vs Pixel Comparison",
        "context_slug": "traceid",
        "decision": "Used MTCNN for facial landmarking and 512-dim FaceNet embeddings indexed with L2 normalization in Neon PostgreSQL.",
        "alternatives_considered": ["Raw Pixel Correlation", "Unnormalized Euclidean Distance"],
        "rationale": "L2-normalized feature vector indexing allowed fast inner product distance calculations, dropping query retrieval latency under 120ms with >96% accuracy.",
        "tradeoffs_accepted": "Requires running MTCNN feature extraction pass on images before database vector insertion."
    }
]

async def seed():
    print(f"Connecting to database at {DATABASE_URL}...")
    conn = await asyncpg.connect(DATABASE_URL)
    try:
        print("Ensuring tables and HNSW / TSVector extensions exist...")
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        schema_path = os.path.join(base_dir, "docs", "database", "postgres_schema.sql")
        with open(schema_path, "r") as f:
            schema_sql = f.read()
        await conn.execute(schema_sql)
        print("PostgreSQL schema initialized successfully.")

        # Clean existing tables for fresh seed
        print("Cleaning existing portfolio records...")
        await conn.execute("DELETE FROM system_tradeoffs;")
        await conn.execute("DELETE FROM faqs;")
        await conn.execute("DELETE FROM experiences;")
        await conn.execute("DELETE FROM projects;")
        await conn.execute("DELETE FROM skills;")

        # 1. Seed Skills
        print("Seeding Skills...")
        for name, category, proficiency in SEED_SKILLS:
            await conn.execute(
                """
                INSERT INTO skills (name, category, proficiency_level)
                VALUES ($1, $2, $3)
                ON CONFLICT (name) DO UPDATE SET category = EXCLUDED.category, proficiency_level = EXCLUDED.proficiency_level
                """,
                name, category, proficiency
            )

        # 2. Seed Projects with Direct Vector Embeddings
        print("Seeding Projects with Direct Vector Embeddings...")
        for proj in SEED_PROJECTS:
            text_to_embed = f"{proj['title']} - {proj['tagline']}. Problem: {proj['problem_statement']}. Solution: {proj['solution_overview']}"
            embedding = get_embedding(text_to_embed)
            vec_str = f"[{','.join(str(x) for x in embedding)}]"

            await conn.execute(
                """
                INSERT INTO projects (slug, title, tagline, problem_statement, solution_overview, architecture_metadata, impact_metrics, github_url, live_demo_url, is_featured, display_order, embedding)
                VALUES ($1, $2, $3, $4, $5, $6, $7, $8, $9, $10, $11, CAST($12 AS vector))
                """,
                proj["slug"], proj["title"], proj["tagline"], proj["problem_statement"],
                proj["solution_overview"], json.dumps(proj["architecture_metadata"]),
                json.dumps(proj["impact_metrics"]), proj["github_url"], proj["live_demo_url"],
                proj["is_featured"], proj["display_order"], vec_str
            )

        # 3. Seed Experiences with Direct Vector Embeddings
        print("Seeding Experiences with Direct Vector Embeddings...")
        for exp in SEED_EXPERIENCES:
            text_to_embed = f"{exp['role']} at {exp['company']}. Summary: {exp['summary']} Achievements: {' '.join(exp['achievements'])}"
            embedding = get_embedding(text_to_embed)
            vec_str = f"[{','.join(str(x) for x in embedding)}]"

            await conn.execute(
                """
                INSERT INTO experiences (company, role, location, employment_type, start_date, end_date, summary, achievements, embedding)
                VALUES ($1, $2, $3, $4, $5, $6, $7, $8, CAST($9 AS vector))
                """,
                exp["company"], exp["role"], exp["location"], exp["employment_type"],
                exp["start_date"], exp["end_date"], exp["summary"], exp["achievements"], vec_str
            )

        # 4. Seed Relational FAQs with Direct Vector Embeddings
        print("Seeding Relational FAQs with Direct Vector Embeddings...")
        for faq in SEED_FAQS:
            text_to_embed = f"Question: {faq['question']} Answer: {faq['answer']}"
            embedding = get_embedding(text_to_embed)
            vec_str = f"[{','.join(str(x) for x in embedding)}]"

            await conn.execute(
                """
                INSERT INTO faqs (question, answer, category, related_project_slug, related_company_slug, embedding)
                VALUES ($1, $2, $3, $4, $5, CAST($6 AS vector))
                """,
                faq["question"], faq["answer"], faq["category"],
                faq["related_project_slug"], faq["related_company_slug"], vec_str
            )

        # 5. Seed System Tradeoffs
        print("Seeding System Tradeoffs...")
        for t in SEED_TRADEOFFS:
            await conn.execute(
                """
                INSERT INTO system_tradeoffs (topic, context_slug, decision, alternatives_considered, rationale, tradeoffs_accepted)
                VALUES ($1, $2, $3, $4, $5, $6)
                """,
                t["topic"], t["context_slug"], t["decision"], t["alternatives_considered"],
                t["rationale"], t["tradeoffs_accepted"]
            )

        print("Database Seeding Completed Successfully! All primary entities (Projects, Experiences, FAQs) vectorized.")

    finally:
        await conn.close()

if __name__ == "__main__":
    if is_production_db(DATABASE_URL) and "--confirm-prod" not in sys.argv:
        print("\n" + "="*80)
        print("CRITICAL WARNING: DETECTED PRODUCTION CLOUD DATABASE")
        print(f"Connection URL: {DATABASE_URL}")
        print("Execution aborted to protect production data.")
        print("To override and seed production, run: python scripts/seed_data.py --confirm-prod")
        print("="*80 + "\n")
        sys.exit(1)

    asyncio.run(seed())
