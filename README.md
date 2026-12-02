# dragonite-dispatch
**A production-oriented Retrieval-Augmented Generation (RAG) platform for intelligent document search and question answering.**

DragoniteDispatch is a full-stack AI application that enables users to upload documents, index their contents, and ask natural-language questions. It uses hybrid retrieval, semantic reranking, and large language models (LLMs) to generate context-aware answers supported by citations to the original documents.

The project focuses on building a reliable, measurable, and scalable RAG system, covering document ingestion, retrieval optimization, LLM orchestration, evaluation, and production infrastructure.

> **Project Status:** COMPLETE — Phase 1: Backend Foundation
> **Project Status:** In development Phase 2: Document Ingestion

## Features

### Document Management
- Upload and manage PDF, TXT, and Markdown documents.
- Extract, clean, and normalize document content.
- Split documents into semantically useful chunks.
- Generate and store vector embeddings.
- Track document processing status.
- Maintain document metadata and source references.

### Retrieval-Augmented Generation
- Semantic search using vector embeddings.
- Keyword search using PostgreSQL full-text search.
- Hybrid retrieval using Reciprocal Rank Fusion (RRF).
- Cross-encoder reranking to improve retrieval relevance.
- Context-aware answer generation using LLMs.
- Source citations linking generated answers to retrieved documents.
- Conversational context management.

### Multi-User Support
- User authentication and authorization.
- User-specific document collections.
- Data isolation between users.
- Secure document access and retrieval.

### Evaluation and Observability
- Retrieval evaluation using Recall@K, Precision@K, and MRR.
- Answer quality evaluation, including groundedness and citation accuracy.
- LLM token usage and cost tracking.
- API latency and throughput monitoring.
- Structured logging and distributed tracing.
- Reproducible evaluation datasets and benchmarks.

### Production Infrastructure
- Asynchronous document ingestion.
- Background processing with Celery and Redis.
- Containerized services using Docker.
- Database migrations using Alembic.
- Automated testing and CI/CD.
- Retry mechanisms, failure handling, and rate limiting.

## Technology Stack

| Layer | Technologies |
|---|---|
| Frontend | Next.js, TypeScript |
| Backend | Python, FastAPI, Pydantic |
| Database | PostgreSQL, pgvector |
| ORM / Migrations | SQLAlchemy, Alembic |
| Object Storage | S3-compatible storage |
| Embeddings | OpenAI Embeddings API |
| LLM | OpenAI API, with provider abstraction |
| Retrieval | Vector Search, Full-Text Search, RRF |
| Reranking | Cross-Encoder Models |
| Background Tasks | Celery, Redis |
| Observability | OpenTelemetry, Prometheus |
| Testing | pytest |
| Infrastructure | Docker, Docker Compose |
| CI/CD | GitHub Actions |

## System Architecture

```mermaid
flowchart TD
    A["Next.js Frontend"] --> B["FastAPI Backend"]

    B --> C["Document Ingestion"]
    B --> D["RAG Query Engine"]
    B --> E["Authentication & Authorization"]

    C --> F["Background Worker"]
    F --> G["Document Parsing"]
    G --> H["Chunking"]
    H --> I["Embedding Model"]
    I --> J[("PostgreSQL + pgvector")]

    C --> K[("Object Storage")]

    D --> L["Hybrid Retrieval"]
    J --> L
    L --> M["Reranking"]
    M --> N["Context Assembly"]
    N --> O["LLM"]
    O --> P["Answer + Citations"]

    B --> Q["Observability"]
```

## RAG Pipeline

### 1. Document Ingestion

Documents are processed through the following stages:

1. **Upload:** Validate file size, type, and ownership.
2. **Storage:** Persist the original file in object storage.
3. **Extraction:** Extract text and document metadata.
4. **Chunking:** Divide content into manageable, overlapping segments.
5. **Embedding:** Convert text chunks into dense vector representations.
6. **Indexing:** Store embeddings and metadata in PostgreSQL with pgvector.

Ingestion runs asynchronously to prevent long-running operations from blocking API requests.

### 2. Query Processing

When a user submits a question:

1. Validate the user's identity and document access permissions.
2. Generate an embedding for the query.
3. Retrieve candidate chunks using vector similarity and keyword search.
4. Combine retrieval results using Reciprocal Rank Fusion.
5. Rerank candidate passages using a cross-encoder.
6. Assemble the most relevant passages into a context window.
7. Generate an answer using the configured LLM.
8. Return the answer alongside citations to the source documents.

The system is designed to avoid unsupported answers when retrieved evidence is insufficient.

## Project Structure

```text
dragonite-dispatch/
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── core/
│   │   ├── db/
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── services/
│   │   │   ├── ingestion/
│   │   │   ├── retrieval/
│   │   │   ├── generation/
│   │   │   └── evaluation/
│   │   ├── workers/
│   │   └── main.py
│   ├── alembic/
│   ├── tests/
│   └── pyproject.toml
├── frontend/
├── infrastructure/
│   └── docker-compose.yml
├── evaluation/
│   ├── datasets/
│   └── benchmarks/
├── .github/
│   └── workflows/
└── README.md
```

