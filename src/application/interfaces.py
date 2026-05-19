from abc import ABC, abstractmethod
from typing import Generic, TypeVar

T_Input = TypeVar("T_Input")
T_Output = TypeVar("T_Output")


class Extractor(ABC, Generic[T_Input]):
    @abstractmethod
    async def extract(self) -> T_Input:
        ...


class Transformer(ABC, Generic[T_Input, T_Output]):
    @abstractmethod
    async def transform(self, data: T_Input) -> T_Output:
        ...


class Loader(ABC, Generic[T_Output]):
    @abstractmethod
    async def load(self, data: T_Output) -> None:
        ...
