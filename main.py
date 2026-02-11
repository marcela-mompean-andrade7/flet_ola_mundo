import flet as ft

def main(page: ft.Page):
    page.title = "Meu Primeiro app Flet"
    page.bgcolor = "blue"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.add(
        ft.Text(value="Marcela"),
        ft.ElevatedButton("Clique Aqui")
    )

ft.run(main) 