# ETL Framework

A robust, production-ready ETL framework built with clean architecture principles, designed for asynchronous data processing and high-performance transformations.

## About Me

Hi, I'm Ezequiel Ranieri. I am a self-taught developer driven by a passion for building clean, efficient, and maintainable software. Everything I know has been acquired through dedicated study of books, technical documentation, and constant hands-on practice.

I am at the beginning of my professional career, and this project represents the engineering baselines I have set for myself. I focus on high-quality standards and strive to write code that is not only functional but also scalable and easy to read.

## Technical Overview

This framework is built with a focus on modularity and performance:

- **Clean Architecture:** Separation of concerns between domain, application, and infrastructure layers.
- **Async Concurrency:** Built on `asyncio` for non-blocking I/O operations, utilizing `asyncio.Semaphore` for rate-limiting.
- **Efficient Transformations:** Leverages `polars` for fast, vector-based data processing.
- **Database Operations:** Uses `SQLAlchemy 2.0` with asynchronous support for efficient bulk inserts.
- **Logging:** Structured logging implemented via `structlog` for better observability.
- **Quality Assurance:** Automated linting with `ruff` and strict type checking with `mypy`.
- **Infrastructure:** Docker-ready with multi-stage builds and automated testing pipelines via GitHub Actions.

## Getting Started

To set up the development environment, ensure you have Python 3.11+ installed.

### Installation
```bash
pip install .
```

### Development Commands
- **Linting:** `ruff check src/`
- **Type Checking:** `mypy src/`
- **Running Tests:** `pytest tests/`

## Contact
- **Email:** [ez.ranieri@gmail.com](mailto:ez.ranieri@gmail.com)
- **GitHub:** [https://github.com/ezequielranieri](https://github.com/ezequielranieri)
