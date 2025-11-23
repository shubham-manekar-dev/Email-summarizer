# app/providers/base.py
from abc import ABC, abstractmethod
from typing import Tuple


class BaseSummarizerClient(ABC):
    """
    Abstract base for summarizer clients.
    """

    @abstractmethod
    async def summarize(
        self,
        prompt: str,
        max_tokens: int,
    ) -> Tuple[str, int, str, int]:
        """
        Returns:
            summary_text: str
            used_tokens: int
            model_name: str
            latency_ms: int
        """
        raise NotImplementedError
