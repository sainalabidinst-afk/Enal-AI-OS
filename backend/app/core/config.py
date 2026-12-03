from functools import lru_cache

from pydantic import (
    AliasChoices,
    BaseModel,
    Field,
    SecretStr,
    field_validator,
    model_validator,
)
from pydantic_settings import BaseSettings, SettingsConfigDict

from backend.app.core.passwords import is_password_hash
from backend.app.core.platform_version import resolve_version
from backend.app.core.security_model import Permission


class AuthAccountSettings(BaseModel):
    """Environment-configured operator identity and permissions."""

    username: str = ""
    password_hash: SecretStr = SecretStr("")
    roles: list[str] = Field(default_factory=lambda: ["default"])
    permissions: list[str] = Field(default_factory=lambda: ["model:read", "read"])

    @field_validator("permissions")
    @classmethod
    def validate_permissions(cls, permissions: list[str]) -> list[str]:
        for permission in permissions:
            Permission(permission)
        return permissions


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore",
        hide_input_in_errors=True,
    )

    PROJECT_NAME: str = "Enal AI OS"
    # Bound to ECP_VERSION only. A bare VERSION key in .env / the container env
    # must not shadow the resolved value: generic VERSION vars are set by base
    # images and previously pinned the API to 3.0.0 on a 3.1.0-rc1 checkout.
    VERSION: str = Field(
        default_factory=resolve_version,
        validation_alias=AliasChoices("ECP_VERSION"),
    )
    API_V1_STR: str = "/api/v1"

    DATABASE_URL: str = ""
    REDIS_URL: str = "redis://localhost:6379/0"
    QDRANT_URL: str = "http://localhost:6333"
    QDRANT_API_KEY: str = ""

    MINIO_ENDPOINT: str = "localhost:9000"
    MINIO_ACCESS_KEY: str = ""
    MINIO_SECRET_KEY: str = ""
    MINIO_BUCKET: str = "enal"
    MINIO_SECURE: bool = False

    KAFKA_BOOTSTRAP_SERVERS: str = "localhost:9092"

    OPENAI_API_KEY: str = ""
    ANTHROPIC_API_KEY: str = ""
    GOOGLE_API_KEY: str = ""
    GEMINI_API_KEY: str = ""
    GROQ_API_KEY: str = ""
    OPENROUTER_API_KEY: str = ""
    OLLAMA_BASE_URL: str = "http://localhost:11434"

    STT_PROVIDER: str = "whisper"
    STT_MODEL_PATH: str = ""
    STT_API_KEY: str = ""
    STT_LANGUAGE: str = "id"
    STT_WHISPER_HOST: str = "http://localhost:8082"

    TTS_PROVIDER: str = "pyttsx3"
    TTS_VOICE: str = "en"
    TTS_VOICE_NAME: str = ""
    TTS_VOICE_GENDER: str = "female"
    TTS_VOICE_TONE: str = "sexy"
    TTS_VOICE_ATTITUDE: str = "bratty"
    TTS_SPEED: float = 1.0
    TTS_API_KEY: str = ""
    TTS_ELEVENLABS_VOICE_ID: str = ""
    TTS_PITCH: float = 1.25
    TTS_EMPHASIS: float = 1.4
    TTS_PAUSE_SCALE: float = 1.2
    TTS_STYLE_EXAGGERATION: float = 0.85
    TTS_STABILITY: float = 0.35
    TTS_SIMILARITY_BOOST: float = 0.85
    LOCAL_TTS_URL: str = "http://localhost:8083"

    JENNY_VOICE_PROFILE: str = "jenny"
    JENNY_TTS_VOICE_ID: str = "2E0E83F1-1B49-4C73-9D92-A6C6E9A9A9A5"
    JENNY_LANGUAGE: str = "id"

    DEFAULT_MODEL: str = "ollama/qwen2.5:14b"
    DEFAULT_REASONING_MODEL: str = "ollama/deepseek-r1:14b"
    DEFAULT_EMBEDDING_MODEL: str = "ollama/bge-m3"
    DEFAULT_TRADING_SYMBOL: str = "IHSG"
    FALLBACK_MODEL: str = "ollama/qwen2.5:0.5b"
    FALLBACK_REASONING_MODEL: str = "ollama/qwen2.5:0.5b"
    OLLAMA_FALLBACK_ENABLED: bool = True

    GPU_INFERENCE_ENABLED: bool = False
    GPU_MODEL_PATH: str = "E:/Enal-AI-OS/models/qwen2.5-3b"
    GPU_FALLBACK_ENABLED: bool = True

    MAX_TOKENS: int = 4096
    TEMPERATURE: float = 0.7

    SECRET_KEY: str = ""
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 480
    TESTING: bool = False
    AUTH_ACCOUNT: AuthAccountSettings = Field(default_factory=AuthAccountSettings)

    LANGCHAIN_TRACING_V2: bool = False
    LANGCHAIN_API_KEY: str = ""
    LANGCHAIN_PROJECT: str = "enal-ai-os"

    LANGFUSE_SECRET_KEY: str = ""
    LANGFUSE_PUBLIC_KEY: str = ""
    LANGFUSE_HOST: str = "http://localhost:3000"

    LITELLM_MASTER_KEY: str = ""
    DEBUG: bool = False
    ENABLE_BENCHMARK_RUNTIME: bool = True
    LOG_LEVEL: str = "INFO"
    LOG_FORMAT: str = "json"
    LOGGING_PROVIDER: str = "console"

    @model_validator(mode="after")
    def validate_secret_key(self):
        if not self.SECRET_KEY:
            raise ValueError(
                "SECRET_KEY is required. Set it via environment variable or .env file."
            )
        if len(self.SECRET_KEY) < 32 or self.SECRET_KEY in {
            "change-this-in-production",
            "dev-secret-key-change-in-production",
        }:
            raise ValueError("SECRET_KEY must be a unique secret of at least 32 characters.")
        if not self.AUTH_ACCOUNT.username.strip() or not is_password_hash(
            self.AUTH_ACCOUNT.password_hash.get_secret_value()
        ):
            if not self.TESTING or self.AUTH_ACCOUNT.username.strip():
                raise ValueError(
                    "AUTH_ACCOUNT must define a username and a valid scrypt password hash."
                )
            # In testing mode, allow empty account for testing unconfigured scenarios
        return self

    def require_database_url(self) -> str:
        if not self.DATABASE_URL:
            raise ValueError(
                "DATABASE_URL is required. Set it via environment variable or .env file."
            )
        return self.DATABASE_URL


@lru_cache
def get_settings() -> Settings:
    """Cached getter for Settings to enable lazy evaluation."""
    return Settings()


def clear_settings_cache() -> None:
    """Clear the cached settings to force reload from environment."""
    get_settings.cache_clear()


class _SettingsProxy:
    """Lazy proxy for backwards compatibility with `from config import settings`."""

    def __getattr__(self, name: str):
        return getattr(get_settings(), name)

    def __setattr__(self, name: str, value):
        raise AttributeError("Settings are immutable; modify environment variables instead.")

    def __repr__(self):
        return f"_SettingsProxy({get_settings()!r})"


settings = _SettingsProxy()
