import yt_dlp
import flet as ft

def main(page: ft.Page):
    page.title = 'VideoDown'
    page.theme_mode = 'dark' # light
    page.window.height = 500
    page.window.width = 500
    page.window.resizable = False
    page.vertical_alignment = ft.MainAxisAlignment.CENTER

    user_url = ft.TextField()

    page.add(
        ft.Row(
            [
                ft.Text("Enter the link")
            ],
            alignment=ft.MainAxisAlignment.CENTER
        ),
        ft.Row(
            [
                user_url
            ],
            alignment=ft.MainAxisAlignment.CENTER
        ),
        ft.Row(
            [
                ft.Button("Start")
            ],
            alignment=ft.MainAxisAlignment.CENTER
        )
    )

ft.app(target=main)
