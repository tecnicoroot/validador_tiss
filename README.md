#### Passo Configuração projeto
##### No Windows, configuração do uv
Foi necessário:
- Instalar com o comando python -m pip install uv
- Colocar o uv no path do sistema

##### Criar pasta e acessar
``mkdir pasta``
``cd pasta``

##### Criando o projeto
``uv init --package .``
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