*This structure represents the planned architecture and will evolve during implementation.*

## API Design

Planned REST API endpoints:

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/v1/health` | Application health check |
| POST | `/api/v1/documents` | Upload a document |
| GET | `/api/v1/documents` | List accessible documents |
| GET | `/api/v1/documents/{id}` | Retrieve document metadata |
| DELETE | `/api/v1/documents/{id}` | Delete a document |
| POST | `/api/v1/chat` | Submit a RAG question |
| GET | `/api/v1/conversations` | Retrieve conversations |
| GET | `/api/v1/conversations/{id}` | Retrieve conversation history |

Endpoints are subject to refinement during implementation.

## Evaluation Strategy

DragoniteDispatch will use reproducible benchmarks to measure retrieval effectiveness, answer quality, and system performance.

### Retrieval Metrics

| Metric | Purpose |
|---|---|
| Recall@K | Measures whether relevant evidence appears in the top K results |
| Precision@K | Measures the relevance of retrieved passages |
| MRR | Measures how highly the first relevant result is ranked |
| nDCG@K | Evaluates ranking quality with graded relevance |

### Generation Metrics

- **Groundedness:** Whether generated claims are supported by retrieved context.
- **Answer correctness:** Whether responses accurately address the question.
- **Citation accuracy:** Whether citations reference evidence supporting the answer.
- **Abstention accuracy:** Whether the model appropriately declines to answer when evidence is insufficient.

### Operational Metrics

- P50 and P95 retrieval latency.
- P50 and P95 end-to-end response latency.
- Request throughput and error rates.
- Token consumption and estimated cost per request.
- Document ingestion duration and failure rate.

Evaluation results will be published after implementation and testing. No benchmark results are claimed at this stage.

## Development Roadmap

### Phase 1 — Backend Foundation
- [ ] Initialize FastAPI project.
- [ ] Configure PostgreSQL and pgvector.
- [ ] Set up Docker Compose.
- [ ] Implement SQLAlchemy database integration.
- [ ] Configure Alembic migrations.
- [ ] Implement health-check endpoint.
- [ ] Add initial automated tests.

### Phase 2 — Document Ingestion
- [ ] Implement document upload API.
- [ ] Integrate object storage.
- [ ] Implement PDF, TXT, and Markdown parsing.
- [ ] Build configurable text chunking.
- [ ] Integrate embedding generation.
- [ ] Persist chunks and embeddings.
- [ ] Implement asynchronous processing and ingestion status tracking.

### Phase 3 — RAG Engine
- [ ] Implement vector similarity search.
- [ ] Implement PostgreSQL full-text search.
- [ ] Implement hybrid retrieval with RRF.
- [ ] Integrate cross-encoder reranking.
- [ ] Implement configurable LLM integration.
- [ ] Generate source-grounded answers.
- [ ] Return document citations.
- [ ] Implement conversation history.

### Phase 4 — Frontend
- [ ] Build document management interface.
- [ ] Implement document upload workflow.
- [ ] Display ingestion status.
- [ ] Build conversational chat interface.
- [ ] Display citations and source excerpts.

### Phase 5 — Production Hardening
- [ ] Implement authentication and authorization.
- [ ] Enforce user-level data isolation.
- [ ] Implement rate limiting.
- [ ] Add background task retries and failure recovery.
- [ ] Integrate logging and observability.
- [ ] Configure CI/CD pipelines.
- [ ] Add integration and end-to-end tests.

### Phase 6 — Evaluation and Optimization
- [ ] Create a labelled retrieval evaluation dataset.
- [ ] Establish semantic-search and generation baselines.
- [ ] Benchmark hybrid retrieval against vector-only retrieval.
- [ ] Measure reranking improvements.
- [ ] Evaluate groundedness and citation accuracy.
- [ ] Optimize latency and token consumption.
- [ ] Publish reproducible benchmark results.

## Engineering Principles

**Modularity:** Separate document ingestion, retrieval, generation, and evaluation into independently testable components.

**Reproducibility:** Use version-controlled configuration, database migrations, automated tests, and reproducible evaluation datasets.

**Security:** Enforce document ownership and authorization throughout ingestion, storage, retrieval, and deletion.

**Observability:** Instrument critical application operations to identify latency bottlenecks, system failures, and unexpected LLM behavior.

**Measurable Quality:** Evaluate changes to retrieval and generation using consistent datasets rather than relying solely on manual testing.

**Provider Flexibility:** Abstract embedding and LLM integrations to support future experimentation with alternative providers and local models.

## Getting Started

Local development setup instructions will be added when Phase 1 is implemented.

The initial development environment will use Python, Docker Compose, PostgreSQL, and FastAPI.

## License

License to be determined.
