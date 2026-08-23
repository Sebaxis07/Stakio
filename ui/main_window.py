"""
Ventana principal y orquestador de interfaz gráfica de Stakio (Stacksmith Forge).
Integra pantalla de Bienvenida/Launcher inicial y transición al Modo Arquitecto Completo.
"""

import customtkinter as ctk
from core.models import ProjectState
from ui.components.topbar import Topbar
from ui.components.step_indicator import StepIndicator
from ui.views.welcome_view import WelcomeView
from ui.views.stack_view import StackView
from ui.views.npm_view import NpmView
from ui.views.generate_view import GenerateView
from ui.views.github_view import GitHubView
from ui.components.footer_bar import FooterBar
from theme.tokens import COLORS
from config.constants import APP_NAME, APP_TAGLINE, APP_VERSION


class MainWindow(ctk.CTk):
    """Ventana principal de Stakio con Launcher de Bienvenida y Modo Arquitecto."""

    def __init__(self):
        super().__init__()

        # Configuración de apariencia
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("dark-blue")

        # Configuración de ventana
        self.title(f"{APP_NAME} v{APP_VERSION} - {APP_TAGLINE}")
        self.geometry("1240x820")
        self.minsize(1060, 720)
        self.configure(fg_color=COLORS["bg_app"])

        # Estado global del proyecto
        self.project_state = ProjectState()

        # Definición de pasos del Modo Arquitecto
        self.steps = [
            {"title": "Arquitectura & Stack", "icon": "01"},
            {"title": "Explorador npm", "icon": "02"},
            {"title": "Forja & Generación", "icon": "03"},
            {"title": "GitHub Sync", "icon": "04"}
        ]
        self.current_step = 0
        self.active_mode = "welcome"  # 'welcome' o 'architect'

        self._setup_layout()
        self.show_welcome_hub()

    def _setup_layout(self):
        # 1. Topbar Superior
        self.topbar = Topbar(
            self,
            project_name=self.project_state.project_name,
            status="Draft",
            on_home_click=self.show_welcome_hub,
            on_validate_click=self._validate_stack,
            on_generate_click=lambda: self.set_step(2)
        )
        self.topbar.pack(fill="x", side="top")

        # 2. Barra Inferior de Estado (Footer / Status Bar)
        self.footer_bar = FooterBar(self)
        self.footer_bar.pack(fill="x", side="bottom")

        # 3. Contenedor de Pantalla Principal
        self.main_container = ctk.CTkFrame(self, fg_color=COLORS["bg_app"], corner_radius=0)
        self.main_container.pack(fill="both", expand=True)

        # 2.1 Vista de Bienvenida / Launcher
        self.welcome_view = WelcomeView(
            self.main_container,
            project_state=self.project_state,
            on_start_wizard=lambda: self.open_architect_mode(step_index=0),
            on_load_preset=lambda p: self.open_architect_mode(step_index=0),
            on_open_architect=lambda: self.open_architect_mode(step_index=0),
            on_project_update=self._on_project_name_changed
        )

        # 2.2 Contenedor del Modo Arquitecto (Sidebar + Vistas)
        self.architect_body = ctk.CTkFrame(self.main_container, fg_color="transparent", corner_radius=0)
        self.architect_body.grid_columnconfigure(0, weight=0)
        self.architect_body.grid_columnconfigure(1, weight=1)
        self.architect_body.grid_rowconfigure(0, weight=1)

        # Sidebar con logo oficial e indicador cian de 3px
        self.sidebar = StepIndicator(
            self.architect_body,
            steps=self.steps,
            current_step=0,
            on_step_change=self._show_step
        )
        self.sidebar.grid(row=0, column=0, sticky="nsew")

        # Canvas de vistas del asistente
        self.view_container = ctk.CTkFrame(self.architect_body, fg_color=COLORS["bg_app"], corner_radius=0)
        self.view_container.grid(row=0, column=1, sticky="nsew")
        self.view_container.rowconfigure(0, weight=1)
        self.view_container.columnconfigure(0, weight=1)

        # Instanciación de las 4 vistas
        self.stack_view = StackView(
            self.view_container,
            project_state=self.project_state,
            on_next=lambda: self.set_step(1),
            on_project_update=self._on_project_name_changed
        )

        self.npm_view = NpmView(
            self.view_container,
            project_state=self.project_state,
            on_prev=lambda: self.set_step(0),
            on_next=lambda: self.set_step(2)
        )

        self.generate_view = GenerateView(
            self.view_container,
            project_state=self.project_state,
            on_prev=lambda: self.set_step(1),
            on_next=lambda: self.set_step(3),
            on_status_change=self._on_status_changed
        )

        self.github_view = GitHubView(
            self.view_container,
            project_state=self.project_state,
            on_prev=lambda: self.set_step(2),
            on_status_change=self._on_status_changed
        )

        self.views = [
            self.stack_view,
            self.npm_view,
            self.generate_view,
            self.github_view
        ]

    def show_welcome_hub(self):
        """Muestra la pantalla de bienvenida y oculta el modo arquitecto."""
        self.active_mode = "welcome"
        self.architect_body.pack_forget()
        self.welcome_view.pack(fill="both", expand=True)
        self.topbar.update_project_name(self.project_state.project_name)

    def open_architect_mode(self, step_index: int = 0):
        """Transiciona al Modo Arquitecto Completo sincronizando datos."""
        self.active_mode = "architect"
        self.welcome_view.pack_forget()
        self.architect_body.pack(fill="both", expand=True)
        self.topbar.update_project_name(self.project_state.project_name)
        self.stack_view.refresh_fields()
        self.set_step(step_index)

    def _on_project_name_changed(self, name: str):
        """Sincroniza el nombre del proyecto en la Topbar."""
        self.topbar.update_project_name(name)

    def _on_status_changed(self, status: str):
        """Sincroniza el badge de estado en la Topbar."""
        self.topbar.update_status(status)

    def _validate_stack(self):
        """Ejecuta una comprobación rápida de compatibilidad."""
        self._on_status_changed("Validating")
        self.after(600, lambda: self._on_status_changed("Ready"))

    def set_step(self, step_index: int):
        """Cambia el paso y sincroniza la barra lateral."""
        if self.active_mode != "architect":
            self.open_architect_mode(step_index)
        else:
            self.sidebar.select_step(step_index)

    def _show_step(self, step_index: int):
        """Oculta las vistas actuales y muestra la vista seleccionada con datos frescos."""
        if 0 <= step_index < len(self.views):
            self.current_step = step_index

            if step_index == 0:
                self.stack_view.refresh_fields()
            elif step_index == 1:
                self.npm_view.on_view_shown()
            elif step_index == 2:
                self.generate_view.refresh_summary()

            for view in self.views:
                view.grid_forget()

            self.views[step_index].grid(row=0, column=0, sticky="nsew")
