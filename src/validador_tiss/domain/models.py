from dataclasses import dataclass, field
from enum import Enum
from pathlib import Path
from xml.etree.ElementTree import Element


@dataclass
class XMLDocument:
    path: Path
    content: str
    root: Element


class ValidationSeverity(Enum):
    ERROR = "ERROR"
    WARNING = "WARNING"


@dataclass(frozen=True)
class ValidationError:
    line: int | None
    column: int | None
    message: str
    element_name: str | None = None
    domain: str | None = None
    severity: ValidationSeverity = ValidationSeverity.ERROR


@dataclass
class ValidationResult:
    xml_path: Path
    is_valid: bool
    errors: list[ValidationError] = field(default_factory=list)
    schema_version: str = "4.02.00"

    @property
    def has_errors(self) -> bool:
        return len(self.errors) > 0
