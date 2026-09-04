"""
Canonical In-Memory Portfolio Data for Girish Sharma.
Derived directly from resume & cover letter under personal_details/.
Used as seed data and instant fallback data when PostgreSQL is offline or unseeded.
"""

PORTFOLIO_SKILLS = [
    # Languages
    {"name": "Python", "category": "Programming Language", "proficiency_level": "Expert"},
    {"name": "JavaScript", "category": "Programming Language", "proficiency_level": "Expert"},
    {"name": "TypeScript", "category": "Programming Language", "proficiency_level": "Advanced"},
    {"name": "C", "category": "Programming Language", "proficiency_level": "Expert"},
    {"name": "C++", "category": "Programming Language", "proficiency_level": "Expert"},
    {"name": "HTML5 / CSS3", "category": "Web Frontend", "proficiency_level": "Expert"},
    {"name": "SQL", "category": "Programming Language", "proficiency_level": "Expert"},
    
    # Frameworks & Technologies
    {"name": "Next.js & React.js", "category": "Web Frontend", "proficiency_level": "Expert"},
    {"name": "Node.js & Express.js", "category": "Backend Framework", "proficiency_level": "Expert"},
    {"name": "Flask", "category": "Backend Framework", "proficiency_level": "Advanced"},
    {"name": "FastAPI", "category": "Backend Framework", "proficiency_level": "Expert"},
    {"name": "Tailwind CSS", "category": "Web Frontend", "proficiency_level": "Advanced"},
    {"name": "REST APIs & JWT", "category": "API & Security", "proficiency_level": "Expert"},
    {"name": "FaceNet & MTCNN", "category": "Computer Vision & Deep Learning", "proficiency_level": "Advanced"},
    {"name": "OpenCV", "category": "Computer Vision", "proficiency_level": "Advanced"},
    {"name": "LangGraph", "category": "Multi-Agent Systems & AI Orchestration", "proficiency_level": "Expert"},
    {"name": "Apache Kafka", "category": "Event Streaming", "proficiency_level": "Advanced"},
    {"name": "OpenSearch", "category": "Search & Analytics", "proficiency_level": "Advanced"},
    {"name": "Neo4j", "category": "Graph Database", "proficiency_level": "Advanced"},
    {"name": "Docker", "category": "Containerization & DevOps", "proficiency_level": "Advanced"},
    
    # Databases & Developer Tools
    {"name": "PostgreSQL & MySQL", "category": "Database Systems", "proficiency_level": "Expert"},
    {"name": "MongoDB & Mongoose", "category": "Database Systems", "proficiency_level": "Advanced"},
    {"name": "Pinecone (Vector DB)", "category": "Vector Database", "proficiency_level": "Advanced"},
    {"name": "Cloudinary", "category": "Cloud Media Management", "proficiency_level": "Intermediate"},
    {"name": "WireMock & K6", "category": "Service Virtualization & Load Testing", "proficiency_level": "Advanced"},
    {"name": "Git & GitHub", "category": "Developer Tools & Version Control", "proficiency_level": "Expert"},
    {"name": "Postman & VS Code", "category": "Developer Tools", "proficiency_level": "Expert"},
    {"name": "Jupyter Lab & Poetry", "category": "Developer Tools & Data Science", "proficiency_level": "Advanced"},
    
    # Coursework & Soft Skills
    {"name": "Data Structures & Algorithms", "category": "Relevant Coursework", "proficiency_level": "Expert"},
    {"name": "Operating Systems & Computer Architecture", "category": "Relevant Coursework", "proficiency_level": "Expert"},
    {"name": "DBMS & Object Oriented Programming", "category": "Relevant Coursework", "proficiency_level": "Expert"},
    {"name": "Discrete Mathematics & Digital Systems Design", "category": "Relevant Coursework", "proficiency_level": "Advanced"},
    {"name": "Linear Algebra & Probability Theory", "category": "Relevant Coursework", "proficiency_level": "Advanced"},
    {"name": "Problem Solving & Adaptability", "category": "Soft Skills", "proficiency_level": "Expert"},
    {"name": "Teamwork & Project Management", "category": "Soft Skills", "proficiency_level": "Expert"},
]

