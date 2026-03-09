import flet as ft
import asyncio
from views.pomodoro_view import Pomodoro

def main(page: ft.Page):
    page.title = "My Pomodoro"
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.theme_mode = ft.ThemeMode.LIGHT

    pomodro = Pomodoro()
    page.add(pomodro)

if __name__ == "__main__":
    ft.app(target=main)


