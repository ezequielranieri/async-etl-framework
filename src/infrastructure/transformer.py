import polars as pl

from src.application.interfaces import Transformer
from src.domain.exceptions import TransformationError
from src.domain.models import ProcessedProduct, RawPayload


class PolarsTransformer(Transformer[RawPayload, ProcessedProduct]):
    async def transform(self, data: RawPayload) -> ProcessedProduct:
        try:
            df = pl.DataFrame([data.data])
            # Simulación de transformación
            transformed = df.select(
                pl.col("id").cast(pl.Int64),
                pl.col("name").cast(pl.String),
                pl.col("price").cast(pl.Float64),
            )
            return ProcessedProduct(**transformed.to_dicts()[0])
        except Exception as e:
            raise TransformationError(f"Transformation failed: {e}") from e
