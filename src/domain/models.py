from typing import Any

from pydantic import BaseModel, ConfigDict


class RawPayload(BaseModel):
    """Raw data model from external API."""

    model_config = ConfigDict(frozen=True)

    data: dict[str, Any]


class ProcessedProduct(BaseModel):
    """Cleaned business data model."""

    model_config = ConfigDict(frozen=True)

    id: int
    name: str
    price: float
