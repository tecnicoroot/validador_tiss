#### Passo Configuração projeto
##### No Windows, configuração do uv
Foi necessário:
- Instalar com o comando python -m pip install uv
- Colocar o uv no path do sistema

##### Criar pasta e acessar
```mkdir pasta```
```cd pasta```

##### Criando o projeto
```uv init --package .```
```
meu-projeto📦
            ├──📜.gitignore
            ├──📜.python-version
            ├──📜README.md
            ├──📜pyproject.toml
            ├──📂src/
                    ├──📜meu_projeto/
                    └──📜__init__.py
```

##### Criando um ambiente virtual
```uv sync```

##### Instalar nossas ferramentas de desenvolvimento
```uv add --dev ruff mypy pytest pytest-cov pre-commit```

##### Configurar o pyproject.toml
Exemplo:
```
[project]
name = "meu-projeto"
version = "0.1.0"
description = "Meu projeto Python"
readme = "README.md"
requires-python = ">=3.13"
dependencies = []

[dependency-groups]
dev = [
    "mypy>=1.0",
    "pre-commit>=4.0",
    "pytest>=8.0",
    "pytest-cov>=5.0",
    "ruff>=0.0",
]

[tool.ruff]
line-length = 88
target-version = "py313"

[tool.ruff.lint]
select = [
    "E",
    "F",
    "I",
    "B",
    "UP",
    "SIM",
]

[tool.ruff.format]
quote-style = "double"

[tool.pytest.ini_options]
testpaths = ["tests"]

[tool.mypy]
python_version = "3.13"
strict = true
``` 

##### Testar o Ruff
Crie um arquivo:
```
src/meu_projeto/main.py
```

Com:
```
def hello(name: str) -> str:
    return f"Hello, {name}!"
```
Agora execute:
```
uv run ruff check .
```
Se estiver tudo certo:
```
All checks passed!
```
Depois:
```
uv run ruff format .
```
##### Testar o mypy

Execute:
```
uv run mypy src
```
Se não houver problemas:
```
Success: no issues found
```
Agora temos uma coisa importante funcionando:
```
Código
  │
  ├── Ruff → estilo / problemas
  │
  └── mypy → tipos
```
##### Criar os testes

Crie:
```
📂tests/
      └──📜 unit/
          └──📜 test_main.py
```
Coloque:
```
from meu_projeto.main import hello


def test_hello():
    assert hello("David") == "Hello, David!"
```
A estrutura passa a ser:
```
meu-projeto/
│
├──📂 src/
│   └──📂 meu_projeto/
│       ├──📜 __init__.py
│       └──📜 main.py
│
├──📂 tests/
│   └──📂 unit/
│       └──📜 test_main.py
│
├──📜 .gitignore
├──📜 .python-version
├──📜 README.md
├──📜 pyproject.toml
└──📜 uv.lock
```
Execute:
```
uv run pytest
```
Esperamos:
```
1 passed
```
##### Configurar o Git

Inicialize:
```
git init
```
Configure seu usuário, caso ainda não tenha feito isso:
```
git config --global user.name "Seu Nome"
git config --global user.email "seu@email.com"
```
Veja:
```
git status
```
Agora faça o primeiro commit:
```
git add .
git commit -m "chore: initial project setup"
```
##### Configurar o pre-commit

Agora vamos fazer o Git verificar automaticamente nosso código.

Crie:
```
.pre-commit-config.yaml
```
Com:
```
repos:
  - repo: https://github.com/astral-sh/ruff-pre-commit
    rev: v0.12.0
    hooks:
      - id: ruff-check
        args: [--fix]
      - id: ruff-format
```
Depois:
```
uv run pre-commit install
```
Teste:
```
uv run pre-commit run --all-files
```
Agora, quando fizer:
```
git commit
```
o pre-commit poderá verificar o código antes de permitir o commit.

##### Após algumas conversas e validações de arquivos enviados