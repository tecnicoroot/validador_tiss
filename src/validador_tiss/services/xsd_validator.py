from pathlib import Path

from lxml import etree

from validador_tiss.domain.models import ValidationError, ValidationResult


class XSDValidatorService:
    def __init__(self, schema_dir: Path):
        self.schema_dir = schema_dir
        self._schema_cache: dict[str, etree.XMLSchema] = {}

    def _get_schema(self, version: str) -> etree.XMLSchema:
        """Carrega e armazena em cache o XSD principal resolvendo as dependências."""
        if version not in self._schema_cache:
            # Ponto de entrada principal apontando para a estrutura física dos schemas
            entry_point = (
                self.schema_dir / "tiss" / version / f"tissV{version.replace('.', '_')}"
                ".xsd"
            )

            if not entry_point.exists():
                raise FileNotFoundError(f"Schema XSD não encontrado em: {entry_point}")

            schema_doc = etree.parse(str(entry_point))
            self._schema_cache[version] = etree.XMLSchema(schema_doc)

        return self._schema_cache[version]

    def validate(self, xml_path: Path, version: str = "4.02.00") -> ValidationResult:
        """Valida o arquivo XML informado contra o XSD da versão TISS especificada."""
        schema = self._get_schema(version)

        try:
            parser = etree.XMLParser(no_network=True)
            doc = etree.parse(str(xml_path), parser)
        except etree.XMLSyntaxError as err:
            # Trata XML malformatado antes da validação XSD
            return ValidationResult(
                xml_path=xml_path,
                is_valid=False,
                errors=[
                    ValidationError(
                        line=err.lineno,
                        column=err.offset,
                        message=f"Erro de sintaxe XML: {err.msg}",
                    )
                ],
                schema_version=version,
            )

        is_valid = schema.validate(doc)
        errors = []

        if not is_valid:
            for log in schema.error_log:
                errors.append(
                    ValidationError(
                        line=log.line,
                        column=log.column,
                        message=log.message,
                        domain=log.domain_name,
                    )
                )

        return ValidationResult(
            xml_path=xml_path,
            is_valid=is_valid,
            errors=errors,
            schema_version=version,
        )
