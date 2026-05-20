# async-etl-framework

A high-performance, asynchronous ETL (Extract, Transform, Load) framework designed for scalability, maintainability, and clean code architecture.

## About the Author

**Ezequiel Ranieri**  
- Email: [ez.ranieri@gmail.com](mailto:ez.ranieri@gmail.com)  
- GitHub: [https://github.com/ezequielranieri](https://github.com/ezequielranieri)

I am a self-taught developer who has acquired my technical skills through dedicated study of books, videos, extensive technical documentation, and constant, intense hands-on practice. I am at the beginning of my professional career, and this project serves as a showcase of the engineering baselines I have established for myself. My focus is on writing high-quality, scalable code that adheres to industry standards.

## Why this project?

The core motivation behind this framework was to solve the challenges of building a highly scalable, non-blocking data ingestion system. By implementing Clean Architecture principles, I aimed to minimize technical debt while ensuring the system can absorb massive data inputs efficiently without crashing or blocking execution flow.

## Features

- **Strict Type Safety:** Fully annotated codebase with `mypy --strict` compliance.
- **Async Networking:** Resilient extraction using `httpx` with `asyncio.Semaphore` for intelligent rate-limiting and exponential backoff.
- **Vector Transformations:** High-performance data processing powered by `polars` (Rust-based).
- **Efficient Loading:** Asynchronous bulk insertions with `SQLAlchemy 2.0`.
- **Structured Logging:** Observability via JSON logs with `structlog`.
- **Infrastructure Ready:** Docker multi-stage build and `docker-compose` for local environments.
- **Automated QA:** Integrated CI/CD pipeline running `ruff`, `mypy`, and `pytest`.

## Architecture Diagram

```mermaid
graph TD
    subgraph Domain ["Domain Layer"]
        M[Models/Exceptions]
    end
    subgraph Application ["Application Layer"]
        I[Interfaces]
        P[Pipeline Orchestrator]
    end
    subgraph Infrastructure ["Infrastructure Layer"]
        E[Extractor]
        T[Transformer]
        L[Loader]
    end

    E -->|RawPayload| P
    P -->|RawPayload| T
    T -->|ProcessedProduct| P
    P -->|ProcessedProduct| L
    I -.-> E & T & L
    M -.-> P & I
```

## Installation / Usage

### Setup
```bash
# Create and activate virtual environment
python -m venv .venv
source .venv/bin/activate

# Install in editable mode
pip install -e .
```

### Quality Assurance
- **Linting:** `ruff check src/`
- **Type Checking:** `mypy src/`
- **Testing:** `pytest tests/`

### Deployment
```bash
docker-compose up -d
docker build -t async-etl .
```

## Security Considerations

- **Secrets Management:** Environment variables are isolated; integration with `Pydantic Settings` is the recommended path for sensitive configurations.
- **Connection Integrity:** Database sessions are wrapped in async context managers to prevent leaks.
- **API Protection:** Explicit rate-limiting via semaphores ensures the service respects remote API constraints, preventing service blocks.

## Performance Notes

- **Polars vs. Pandas:** Polars was chosen for its Rust-powered memory model and lack of GIL bottlenecks, ensuring significant speed advantages in high-volume transformations.
- **Async I/O:** The use of `httpx.AsyncClient` prevents IO blocking, allowing the system to handle thousands of concurrent requests without resource exhaustion.

## Lessons Learned

Building this framework was a profound learning experience. Managing asynchronous lifecycles in Python required careful attention to detail—specifically, ensuring that database sessions and API connections are cleanly closed. Aligning SQLAlchemy 2.0 async sessions with domain-driven contracts highlighted the importance of abstraction layers. Furthermore, maintaining `--strict` type checking while working independently taught me the immense value of a robust type system in catching bugs before execution.

## Future Roadmap

- **Resource Optimization:** Implement a Dependency Injection container to manage global lifespans for httpx.AsyncClient and SQLAlchemy's async engine pool.*
- **Advanced Transformations:** Expand PolarsTransformer capabilities to include multi-source schema validation and data enrichment joins.*
- **Production Docker Hardening:** Refactor the current deployment flow using multi-stage builds and non-root user execution for enhanced container security.*

