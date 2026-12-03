import asyncio
import logging
from typing import Any

from litellm import acompletion, completion

from backend.app.core.config import settings
from backend.app.core.gpu_inference_service import (
    GPUInferenceError,
    GPUUnavailableError,
    get_gpu_service,
)

logger = logging.getLogger(__name__)


PACK_MODEL_MAP: dict[str, dict[str, str]] = {
    "security_platform": {
        "local": "ollama/qwen2.5-coder:14b",
        "local_alt": "ollama/deepseek-r1:14b",
        "cloud": "groq/deepseek-r1-distill-llama-70b",
    },
    "infrastructure_platform": {
        "local": "ollama/qwen2.5-coder:14b",
        "cloud": "groq/llama-3.3-70b-versatile",
    },
    "ai_platform": {
        "local": "ollama/qwen2.5:14b",
        "embedding": "ollama/bge-m3",
        "cloud": "gemini/gemini-2.0-flash",
    },
    "data_platform": {
        "local": "ollama/qwen2.5-coder:14b",
        "local_alt": "ollama/sqlcoder:15b",
        "cloud": "groq/llama-3.3-70b-versatile",
    },
    "software_engineering_platform": {
        "local": "ollama/qwen2.5-coder:14b",
        "cloud": "groq/deepseek-r1-distill-llama-70b",
    },
    "business_platform": {
        "local": "ollama/qwen2.5:14b",
        "cloud": "gemini/gemini-2.0-flash",
    },
    "knowledge_platform": {
        "local": "ollama/qwen2.5:14b",
        "cloud": "gemini/gemini-2.0-flash",
    },
    "governance_platform": {
        "local": "ollama/deepseek-r1:14b",
        "cloud": "gemini/gemini-2.0-flash",
    },
    "decision_intelligence_platform": {
        "local": "ollama/deepseek-r1:14b",
        "cloud": "groq/deepseek-r1-distill-llama-70b",
    },
    "trading_analyst": {
        "local": "ollama/qwen2.5:14b",
        "cloud": "groq/llama-3.3-70b-versatile",
    },
    "network_engineer": {
        "local": "ollama/qwen2.5-coder:14b",
        "cloud": "groq/llama-3.3-70b-versatile",
    },
    "reverse_engineer": {
        "local": "ollama/qwen2.5-coder:14b",
        "local_alt": "ollama/deepseek-r1:14b",
        "cloud": "groq/deepseek-r1-distill-llama-70b",
    },
    "voice_interaction": {
        "stt_local": "whisper.cpp",
        "tts_local": "piper",
        "stt_cloud": "groq/whisper-large-v3",
    },
    "self_development": {
        "local": "ollama/qwen2.5:14b",
        "cloud": "gemini/gemini-2.0-flash",
    },
    "translator_expert": {
        "local": "ollama/qwen2.5:14b",
        "cloud": "gemini/gemini-2.0-flash",
    },
    "hse_specialist": {
        "local": "ollama/qwen2.5:14b",
        "cloud": "gemini/gemini-2.0-flash",
    },
    "legal_advisor": {
        "local": "ollama/deepseek-r1:14b",
        "cloud": "gemini/gemini-2.0-flash",
    },
    "digital_twin_engine": {
        "local": "ollama/qwen2.5-coder:7b",
        "local_alt": "ollama/llama3.1:8b",
        "cloud": "groq/llama-3.1-8b-instant",
    },
}

DEFAULT_LOCAL_MODELS = {
    "coding": "ollama/qwen2.5-coder:14b",
    "general": "ollama/qwen2.5:14b",
    "reasoning": "ollama/deepseek-r1:14b",
    "embedding": "ollama/bge-m3",
    "fallback": "ollama/qwen2.5:0.5b",
}


def _is_gpu_model(model: str) -> bool:
    if model.startswith("gpu/"):
        return True
    if model == "gpu":
        return True
    return False


