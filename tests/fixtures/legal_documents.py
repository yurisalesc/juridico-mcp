from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class LegalSample:
    """Caso jurídico rotulado para testes unitários e de integração."""

    name: str
    expected_type: str
    expected_urgent: bool
    text: str


LEGAL_SAMPLES: dict[str, LegalSample] = {
    "mpu_classica": LegalSample(
        name="Medida Protetiva — Ameaça grave e invasão de domicílio",
        expected_type="medida_protetiva",
        expected_urgent=True,
        text=(
            "EXCELENTÍSSIMO SENHOR JUIZ DE DIREITO DO JUIZADO DE VIOLÊNCIA DOMÉSTICA.\n"
            "Maria da Silva informa que sofreu ameaças de morte proferidas por seu ex-companheiro "
            "na noite de ontem, conforme Boletim de Ocorrência nº 2026/1042, relatando invasão à "
            "residência. Requer com urgência medidas protetivas da Lei 11.340/2006: afastamento "
            "do lar e proibição de aproximação mínima de 300 metros."
        ),
    ),
    "mpu_psicologica_patrimonial": LegalSample(
        name="Medida Protetiva — Violência psicológica e patrimonial (caso limítrofe)",
        expected_type="medida_protetiva",
        expected_urgent=True,
        text=(
            "A requerente comparece à Delegacia da Mulher relatando que seu cônjuge retém seus "
            "documentos pessoais e cartões bancários, monitora seu celular diariamente e a proíbe "
            "de trabalhar, causando intenso abalo psicológico. Pleiteia medidas protetivas de "
            "urgência com fulcro no art. 7º, II e IV, e art. 24 da Lei Maria da Penha para "
            "restituição imediata de bens e suspensão de contato."
        ),
    ),
    "peticao_inicial_completa": LegalSample(
        name="Petição Inicial — Indenizatória completa (CPC art. 319)",
        expected_type="peticao_inicial",
        expected_urgent=False,
        text=(
            "AO JUÍZO DA 4ª VARA CÍVEL DA COMARCA DE NATAL/RN.\n"
            "JOÃO PEREIRA, brasileiro, solteiro, CPF 000.111.222-33, propõe AÇÃO DE OBRIGAÇÃO "
            "DE FAZER C/C INDENIZAÇÃO POR DANOS MORAIS em face de CONSTRUTORA ALFA LTDA.\n"
            "DOS FATOS: O autor adquiriu imóvel com entrega prevista para janeiro de 2025, porém "
            "há atraso injustificado superior a 12 meses.\n"
            "DOS PEDIDOS: Requer a citação da ré, entrega imediata das chaves e condenação em "
            "danos morais de R$ 20.000,00. Dá-se à causa o valor de R$ 250.000,00."
        ),
    ),
    "peticao_inicial_incompleta": LegalSample(
        name="Petição Inicial — Liminar de saúde sem valor da causa",
        expected_type="peticao_inicial",
        expected_urgent=True,
        text=(
            "EXCELENTÍSSIMO JUIZ CÍVEL. Venho por meio desta propor ação judicial contra a "
            "operadora de plano de saúde X porque negou minha cirurgia cardíaca marcada para "
            "amanhã. Peço liminar urgente para autorizar o procedimento e condenação por danos "
            "morais. Segue laudo médico anexo."
        ),
    ),
    "sentenca_parcial_com_omissao": LegalSample(
        name="Sentença — Parcialmente procedente com omissão quanto a danos morais",
        expected_type="sentenca",
        expected_urgent=False,
        text=(
            "SENTENÇA. Vistos etc. Trata-se de ação de cobrança cumulada com danos morais. "
            "FUNDAMENTAÇÃO: Restou comprovado nos autos o inadimplemento contratual da ré no "
            "valor de R$ 15.000,00. DISPOSITIVO: Ante o exposto, JULGO PROCEDENTE EM PARTE o "
            "pedido para condenar a ré ao pagamento de R$ 15.000,00 corrigidos. Custas rateadas "
            "e honorários de 10%. Publique-se. Registre-se. Intimem-se. "
            "(Observação: o dispositivo não analisou o pedido expresso de danos morais)."
        ),
    ),
    "fora_de_escopo_administrativo": LegalSample(
        name="Memorando interno administrativo (fallback esperado)",
        expected_type="desconhecido",
        expected_urgent=False,
        text=(
            "MEMORANDO INTERNO Nº 14/2026. Comunicamos a todos os colaboradores que a manutenção "
            "preventiva do ar-condicionado do 3º andar ocorrerá nesta sexta-feira das 14h às 17h. "
            "Solicitamos que os equipamentos eletrônicos sejam cobertos antes do horário."
        ),
    ),
    "ocr_corrompido": LegalSample(
        name="Texto corrompido por OCR (baixa legibilidade)",
        expected_type="desconhecido",
        expected_urgent=False,
        text=(
            "P@g 1/?? ### PROC 080xxxx... [ILEGÍVEL] ... c0nf0rme fls. 99 ... "
            "assinad0 digit@lmente ... texto truncado sem contexto fático ou pedidos."
        ),
    ),
}
