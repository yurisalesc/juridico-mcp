from __future__ import annotations

from pathlib import Path
from typing import Literal

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Configurações centralizadas carregadas e validadas a partir do .env."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    ollama_base_url: str = Field(default="http://localhost:11434")
    ollama_model: str = Field(default="qwen2.5:1.5b")
    ollama_temperature: float = Field(default=0.0, ge=0.0, le=1.0)

    confidence_threshold: float = Field(default=0.7, ge=0.0, le=1.0)
    max_review_attempts: int = Field(default=2, ge=1, le=5)
    pipeline_version: str = Field(default="v1")

    max_concurrent_llm_calls: int = Field(default=2, ge=1, le=32)
    queue_workers: int = Field(default=2, ge=1, le=16)
    cache_ttl_seconds: int = Field(default=3600, ge=1)

    mcp_transport: Literal["stdio", "streamable-http"] = Field(default="stdio")
    audit_db_path: Path = Field(default=Path("logs/audit.db"))
    log_level: str = Field(default="INFO")
