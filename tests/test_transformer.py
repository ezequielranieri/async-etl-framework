import pytest
from unittest.mock import AsyncMock, patch
from src.domain.models import RawPayload, ProcessedProduct
from src.infrastructure.transformer import PolarsTransformer

@pytest.mark.asyncio
async def test_transformer_success() -> None:
    transformer = PolarsTransformer()
    raw = RawPayload(data={"id": 1, "name": "test", "price": 10.0})
    result = await transformer.transform(raw)
    assert isinstance(result, ProcessedProduct)
    assert result.name == "test"

@pytest.mark.asyncio
async def test_transformer_failure() -> None:
    transformer = PolarsTransformer()
    # Invalid data
    raw = RawPayload(data={"invalid": "data"})
    with pytest.raises(Exception):
        await transformer.transform(raw)
