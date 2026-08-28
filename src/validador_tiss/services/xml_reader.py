from pathlib import Path

import flet as ft

from validador_tiss.services.xml_reader import (
    XMLDocument,
    XMLReader,
    XMLReadError,
)


def main(page: ft.Page) -> None:
    page.title = "Validador TISS"
    page.padding = 20

    selected_files: list[Path] = []
    documents: dict[Path, XMLDocument] = {}

    reader = XMLReader()

    xml_viewer = ft.TextField(
        multiline=True,
        read_only=True,
        expand=True,
        text_style=ft.TextStyle(
            font_family="Consolas",
            size=13,
        ),
    )

    file_list = ft.ListView(
        expand=True,
        spacing=5,
    )

    status = ft.Text(
        value="Nenhum arquivo selecionado",
    )

    def show_document(path: Path) -> None:
        document = documents.get(path)

        if document is None:
            xml_viewer.value = ""
            return

        xml_viewer.value = document.content
        status.value = f"Arquivo: {path.name}"

        page.update()

    def update_file_list() -> None:
        file_list.controls.clear()

        for file in selected_files:
            file_list.controls.append(
                ft.TextButton(
                    content=file.name,
                    on_click=lambda _, path=file: show_document(path),
                )
            )

        status.value = (
            f"{len(selected_files)} arquivo(s) selecionado(s)"
            if selected_files
            else "Nenhum arquivo selecionado"
        )

        page.update()

    async def select_files(_: ft.Event[ft.Button]) -> None:
        files = await ft.FilePicker().pick_files(
            allow_multiple=True,
            allowed_extensions=["xml"],
        )

        if not files:
            return

        selected_files.clear()
        documents.clear()

        for file in files:
            if not file.path:
                continue

            path = Path(file.path)
            selected_files.append(path)

            try:
                documents[path] = reader.read(path)
            except XMLReadError:
                continue

        update_file_list()

    page.add(
        ft.Text(
            value="Validador TISS",
            size=30,
            weight=ft.FontWeight.BOLD,
        ),
        ft.Text(
            value="Validação e visualização de arquivos XML TISS",
            size=16,
        ),
        ft.Divider(),
        ft.Button(
            content="Selecionar arquivos XML",
            on_click=select_files,
        ),
        ft.Row(
            controls=[
                ft.Container(
                    content=ft.Column(
                        controls=[
                            ft.Text(
                                value="Arquivos",
                                size=18,
                                weight=ft.FontWeight.BOLD,
                            ),
                            file_list,
                        ],
                        expand=True,
                    ),
                    width=300,
                    height=400,
                ),
                ft.VerticalDivider(),
                ft.Container(
                    content=ft.Column(
                        controls=[
                            ft.Text(
                                value="XML",
                                size=18,
                                weight=ft.FontWeight.BOLD,
                            ),
                            xml_viewer,
                        ],
                        expand=True,
                    ),
                    expand=True,
                    height=400,
                ),
            ],
            expand=True,
        ),
        status,
    )


if __name__ == "__main__":
    ft.run(main)
