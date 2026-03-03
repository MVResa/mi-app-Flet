import flet as ft
import asyncio

class PomodoroView(ft.View):
    def __init__(self, page: ft.Page):
        # Configuramos la vista (ruta y controles)
        super().__init__(route="/pomodoro")
        self.page = page

        # --- 1. VARIABLES DE ESTADO ---
        # Usamos una lista o un objeto para que la función pueda modificarlo
        self.segundos_restantes = 25 * 60 
        self.corriendo = False

        # --- 2. CONTROLES DE LA INTERFAZ ---
        self.texto_tiempo = ft.Text(value="25:00", size=100, weight="bold")

        # --- 5. AGREGAR A LA PÁGINA ---
        self.controls = [
            ft.AppBar(title=ft.Text("Pomodoro")),
            ft.Column([
                #ft.Text("Mi Pomodoro", size=30),
                self.texto_tiempo,
                ft.Row([
                    ft.ElevatedButton("Iniciar", on_click=self.iniciar_click, icon=ft.Icons.PLAY_ARROW),
                    ft.ElevatedButton("Detener", on_click=self.detener_click, icon=ft.Icons.STOP),
                    ft.ElevatedButton("Reiniciar" ,on_click=self.restart_click, icon=ft.Icons.REFRESH),
                ], alignment=ft.MainAxisAlignment.CENTER)
            ], horizontal_alignment=ft.CrossAxisAlignment.CENTER)
        ]

    # --- 3. LÓGICA DEL RELOJ ---
    async def actualizar_reloj(self):
        while self.segundos_restantes > 0 and self.corriendo:
            mins, secs = divmod(self.segundos_restantes, 60)
            self.texto_tiempo.value = f"{mins:02d}:{secs:02d}"
            self.page.update()
            await asyncio.sleep(1)
            self.segundos_restantes -= 1
        
        if self.segundos_restantes == 0:
            self.texto_tiempo.value = "¡Tiempo!"
            self.page.update()
        # --- 4. FUNCIONES DE LOS BOTONES ---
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
            #nonlocal segundos_restantes, corriendo
        self.corriendo = False
        self.segundos_restantes = 25 * 60
        self.texto_tiempo.value = "25:00"
        self.page.update()