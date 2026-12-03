from __future__ import annotations

import pytest

from juridico_mcp.config import Settings
from juridico_mcp.models import (
    ClassificationResult,
    DocumentType,
    InvalidDocumentError,
    LegalDocument,
)
from tests.fixtures.legal_documents import LEGAL_SAMPLES


def test_documento_curto_demais_e_rejeitado() -> None:
    with pytest.raises(InvalidDocumentError):
        LegalDocument(content="texto curto")


def test_sha256_normaliza_espacos_e_quebras_de_linha() -> None:
    doc_a = LegalDocument(
        content="EXCELENTÍSSIMO   JUIZ DE DIREITO.\n\nRequer medida protetiva."
    )
    doc_b = LegalDocument(
        content="  EXCELENTÍSSIMO JUIZ DE DIREITO. Requer medida protetiva. "
    )

    assert doc_a.normalized_sha256 == doc_b.normalized_sha256
    assert len(doc_a.normalized_sha256) == 64


def test_resolve_route_aplica_fallback_abaixo_do_limiar() -> None:
    baixa_confianca = ClassificationResult(
        document_type=DocumentType.MEDIDA_PROTETIVA,
        confidence=0.69,
        urgent=True,
        rationale="Texto ambíguo.",
    )
    alta_confianca = ClassificationResult(
        document_type=DocumentType.MEDIDA_PROTETIVA,
        confidence=0.70,
        urgent=True,
        rationale="Indícios claros.",
    )

    assert baixa_confianca.resolve_route(threshold=0.7) == DocumentType.DESCONHECIDO
    assert alta_confianca.resolve_route(threshold=0.7) == DocumentType.MEDIDA_PROTETIVA


def test_settings_carrega_defaults_validos() -> None:
    cfg = Settings(_env_file=None)  # type: ignore[call-arg]
    assert cfg.confidence_threshold == 0.7
    assert cfg.max_concurrent_llm_calls >= 1
    assert (
        LegalDocument(content=LEGAL_SAMPLES["mpu_classica"].text).user_id == "anonymous"
    )
