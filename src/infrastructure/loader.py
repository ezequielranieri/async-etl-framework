from sqlalchemy import text
from sqlalchemy.ext.asyncio import create_async_engine

from src.application.interfaces import Loader
from src.domain.models import ProcessedProduct


class SQLLoader(Loader[ProcessedProduct]):
    def __init__(self, connection_str: str) -> None:
        self.engine = create_async_engine(connection_str)

    async def load(self, data: ProcessedProduct) -> None:
        async with self.engine.begin() as conn:
            await conn.execute(
                text(
                    "INSERT INTO products (id, name, price) "
                    "VALUES (:id, :name, :price)"
                ),
                {"id": data.id, "name": data.name, "price": data.price},
            )
