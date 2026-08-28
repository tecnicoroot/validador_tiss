from pathlib import Path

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
