"""Base agent abstractions for the DevCrew AI workflow."""

from abc import ABC, abstractmethod

from utils.gemini_config import GeminiClient, GeminiConfig
from utils.helpers import save_text_to_file


class BaseAgent(ABC):
    """Abstract base class for all Gemini-backed agents."""

    MODEL = "gemini-2.5-flash"

    def __init__(self, client=None):
        cfg = GeminiConfig()
        self.client = client or GeminiClient(api_key=cfg.api_key)

    def _generate(self, prompt: str, temperature: float = 0.2, max_output_tokens: int = 1400) -> str:
        """Generate text from Gemini and normalize the output."""
        result = self.client.generate_text(
            prompt=prompt,
            model=self.MODEL,
            temperature=temperature,
            max_output_tokens=max_output_tokens,
        )
        return result.strip()

    def save_output(self, content: str, destination: str) -> str:
        """Write generated content to a file path and return the path."""
        save_text_to_file(destination, content)
        return destination

    @abstractmethod
    def execute(self, *args, **kwargs) -> str:
        raise NotImplementedError
