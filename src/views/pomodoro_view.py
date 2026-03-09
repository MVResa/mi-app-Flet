import flet as ft
import asyncio

class Pomodoro(ft.Column):
    def __init__(self):
        super().__init__()
        # --- Opciones de tiempo ---
        self.MODOS = {
        #"test" : 1 * 60,
            "Corto": 25 * 60,    # 15 minutos
            "Medio": 40 * 60,    # 25 minutos
            "Extremo": 60 * 60   # 45 minutos
        }

        # --- variables de estado ---
        self.segundos_restantes = 25 * 60 
        self.corriendo = False
        self.modo_actual = "Medio"

        # --- Controles de la interfaz ---
        self.texto_tiempo = ft.Text(value="25:00", size=100, weight="bold")

        # --- Agregar a la pagina ---
        self.horizontal_alignment = ft.CrossAxisAlignment.CENTER
        self.controls = [
            ft.Column([
                ft.Text("Mi Pomodoro", size=30),
                ft.Row([
                    #ft.ElevatedButton("test", on_click=cambiar_modo, data="test", color=ft.Colors.PINK),
                    ft.ElevatedButton("Corto", on_click=self.cambiar_modo, data="Corto", color=ft.Colors.GREEN),
                    ft.ElevatedButton("Medio", on_click=self.cambiar_modo, data="Medio", color=ft.Colors.ORANGE),
                    ft.ElevatedButton("Extendido" ,on_click=self.cambiar_modo, data="Extremo", color=ft.Colors.RED),
                ], alignment=ft.MainAxisAlignment.CENTER),
                self.texto_tiempo,
                ft.Row([
                    ft.ElevatedButton("Iniciar", on_click=self.iniciar_click, icon=ft.Icons.PLAY_ARROW),
                    ft.ElevatedButton("Detener", on_click=self.detener_click, icon=ft.Icons.STOP),
                    ft.ElevatedButton("Reiniciar" ,on_click=self.restart_click, icon=ft.Icons.REFRESH),
                ], alignment=ft.MainAxisAlignment.CENTER)
            ], horizontal_alignment=ft.CrossAxisAlignment.CENTER)
        ]

    # --- Logica del reloj ---
    async def actualizar_reloj(self):
        #nonlocal segundos_restantes,corriendo
        if self.segundos_restantes > 0:
            self.page.theme_mode = ft.ThemeMode.DARK
            while self.segundos_restantes > 0 and self.corriendo:
                mins, secs = divmod(self.segundos_restantes, 60)
                self.texto_tiempo.value = f"{mins:02d}:{secs:02d}"
                self.page.update()

                await asyncio.sleep(1)
                self.segundos_restantes -= 1
        
        
        if self.segundos_restantes == 0:
            self.texto_tiempo.value = "¡Tiempo!"
            self.page.theme_mode = ft.ThemeMode.LIGHT
            self.page.update()
        
    # --- Modos ---
    def cambiar_modo(self,e):
        #nonlocal segundos_restantes,corriendo, modo_actual
        self.corriendo = False
        
        self.modo_actual = e.control.data
        self.segundos_restantes = self.MODOS[self.modo_actual]
        self.mins, secs = divmod(self.segundos_restantes, 60)
        
        self.texto_tiempo.value = f"{self.mins:02d}:{secs:02d}"
        self.page.update()

    # --- Funciones de los botones ---
    def iniciar_click(self,e):
        #nonlocal corriendo
        if not self.corriendo:
            self.corriendo = True
            # Iniciamos la tarea asíncrona del reloj
            self.page.run_task(self.actualizar_reloj)

    def detener_click(self,e):
        #nonlocal corriendo
        self.corriendo = False
    
    def restart_click(self,e):
        #nonlocal segundos_restantes, corriendo,modo_actual      
        self.corriendo = False

        self.segundos_restantes = self.MODOS[self.modo_actual]

        mins, secs = divmod(self.segundos_restantes, 60)
        self.texto_tiempo.value = f"{mins:02d}:{secs:02d}"
        self.page.theme_mode = ft.ThemeMode.LIGHT
        self.page.update()
        
        
