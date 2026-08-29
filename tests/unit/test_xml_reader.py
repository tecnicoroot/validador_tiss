from pathlib import Path
from unittest.mock import patch

import pytest

from validador_tiss.services.xml_reader import (
    XMLReader,
    XMLReadError,
)


def test_read_valid_xml(tmp_path: Path) -> None:
    xml_file = tmp_path / "teste.xml"

    xml_file.write_text(
        "<root><item>Valor</item></root>",
        encoding="utf-8",
    )

    document = XMLReader().read(xml_file)

    assert document.path == xml_file
    assert document.root.tag == "root"
    assert document.content == "<root><item>Valor</item></root>"


def test_read_invalid_xml(tmp_path: Path) -> None:
    xml_file = tmp_path / "invalido.xml"

    xml_file.write_text(
        "<root><item>Valor</root>",
        encoding="utf-8",
    )

    with pytest.raises(XMLReadError):
        XMLReader().read(xml_file)


@pytest.mark.parametrize(
    "encoding, content_str",
    [
        (
            "iso-8859-1",
            '<?xml version="1.0" encoding="ISO-8859-1"?>'
            '<ans:mensagemTISS xmlns:ans="http://www.ans.gov.br/padroes/tiss/schemas">'
            "<ans:texto>Ação e Notificação</ans:texto></ans:mensagemTISS>",
        ),
        (
            "utf-8",
            '<?xml version="1.0" encoding="UTF-8"?>'
            '<ans:mensagemTISS xmlns:ans="http://www.ans.gov.br/padroes/tiss/schemas">'
            "<ans:texto>Ação e Notificação</ans:texto></ans:mensagemTISS>",
        ),
    ],
)
def test_read_xml_with_different_encodings(
    tmp_path: Path, encoding: str, content_str: str
) -> None:
    # 1. ARRANGE
    reader = XMLReader()
    file_path = tmp_path / f"test_{encoding}.xml"

    # Escreve o arquivo no disco com a codificação específica
    file_path.write_bytes(content_str.encode(encoding))

    # 2. ACT
    doc = reader.read(file_path)

    # 3. ASSERT
    assert doc.path == file_path
    assert doc.root is not None
    # Garante que caracteres acentuados foram lidos corretamente
    assert "Ação e Notificação" in doc.content


def test_read_non_existent_file_raises_error(tmp_path: Path) -> None:
    # ARRANGE
    reader = XMLReader()
    fake_path = tmp_path / "arquivo_inexistente.xml"

    # ACT & ASSERT
    with pytest.raises(XMLReadError, match="Arquivo não encontrado"):
        reader.read(fake_path)


def test_read_invalid_xml_syntax_raises_error(tmp_path: Path) -> None:
    # ARRANGE
    reader = XMLReader()
    invalid_file = tmp_path / "invalido.xml"
    invalid_file.write_text("<root><tag_sem_fechamento></root>", encoding="utf-8")

    # ACT & ASSERT
    with pytest.raises(XMLReadError, match="Erro de sintaxe XML"):
        reader.read(invalid_file)


def test_read_xml_unexpected_exception_raises_xml_read_error(tmp_path: Path) -> None:
    # 1. ARRANGE
    reader = XMLReader()
    file_path = tmp_path / "teste.xml"
    file_path.write_text("<root/>", encoding="utf-8")

    # Força o método `read_bytes` a lançar uma exceção genérica simulando um erro
    # de I/O
    #   de baixo nível
    # 2. ACT & 3. ASSERT (Combina os context managers no mesmo 'with')
    with (
        patch.object(Path, "read_bytes", side_effect=OSError("Falha de I/O no disco")),
        pytest.raises(XMLReadError, match="Erro na leitura do arquivo"),
    ):
        reader.read(file_path)
