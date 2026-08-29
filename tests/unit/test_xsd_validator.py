from pathlib import Path

import pytest

from validador_tiss.services.xsd_validator import XSDValidatorService


def test_xsd_validation_structure(tmp_path: Path):
    # Diretório raiz onde os schemas estão no projeto
    schema_dir = Path("schemas")
    validator = XSDValidatorService(schema_dir=schema_dir)

    # XML TISS sintético básico para teste
    sample_xml = tmp_path / "teste_tiss.xml"
    sample_xml.write_text(
        """<?xml version="1.0" encoding="ISO-8859-1"?>
<ans:mensagemTISS xmlns:ans="http://www.ans.gov.br/padroes/tiss/schemas">
</ans:mensagemTISS>""",
        encoding="iso-8859-1",
    )

    result = validator.validate(sample_xml, version="4.02.00")

    # Deve falhar na validação XSD por faltar a estrutura mínima de cabeçalho
    assert result.is_valid is False
    assert result.has_errors is True
    assert result.errors[0].line is not None


def test_validate_invalid_tiss_xml_returns_errors(tmp_path: Path) -> None:
    # 1. ARRANGE (Preparação)
    # Garante o caminho relativo correto para a pasta de schemas do projeto
    schema_dir = Path("schemas")
    validator = XSDValidatorService(schema_dir=schema_dir)

    # Cria um arquivo XML TISS temporário propositalmente inválido
    # Exemplo: falta a tag obrigatória <cabecalho> no corpo do <mensagemTISS>
    invalid_xml_content = """<?xml version="1.0" encoding="ISO-8859-1"?>
<ans:mensagemTISS xmlns:ans="http://www.ans.gov.br/padroes/tiss/schemas">
    <ans:tagInvalida>Conteudo</ans:tagInvalida>
</ans:mensagemTISS>"""

    xml_file = tmp_path / "tiss_invalido.xml"
    xml_file.write_text(invalid_xml_content, encoding="iso-8859-1")

    # 2. ACT (Ação)
    result = validator.validate(xml_file, version="4.02.00")

    # 3. ASSERT (Verificação)
    assert result.is_valid is False
    assert result.has_errors is True
    assert len(result.errors) > 0

    # Verifica os atributos do primeiro erro capturado pelo lxml
    first_error = result.errors[0]
    assert first_error.line is not None
    assert first_error.line > 0
    assert first_error.message != ""


def test_validate_malformed_xml_returns_syntax_error(tmp_path: Path) -> None:
    # 1. ARRANGE
    schema_dir = Path("schemas")
    validator = XSDValidatorService(schema_dir=schema_dir)

    # XML com erro de sintaxe: tag de abertura <mensagemTISS> sem fechamento correto
    malformed_xml_content = """<?xml version="1.0" encoding="ISO-8859-1"?>
<ans:mensagemTISS xmlns:ans="http://www.ans.gov.br/padroes/tiss/schemas">
    <ans:cabecalho>
        <ans:identificacaoTransacao>
            <ans:tipoTransacao>ENVIO_LOTE_GUIAS</ans:tipoTransacao>
    </ans:cabecalho>
<!-- Faltando fechar a tag mensagemTISS -->
"""

    xml_file = tmp_path / "xml_malformado.xml"
    xml_file.write_text(malformed_xml_content, encoding="iso-8859-1")

    # 2. ACT
    result = validator.validate(xml_file, version="4.02.00")

    # 3. ASSERT
    assert result.is_valid is False
    assert result.has_errors is True
    assert len(result.errors) == 1

    error = result.errors[0]
    assert error.line is not None
    assert "Erro de sintaxe XML" in error.message


def test_validate_with_invalid_schema_version_raises_error(tmp_path: Path) -> None:
    validator = XSDValidatorService(schema_dir=tmp_path)
    xml_file = tmp_path / "teste.xml"
    xml_file.write_text("<root/>", encoding="utf-8")

    # Ajuste para a exceção real capturada (ex: FileNotFoundError ou ValueError)
    with pytest.raises(FileNotFoundError, match="Schema XSD não encontrado"):
        validator.validate(xml_file, version="9.99.99")
