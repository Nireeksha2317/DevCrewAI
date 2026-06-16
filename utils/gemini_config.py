"""Gemini API configuration and lightweight client wrapper.

This module centralizes loading the Gemini API key from environment
variables and provides a small client wrapper around the
`google-generativeai` package so callers can request text generations
in a consistent way. It deliberately keeps networking and error
handling localized so higher-level code can remain focused on domain
logic.
"""

import os
from dotenv import load_dotenv

load_dotenv()


class GeminiConfig:
    """Simple container for Gemini configuration loaded from env or Streamlit secrets.

    Environment variables used:
    - `GEMINI_API_KEY`: required API key for Gemini
    - `GEMINI_PROJECT_ID`: optional Google Cloud project id
    
    Supports both local .env files and Streamlit Cloud secrets.
    """

    def __init__(self):
        # Try Streamlit secrets first (for cloud deployment)
        try:
            import streamlit as st
            if hasattr(st, "secrets"):
                self.api_key = st.secrets.get("GEMINI_API_KEY")
                self.project_id = st.secrets.get("GEMINI_PROJECT_ID", "")
                if self.api_key:
                    return
        except Exception:
            pass

        # Fall back to environment variables / .env file
        self.api_key = os.getenv("GEMINI_API_KEY")
        self.project_id = os.getenv("GEMINI_PROJECT_ID", "")

    def is_configured(self) -> bool:
        """Return True when the Gemini API key is available."""
        return bool(self.api_key)


class GeminiClient:
    """Wrapper around the `google-generativeai` package.

    Usage:
        cfg = GeminiConfig()
        client = GeminiClient(api_key=cfg.api_key)
        text = client.generate_text(prompt, model="gemini-2.5-flash")

    This wrapper performs minimal normalization of the SDK response and
    re-raises exceptions for the caller to handle.
    """

    def __init__(self, api_key: str | None = None, project_id: str | None = None):
        try:
            import google.generativeai as genai  # type: ignore
        except Exception as e:  # pragma: no cover - environment specific
            raise ImportError(
                "google-generativeai package is required. Install with `pip install google-generativeai`."
            ) from e

        self._genai = genai
        self.api_key = api_key or os.getenv("GEMINI_API_KEY")
        self.project_id = project_id or os.getenv("GEMINI_PROJECT_ID", "")

        if not self.api_key:
            raise ValueError("GEMINI_API_KEY is not set in environment or was not provided to GeminiClient.")

        try:
            config_kwargs = {"api_key": self.api_key}
            if self.project_id:
                config_kwargs["project_id"] = self.project_id
            self._genai.configure(**config_kwargs)
        except Exception:
            pass

    def generate_text(
        self,
        prompt: str,
        model: str = "gemini-2.5-flash",
        temperature: float = 0.2,
        max_output_tokens: int = 1024,
    ) -> str:
        """Generate text from Gemini using the supported SDK flow."""
        if not prompt or not prompt.strip():
            raise ValueError("Prompt must be a non-empty string.")

        contents = [{"parts": [{"text": prompt}]}]
        model_obj = None

        if hasattr(self._genai, "GenerativeModel"):
            try:
                model_obj = self._genai.GenerativeModel(model)
            except Exception:
                model_obj = None

        if model_obj is None and hasattr(self._genai, "get_model"):
            try:
                self._genai.get_model(model)
                model_obj = self._genai.GenerativeModel(model)
            except Exception:
                model_obj = None

        if model_obj is None or not hasattr(model_obj, "generate_content"):
            sdk_attrs = [a for a in dir(self._genai) if not a.startswith("__")]
            raise RuntimeError(
                "Unable to initialize Gemini generative model. "
                f"Available SDK attributes: {', '.join(sdk_attrs[:30])}"
            )

        generation_config = None
        if hasattr(self._genai, "GenerationConfig"):
            try:
                generation_config = self._genai.GenerationConfig(
                    temperature=temperature,
                    max_output_tokens=max_output_tokens,
                )
            except Exception:
                generation_config = {"temperature": temperature, "max_output_tokens": max_output_tokens}
        else:
            generation_config = {"temperature": temperature, "max_output_tokens": max_output_tokens}

        try:
            response = model_obj.generate_content(
                contents,
                generation_config=generation_config,
            )
        except Exception as exc:
            error_message = str(exc)
            if "Quota exceeded" in error_message or exc.__class__.__name__ == "ResourceExhausted":
                raise RuntimeError(
                    f"Gemini quota exceeded. Please check your plan, billing, or retry after some time. Original error: {error_message}"
                ) from exc
            raise RuntimeError(f"Gemini text generation failed: {error_message}") from exc

        return self._extract_text(response).strip()

    def generate(self, prompt: str, model: str = "gemini-2.5-flash", temperature: float = 0.2, max_output_tokens: int = 1024) -> str:
        """Compatibility alias for older helper usage."""
        return self.generate_text(prompt, model=model, temperature=temperature, max_output_tokens=max_output_tokens)

    def _extract_text(self, response_obj) -> str:
        if response_obj is None:
            return ""

        if isinstance(response_obj, dict):
            return self._extract_text_from_dict(response_obj)

        if hasattr(response_obj, "to_dict"):
            try:
                return self._extract_text(response_obj.to_dict())
            except Exception:
                pass

        if hasattr(response_obj, "candidates"):
            return self._extract_text(getattr(response_obj, "candidates"))

        if hasattr(response_obj, "content"):
            return self._extract_text(getattr(response_obj, "content"))

        if hasattr(response_obj, "parts"):
            return self._extract_text(getattr(response_obj, "parts"))

        if hasattr(response_obj, "text"):
            return self._to_string(getattr(response_obj, "text"))

        if hasattr(response_obj, "output"):
            return self._to_string(getattr(response_obj, "output"))

        if isinstance(response_obj, (list, tuple)):
            for item in response_obj:
                text = self._extract_text(item)
                if text:
                    return text
            return ""

        return self._to_string(response_obj)

    def _extract_text_from_dict(self, data: dict) -> str:
        if not data:
            return ""

        # Prioritize the most common response structures.
        if "candidates" in data:
            return self._extract_text(data["candidates"])
        if "outputs" in data:
            return self._extract_text(data["outputs"])
        if "content" in data:
            return self._extract_text(data["content"])
        if "parts" in data:
            return self._extract_text(data["parts"])
        if "text" in data:
            return self._to_string(data["text"])
        if "output" in data:
            return self._to_string(data["output"])

        for value in data.values():
            text = self._extract_text(value)
            if text:
                return text

        return ""

    def _to_string(self, value) -> str:
        if value is None:
            return ""
        if isinstance(value, str):
            return value
        try:
            return str(value)
        except Exception:
            return ""