PORTFOLIO_PROJECTS = [
    {
        "id": "11111111-1111-1111-1111-111111111111",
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
        "id": "77777777-7777-7777-7777-777777777777",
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
        "id": "22222222-2222-2222-2222-222222222222",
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
        "id": "33333333-3333-3333-3333-333333333333",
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

PORTFOLIO_EXPERIENCES = [
    {
        "id": "44444444-4444-4444-4444-444444444444",
        "company": "Tech Mahindra",
        "role": "Artificial Intelligence (AI) Intern",
        "location": "Bangalore / Remote",
        "employment_type": "Internship",
        "start_date": "2026-05-01",
        "end_date": "2026-07-31",
        "summary": "Architected an end-to-end AI-driven observability platform using FastAPI and Kafka, automating log parsing, real-time anomaly detection, and incident remediation across distributed systems.",
        "achievements": [
            "Architected an end-to-end AI-driven observability platform using FastAPI and Kafka, automating log parsing, real-time anomaly detection, and incident remediation across distributed systems.",
            "Engineered an autonomous Root-Cause Analysis (RCA) engine with LangGraph multi-agent orchestration and a Neo4j knowledge graph, slashing MTTR from 40+ minutes to seconds across 1.12M+ requests (87% confidence).",
            "Developed a self-monitoring telemetry framework with 14 real-time health detectors and secure data masking-demasking modules to monitor LLM gateways, vector indices, and relational databases.",
            "Built a WireMock service-virtualization suite of 43 calibrated stubs from 1.5M+ production logs, achieving zero-risk CI pipeline testing under loads of 400 requests/sec with a 94.6% pass rate across 160k+ checks."
        ]
    }
]

PORTFOLIO_FAQS = [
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

PORTFOLIO_TRADEOFFS = [
    {
        "id": "55555555-5555-5555-5555-555555555555",
        "topic": "Service Virtualization: WireMock Stubs vs Live System Testing",
        "context_slug": "tech-mahindra",
        "decision": "Built a WireMock-based service-virtualization layer of 43 stubs calibrated from 1.5M+ real production log events instead of running load tests directly against live systems.",
        "alternatives_considered": ["Direct Live Environment Testing", "Mock Server Hardcoded Data"],
        "rationale": "WireMock stubs enabled zero-risk CI automation and load testing up to 400 requests/sec without risking outage or data corruption on production environments (achieving a 94.6% pass rate across 160k+ checks).",
        "tradeoffs_accepted": "Requires calibrating stub behaviors periodically against updated production log events."
    },
    {
        "id": "66666666-6666-6666-6666-666666666666",
        "topic": "Log Observability: LangGraph Multi-Agent RCA vs Static Rule Correlation",
        "context_slug": "opsight",
        "decision": "Engineered a LangGraph multi-agent RCA pipeline paired with a Neo4j knowledge graph for log anomaly diagnosis.",
        "alternatives_considered": ["Static Regex Log Parsers", "Single-prompt LLM Summarization"],
        "rationale": "Multi-agent graph correlation reduced root-cause diagnosis time from 40+ minutes to seconds across 1.12M+ requests with 87% confidence.",
        "tradeoffs_accepted": "Slightly higher compute cost for LLM agent steps compensated by drastic reduction in downtime and manual developer triage."
    },
    {
        "id": "77777777-8888-9999-0000-111122223333",
        "topic": "Facial Feature Vector Search: L2-Normalized Indexing vs Pixel Comparison",
        "context_slug": "traceid",
        "decision": "Used MTCNN for facial landmarking and 512-dim FaceNet embeddings indexed with L2 normalization in Neon PostgreSQL.",
        "alternatives_considered": ["Raw Pixel Correlation", "Unnormalized Euclidean Distance"],
        "rationale": "L2-normalized feature vector indexing allowed fast inner product distance calculations, dropping query retrieval latency under 120ms with >96% accuracy.",
        "tradeoffs_accepted": "Requires running MTCNN feature extraction pass on images before database vector insertion."
    }
]


