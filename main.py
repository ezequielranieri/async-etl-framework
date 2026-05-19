import asyncio
import structlog
from src.application.pipeline import AsyncETLPipeline
from src.infrastructure.extractor import APIExtractor
from src.infrastructure.loader import SQLLoader
from src.infrastructure.transformer import PolarsTransformer

# Configure structlog for JSON production logs
structlog.configure(
    processors=[
        structlog.processors.JSONRenderer()
    ]
)

async def main() -> None:
    extractor = APIExtractor("https://api.example.com/data")
    transformer = PolarsTransformer()
    loader = SQLLoader("postgresql+asyncpg://user:pass@localhost/db")

    pipeline = AsyncETLPipeline(extractor, transformer, loader)
    await pipeline.run()

if __name__ == "__main__":
    asyncio.run(main())
