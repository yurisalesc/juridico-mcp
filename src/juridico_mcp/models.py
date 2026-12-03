from __future__ import annotations

import hashlib
import re
from dataclasses import dataclass, field
from datetime import UTC, datetime
from enum import StrEnum
from typing import Literal, Protocol
from uuid import uuid4


# mover para errors.py
class InvalidDocumentError(ValueError):
    """Lançada quando o documento submetido não atende aos requisitos mínimos."""


# mover para enums.py
class DocumentType(StrEnum):
    """Tipos de peças jurídicas suportadas pelas pipelines."""

    MEDIDA_PROTETIVA = "medida_protetiva"
    PETICAO_INICIAL = "peticao_inicial"
    SENTENCA = "sentenca"
    DESCONHECIDO = "desconhecido"


JobStatus = Literal["queued", "processing", "completed", "failed"]


@dataclass(frozen=True, slots=True)
class LegalDocument:
    """Documento jurídico validado e identificável por hash criptográfico."""

    content: str
    user_id: str = "anonymous"

    def __post_init__(self) -> None:
        if len(self.content.strip()) < 20:
            raise InvalidDocumentError(
                "O documento jurídico deve conter ao menos 20 caracteres úteis."
            )

    @property
    def normalized_sha256(self) -> str:
        """Hash SHA-256 sobre texto normalizado para cache exato e auditoria segura."""
        normalized = re.sub(r"\s+", " ", self.content.strip())
        return hashlib.sha256(normalized.encode("utf-8")).hexdigest()


@dataclass(frozen=True, slots=True)
class ClassificationResult:
    """Resultado estruturado da etapa de triagem jurídica."""

    document_type: DocumentType
    confidence: float
    urgent: bool
    rationale: str

    def resolve_route(self, threshold: float) -> DocumentType:
        """Direciona para fallback caso a confiança fique abaixo do limiar."""
        return (
            self.document_type
            if self.confidence >= threshold
            else DocumentType.DESCONHECIDO
        )


@dataclass(frozen=True, slots=True)
class ReviewResult:
    """Avaliação estruturada produzida pelo nó revisor do LangGraph."""

    approved: bool
    feedback: str


@dataclass(frozen=True, slots=True)
class ProcessingResult:
    """Saída consolidada de uma execução do grafo jurídico."""

    trace_id: str
    classification: ClassificationResult
    route_taken: DocumentType
    generated_document: str
    attempts: int
    approved_by_reviewer: bool
    latency_ms: float
    cache_hit: bool = False


@dataclass(slots=True)
class JobRecord:
    """Estado de um trabalho enfileirado para processamento assíncrono."""

    job_id: str
    trace_id: str
    user_id: str
    priority: str
    status: JobStatus = "queued"
    created_at_utc: str = field(
        default_factory=lambda: datetime.now(tz=UTC).isoformat(),
    )
    finished_at_utc: str | None = None
    result: ProcessingResult | None = None
    error: str | None = None


@dataclass(frozen=True, slots=True)
class AuditRecord:
    """Trilha imutável de auditoria para compliance jurídico."""

    trace_id: str
    user_id: str
    timestamp_utc: str
    document_sha256: str
    document_length: int
    detected_type: str | None
    confidence: float | None
    route_taken: str | None
    attemps: int
    approved: bool | None
    cache_hit: bool
    latency_ms: float
    status: Literal["success", "error"]
    error_message: str | None = None
    event_id: str = field(default_factory=lambda: str(uuid4()))

    @classmethod
    def now_iso(cls) -> str:
        """Retorna timestamp UTC atual em ISO-8601."""
        return datetime.now(tz=UTC).isoformat()


# mover para protocols.py
class ClassifierProtocol(Protocol):
    """Contrato assíncrono para classificação jurídica."""

    async def aclassify(self, document: LegalDocument) -> ClassificationResult:
        """Classifica o documento jurídico de forma assíncrona."""
        ...


class PipelineProtocol(Protocol):
    """Contrato assíncrono para geração de documentos especializados."""

    @property
    def document_type(self) -> DocumentType:
        """Categoria atendida por esta pipeline."""
        ...

    async def agenerate(
        self,
        document: LegalDocument,
        classification: ClassificationResult,
        revision_feedback: str = "",
    ) -> str:
        """Gera a minuta ou o relatório jurídico."""
        ...


class ReviewerProtocol(Protocol):
    """Contrato assíncrono para revisão jurídica de minutas."""

    async def areview(
        self,
        route: DocumentType,
        draft: str,
        source_document: LegalDocument,
    ) -> ReviewResult:
        """Valida aderência jurídica e factual do rascunho."""
        ...
