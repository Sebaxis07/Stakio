"""
Barra superior técnica (Topbar) del Sistema de Diseño Stacksmith Forge.
Muestra el botón de Inicio, el estado activo del proyecto, la ubicación y las acciones maestras.
"""

import customtkinter as ctk
from typing import Optional, Callable
from theme.tokens import COLORS, RADIUS
from theme.typography import get_font
from ui.components.status_badge import ProjectStatusBadge
from ui.components.buttons import PrimaryButton, SecondaryButton


class Topbar(ctk.CTkFrame):
    """Barra superior con información del proyecto y acciones principales."""

    def __init__(
        self,
        master,
        project_name: str = "mi-fullstack-app",
        status: str = "Draft",
        on_home_click: Optional[Callable] = None,
        on_generate_click: Optional[Callable] = None,
        on_validate_click: Optional[Callable] = None,
        **kwargs
    ):
        super().__init__(
            master,
            height=54,
            fg_color=COLORS["bg_surface"],
            border_width=1,
            border_color=COLORS["border_subtle"],
            corner_radius=0,
            **kwargs
        )
        self.on_home_click = on_home_click
        self.on_generate_click = on_generate_click
        self.on_validate_click = on_validate_click

        self._build_ui(project_name, status)

    def _build_ui(self, project_name: str, status: str):
        # Lado izquierdo: Botón de Inicio + Nombre del proyecto + Icono
        left_frame = ctk.CTkFrame(self, fg_color="transparent")
        left_frame.pack(side="left", fill="y", padx=16)

        if self.on_home_click:
            self.home_btn = SecondaryButton(
                left_frame,
                text="🏠 Inicio",
                height=30,
                width=76,
                command=self.on_home_click
            )
            self.home_btn.pack(side="left", padx=(0, 12))

        self.project_icon = ctk.CTkLabel(
            left_frame,
            text="⚡",
            font=ctk.CTkFont(size=16)
        )
        self.project_icon.pack(side="left", padx=(0, 6))

        self.project_name_label = ctk.CTkLabel(
            left_frame,
            text=project_name,
            font=get_font("h3"),
            text_color=COLORS["text_primary"]
        )
        self.project_name_label.pack(side="left", padx=(0, 10))

        # Badge de Estado del Proyecto
        self.status_badge = ProjectStatusBadge(left_frame, initial_status=status)
        self.status_badge.pack(side="left", padx=4)

        # Lado derecho: Acciones Maestras
        right_frame = ctk.CTkFrame(self, fg_color="transparent")
        right_frame.pack(side="right", fill="y", padx=16)

        if self.on_validate_click:
            self.validate_btn = SecondaryButton(
                right_frame,
                text="🔍 Validar",
                height=32,
                command=self.on_validate_click
            )
            self.validate_btn.pack(side="left", padx=4)

        if self.on_generate_click:
            self.generate_btn = PrimaryButton(
                right_frame,
                text="🔨 Generar Stack",
                height=32,
                command=self.on_generate_click
            )
            self.generate_btn.pack(side="left", padx=4)

    def update_project_name(self, name: str):
        """Actualiza el nombre del proyecto en la barra."""
        self.project_name_label.configure(text=name)

    def update_status(self, status: str):
        """Actualiza el estado mostrado en el badge."""
        self.status_badge.set_status(status)