def _format_messages(messages: list[dict]) -> str:
    parts = []
    for m in messages:
        role = m.get("role", "user")
        content = m.get("content", "")
        parts.append(f"{role}\n{content}")
    return "\n".join(parts)


def _run_async(coro):
    try:
        asyncio.get_running_loop()
        raise RuntimeError("Cannot run async GPU inference inside a running event loop")
    except RuntimeError:
        return asyncio.run(coro)


class ModelRouter:
    def __init__(self):
        self.default_model = settings.DEFAULT_MODEL
        self.reasoning_model = settings.DEFAULT_REASONING_MODEL
        self.embedding_model = settings.DEFAULT_EMBEDDING_MODEL
        self._pack_model_cache: dict[str, dict[str, str]] = {}

    def get_provider_config(self, model: str) -> dict:
        config: dict[str, Any] = {"model": model}
        if "/" in model:
            provider = model.split("/", 1)[0]
            config["model"] = model
            if provider == "openai":
                config["api_key"] = settings.OPENAI_API_KEY
            elif provider == "anthropic":
                config["api_key"] = settings.ANTHROPIC_API_KEY
            elif provider == "gemini":
                config["api_key"] = (
                    getattr(settings, "GEMINI_API_KEY", "") or settings.GOOGLE_API_KEY
                )
            elif provider == "groq":
                config["api_key"] = settings.GROQ_API_KEY
            elif provider == "openrouter":
                config["api_key"] = settings.OPENROUTER_API_KEY
            elif provider == "ollama":
                config["api_base"] = settings.OLLAMA_BASE_URL
            elif provider == "gpu":
                config.pop("model", None)
            return config
        if model.startswith("gpt"):
            config["model"] = f"openai/{model}"
            config["api_key"] = settings.OPENAI_API_KEY
        elif model.startswith("claude"):
            config["model"] = f"anthropic/{model}"
            config["api_key"] = settings.ANTHROPIC_API_KEY
        elif model.startswith("gemini"):
            config["model"] = f"gemini/{model}"
            config["api_key"] = getattr(settings, "GEMINI_API_KEY", "") or settings.GOOGLE_API_KEY
        elif model.startswith("command"):
            config["model"] = model
        return config

    def get_pack_models(self, pack_id: str) -> dict[str, str]:
        if pack_id in self._pack_model_cache:
            return self._pack_model_cache[pack_id]
        models = PACK_MODEL_MAP.get(pack_id, {})
        self._pack_model_cache[pack_id] = models
        return models

    def get_local_model(self, pack_id: str, task_type: str = "general") -> str:
        models = self.get_pack_models(pack_id)
        if not models:
            return DEFAULT_LOCAL_MODELS.get(task_type, self.default_model)
        if "local" in models:
            return models["local"]
        if task_type == "reasoning" and "local_alt" in models:
            return models["local_alt"]
        return DEFAULT_LOCAL_MODELS.get(task_type, self.default_model)

    def get_cloud_model(self, pack_id: str) -> str | None:
        models = self.get_pack_models(pack_id)
        return models.get("cloud")

    def get_embedding_model(self, pack_id: str) -> str | None:
        models = self.get_pack_models(pack_id)
        return models.get("embedding")

    def get_voice_models(self, pack_id: str) -> dict[str, str]:
        models = self.get_pack_models(pack_id)
        return {
            "stt_local": models.get("stt_local", "whisper.cpp"),
            "tts_local": models.get("tts_local", "piper"),
            "stt_cloud": models.get("stt_cloud", "groq/whisper-large-v3"),
        }

    def route_completion(
        self,
        pack_id: str,
        messages: list[dict],
        prefer_local: bool = True,
        task_type: str = "general",
        temperature: float = 0.7,
        max_tokens: int = 4096,
        stream: bool = False,
        tools: list | None = None,
    ):
        local_model = self.get_local_model(pack_id, task_type)
        cloud_model = self.get_cloud_model(pack_id)

        if prefer_local:
            try:
                return self.complete(
                    messages=messages,
                    model=local_model,
                    temperature=temperature,
                    max_tokens=max_tokens,
                    stream=stream,
                    tools=tools,
                )
            except Exception as e:
                logger.warning(f"Local model {local_model} failed for {pack_id}: {e}; trying cloud")
                if cloud_model:
                    return self.complete(
                        messages=messages,
                        model=cloud_model,
                        temperature=temperature,
                        max_tokens=max_tokens,
                        stream=stream,
                        tools=tools,
                    )
                raise
        else:
            if cloud_model:
                try:
                    return self.complete(
                        messages=messages,
                        model=cloud_model,
                        temperature=temperature,
                        max_tokens=max_tokens,
                        stream=stream,
                        tools=tools,
                    )
                except Exception as e:
                    logger.warning(
                        f"Cloud model {cloud_model} failed for {pack_id}: {e}; trying local"
                    )
                    return self.complete(
                        messages=messages,
                        model=local_model,
                        temperature=temperature,
                        max_tokens=max_tokens,
                        stream=stream,
                        tools=tools,
                    )
            return self.complete(
                messages=messages,
                model=local_model,
                temperature=temperature,
                max_tokens=max_tokens,
                stream=stream,
                tools=tools,
            )

    async def aroute_completion(
        self,
        pack_id: str,
        messages: list[dict],
        prefer_local: bool = True,
        task_type: str = "general",
        temperature: float = 0.7,
        max_tokens: int = 4096,
        stream: bool = False,
        tools: list | None = None,
    ):
        local_model = self.get_local_model(pack_id, task_type)
        cloud_model = self.get_cloud_model(pack_id)

        if prefer_local:
            try:
                return await self.acomplete(
                    messages=messages,
                    model=local_model,
                    temperature=temperature,
                    max_tokens=max_tokens,
                    stream=stream,
                    tools=tools,
                )
            except Exception as e:
                logger.warning(f"Local model {local_model} failed for {pack_id}: {e}; trying cloud")
                if cloud_model:
                    return await self.acomplete(
                        messages=messages,
                        model=cloud_model,
                        temperature=temperature,
                        max_tokens=max_tokens,
                        stream=stream,
                        tools=tools,
                    )
                raise
        else:
            if cloud_model:
                try:
                    return await self.acomplete(
                        messages=messages,
                        model=cloud_model,
                        temperature=temperature,
                        max_tokens=max_tokens,
                        stream=stream,
                        tools=tools,
                    )
                except Exception as e:
                    logger.warning(
                        f"Cloud model {cloud_model} failed for {pack_id}: {e}; trying local"
                    )
                    return await self.acomplete(
                        messages=messages,
                        model=local_model,
                        temperature=temperature,
                        max_tokens=max_tokens,
                        stream=stream,
                        tools=tools,
                    )
            return await self.acomplete(
                messages=messages,
                model=local_model,
                temperature=temperature,
                max_tokens=max_tokens,
                stream=stream,
                tools=tools,
            )

    def _gpu_completion_sync(
        self,
        messages: list[dict],
        temperature: float = 0.7,
        max_tokens: int = 4096,
    ) -> dict[str, Any]:
        service = get_gpu_service()
        if service is None:
            return self._fallback_completion_sync(
                messages, temperature=temperature, max_tokens=max_tokens
            )
        prompt = _format_messages(messages)
        try:
            text = service.generate(prompt, max_tokens=max_tokens, temperature=temperature)
        except GPUInferenceError as exc:
            if not settings.GPU_FALLBACK_ENABLED:
                raise
            logger.warning("GPU inference failed (%s); using %s", exc, settings.FALLBACK_MODEL)
            return self._fallback_completion_sync(
                messages, temperature=temperature, max_tokens=max_tokens
            )
        return {"choices": [{"message": {"content": text}}]}

    async def _gpu_completion_async(
        self,
        messages: list[dict],
        temperature: float = 0.7,
        max_tokens: int = 4096,
    ) -> dict[str, Any]:
        service = get_gpu_service()
        if service is None:
            return await self._fallback_completion_async(
                messages, temperature=temperature, max_tokens=max_tokens
            )
        try:
            text = await service.chat(messages, max_tokens=max_tokens, temperature=temperature)
        except GPUInferenceError as exc:
            if not settings.GPU_FALLBACK_ENABLED:
                raise
            logger.warning("GPU inference failed (%s); using %s", exc, settings.FALLBACK_MODEL)
            return await self._fallback_completion_async(
                messages, temperature=temperature, max_tokens=max_tokens
            )
        return {"choices": [{"message": {"content": text}}]}

    def _fallback_completion_sync(
        self,
        messages: list[dict],
        temperature: float = 0.7,
        max_tokens: int = 4096,
    ) -> dict[str, Any]:
        if not settings.GPU_FALLBACK_ENABLED:
            raise GPUUnavailableError(
                "GPU inference is unavailable and GPU_FALLBACK_ENABLED is disabled"
            )
        logger.warning("GPU inference unavailable; falling back to %s", settings.FALLBACK_MODEL)
        config = self.get_provider_config(settings.FALLBACK_MODEL)
        config.update(
            {
                "messages": messages,
                "temperature": temperature,
                "max_tokens": max_tokens,
                "stream": False,
            }
        )
        return completion(**config)

    async def _fallback_completion_async(
        self,
        messages: list[dict],
        temperature: float = 0.7,
        max_tokens: int = 4096,
    ) -> dict[str, Any]:
        if not settings.GPU_FALLBACK_ENABLED:
            raise GPUUnavailableError(
                "GPU inference is unavailable and GPU_FALLBACK_ENABLED is disabled"
            )
        logger.warning("GPU inference unavailable; falling back to %s", settings.FALLBACK_MODEL)
        config = self.get_provider_config(settings.FALLBACK_MODEL)
        config.update(
            {
                "messages": messages,
                "temperature": temperature,
                "max_tokens": max_tokens,
                "stream": False,
            }
        )
        return await acompletion(**config)

    def complete(
        self,
        messages: list[dict],
        model: str | None = None,
        temperature: float = 0.7,
        max_tokens: int = 4096,
        stream: bool = False,
        tools: list | None = None,
    ):
        model = model or self.default_model
        if _is_gpu_model(model):
            if stream:
                raise RuntimeError("GPU provider does not support streaming in sync complete()")
            return self._gpu_completion_sync(
                messages=messages,
                temperature=temperature,
                max_tokens=max_tokens,
            )
        config = self.get_provider_config(model)
        config.update(
            {
                "messages": messages,
                "temperature": temperature,
                "max_tokens": max_tokens,
                "stream": stream,
            }
        )
        if tools:
            config["tools"] = tools

        try:
            if stream:
                return completion(**config, stream=True)
            return completion(**config)
        except Exception as e:
            logger.error(f"Model completion failed for {model}: {e}")
            raise

    async def acomplete(
        self,
        messages: list[dict],
        model: str | None = None,
        temperature: float = 0.7,
        max_tokens: int = 4096,
        stream: bool = False,
        tools: list | None = None,
    ):
        model = model or self.default_model
        if _is_gpu_model(model):
            if stream:
                raise RuntimeError("GPU provider does not support streaming in acomplete()")
            return await self._gpu_completion_async(
                messages=messages,
                temperature=temperature,
                max_tokens=max_tokens,
            )
        config = self.get_provider_config(model)
        config.update(
            {
                "messages": messages,
                "temperature": temperature,
                "max_tokens": max_tokens,
                "stream": stream,
            }
        )
        if tools:
            config["tools"] = tools

        try:
            if stream:
                return acompletion(**config, stream=True)
            return await acompletion(**config)
        except Exception as e:
            logger.error(f"Model completion failed for {model}: {e}")
            raise


model_router = ModelRouter()
