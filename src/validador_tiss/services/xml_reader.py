import xml.etree.ElementTree as ET
from pathlib import Path

from validador_tiss.domain.models import XMLDocument


class XMLReadError(Exception):
    """Exceção lançada quando ocorre erro na leitura do XML."""

    pass


class XMLReader:
    def read(self, path: Path) -> XMLDocument:
        if not path.exists():
            raise XMLReadError(f"Arquivo não encontrado: {path}")

        try:
            # 1. Lê o conteúdo como bytes brutos
            raw_bytes = path.read_bytes()
        except Exception as e:
            raise XMLReadError(f"Erro na leitura do arquivo: {e}") from e

        try:
            # 2. O ElementTree detecta o encoding diretamente da declaração
            # <?xml encoding="..."?>
            root = ET.fromstring(raw_bytes)
        except ET.ParseError as e:
            raise XMLReadError(f"Erro de sintaxe XML: {e}") from e

        # 3. Decodifica para string usando a declaração do XML ou fallback para
        # UTF-8 / ISO-8859-1
        try:
            # Detecta declarações como encoding="ISO-8859-1" no início do arquivo
            content = raw_bytes.decode("utf-8")
        except UnicodeDecodeError:
            content = raw_bytes.decode("iso-8859-1")

        return XMLDocument(path=path, content=content, root=root)
