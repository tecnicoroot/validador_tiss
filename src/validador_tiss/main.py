from pathlib import Path

import flet as ft


def main(page: ft.Page) -> None:
    page.title = "Validador TISS"
    page.padding = 20

    selected_files: list[Path] = []

    file_list = ft.ListView(
        expand=True,
        spacing=5,
    )

    status = ft.Text(
        value="Nenhum arquivo selecionado",
    )

    def update_file_list() -> None:
        file_list.controls.clear()

        for file in selected_files:
            file_list.controls.append(
                ft.Text(
                    value=file.name,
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
        selected_files.extend(Path(file.path) for file in files if file.path)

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
        ft.Text(
            value="Arquivos selecionados",
            size=18,
            weight=ft.FontWeight.BOLD,
        ),
        ft.Container(
            content=file_list,
            expand=True,
            height=300,
            border=ft.Border.all(1),
            padding=10,
        ),
        status,
    )


if __name__ == "__main__":
    ft.run(main)
