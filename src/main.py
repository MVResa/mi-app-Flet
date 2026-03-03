import flet as ft

import asyncio


def main(page: ft.Page):
    page.title = "My Pomodoro"
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.theme_mode = ft.ThemeMode.LIGHT

    # --- variables de estado ---
    segundos_restantes = 25 * 60 
    corriendo = False
    modo_actual = "Medio"

    # --- Controles de la interfaz ---
    texto_tiempo = ft.Text(value="25:00", size=100, weight="bold")

    # --- Opciones de tiempo ---
    MODOS = {
        #"test" : 1 * 60,
        "Corto": 25 * 60,    # 15 minutos
        "Medio": 40 * 60,    # 25 minutos
        "Extremo": 60 * 60   # 45 minutos
    }

    # --- Logica del reloj ---
    async def actualizar_reloj():
        nonlocal segundos_restantes,corriendo
        if segundos_restantes > 0:
            page.theme_mode = ft.ThemeMode.DARK
            while segundos_restantes > 0 and corriendo:
                mins, secs = divmod(segundos_restantes, 60)
                texto_tiempo.value = f"{mins:02d}:{secs:02d}"
                page.update()

                await asyncio.sleep(1)
                segundos_restantes -= 1
        
        
        if segundos_restantes == 0:
            texto_tiempo.value = "¡Tiempo!"
            page.theme_mode = ft.ThemeMode.LIGHT
            page.update()

    # --- Modos ---
    def cambiar_modo(e):
        nonlocal segundos_restantes,corriendo, modo_actual
        corriendo = False
        
        modo_actual = e.control.data
        segundos_restantes = MODOS[modo_actual]
        mins, secs = divmod(segundos_restantes, 60)
        
        texto_tiempo.value = f"{mins:02d}:{secs:02d}"
        page.update()

        

    # --- Funciones de los botones ---
    def iniciar_click(e):
        nonlocal corriendo
        if not corriendo:
            corriendo = True
            # Iniciamos la tarea asíncrona del reloj
            page.run_task(actualizar_reloj)

    def detener_click(e):
        nonlocal corriendo
        corriendo = False
    
    def restart_click(e):
        nonlocal segundos_restantes, corriendo,modo_actual      
        corriendo = False

        segundos_restantes = MODOS[modo_actual]

        mins, secs = divmod(segundos_restantes, 60)
        texto_tiempo.value = f"{mins:02d}:{secs:02d}"
        page.theme_mode = ft.ThemeMode.LIGHT
        page.update()
    

    # --- Agregar a la pagina ---
    page.add(
        ft.Column([
            ft.Text("Mi Pomodoro", size=30),
            ft.Row([
                #ft.ElevatedButton("test", on_click=cambiar_modo, data="test", color=ft.Colors.PINK),
                ft.ElevatedButton("Corto", on_click=cambiar_modo, data="Corto", color=ft.Colors.GREEN),
                ft.ElevatedButton("Medio", on_click=cambiar_modo, data="Medio", color=ft.Colors.ORANGE),
                ft.ElevatedButton("Extendido" ,on_click=cambiar_modo, data="Extremo", color=ft.Colors.RED),
            ], alignment=ft.MainAxisAlignment.CENTER),
            texto_tiempo,
            ft.Row([
                ft.ElevatedButton("Iniciar", on_click=iniciar_click, icon=ft.Icons.PLAY_ARROW),
                ft.ElevatedButton("Detener", on_click=detener_click, icon=ft.Icons.STOP),
                ft.ElevatedButton("Reiniciar" ,on_click=restart_click, icon=ft.Icons.REFRESH),
            ], alignment=ft.MainAxisAlignment.CENTER)
        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER)
    )

ft.app(target=main)


