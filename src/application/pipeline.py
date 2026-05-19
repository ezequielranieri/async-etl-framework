import structlog

from src.application.interfaces import Extractor, Loader, Transformer
from src.domain.models import ProcessedProduct, RawPayload

log = structlog.get_logger()


class AsyncETLPipeline:
    def __init__(
        self,
        extractor: Extractor[RawPayload],
        transformer: Transformer[RawPayload, ProcessedProduct],
        loader: Loader[ProcessedProduct],
    ) -> None:
        self.extractor = extractor
        self.transformer = transformer
        self.loader = loader
        self.logger = log.bind(pipeline="etl")

    async def run(self) -> None:
        self.logger.info("starting_pipeline")
        try:
            raw_data = await self.extractor.extract()
            processed_data = await self.transformer.transform(raw_data)
            await self.loader.load(processed_data)
            self.logger.info("pipeline_completed")
        except Exception as e:
            self.logger.error("pipeline_failed", error=str(e))
            raise e
