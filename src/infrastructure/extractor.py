import asyncio

import httpx

from src.application.interfaces import Extractor
from src.domain.exceptions import ExtractionError
from src.domain.models import RawPayload


class APIExtractor(Extractor[RawPayload]):
    def __init__(self, url: str, concurrency: int = 5) -> None:
        self.url = url
        self.semaphore = asyncio.Semaphore(concurrency)

    async def extract(self) -> RawPayload:
        async with self.semaphore:
            for attempt in range(3):
                try:
                    async with httpx.AsyncClient() as client:
                        response = await client.get(self.url, timeout=10.0)
                        response.raise_for_status()
                        return RawPayload(data=response.json())
                except httpx.HTTPError as err:
                    if attempt == 2:
                        raise ExtractionError(
                            "Failed to extract after retries"
                        ) from err
                    await asyncio.sleep(2 ** attempt)
            raise ExtractionError("Unexpected extraction failure")
