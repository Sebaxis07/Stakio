"""
Componentes de botones y acciones rápidas del Sistema de Diseño Stacksmith Forge.
"""

import customtkinter as ctk
from typing import Optional, Callable
from theme.tokens import COLORS, RADIUS
from theme.typography import get_font
from theme.components import (
    BUTTON_PRIMARY,
    BUTTON_SECONDARY,
    BUTTON_DANGER
)


class PrimaryButton(ctk.CTkButton):
    """Botón de acción principal con acento azul/forja y tipografía Inter."""

    def __init__(self, master, text: str, command: Optional[Callable] = None, **kwargs):
        config = BUTTON_PRIMARY.copy()
        config.update(kwargs)
        super().__init__(master, text=text, command=command, **config)


class SecondaryButton(ctk.CTkButton):
    """Botón de acción secundaria con fondo elevado y borde sutil."""

    def __init__(self, master, text: str, command: Optional[Callable] = None, **kwargs):
        config = BUTTON_SECONDARY.copy()
        config.update(kwargs)
        super().__init__(master, text=text, command=command, **config)


class DangerButton(ctk.CTkButton):
    """Botón de acción destructiva con borde y texto de alerta."""

    def __init__(self, master, text: str, command: Optional[Callable] = None, **kwargs):
        config = BUTTON_DANGER.copy()
        config.update(kwargs)
        super().__init__(master, text=text, command=command, **config)


class QuickActionCard(ctk.CTkFrame):
    """Tarjeta de acción rápida estilizada (ej. Descargar ZIP, Abrir en VS Code)."""

    def __init__(
        self,
        master,
        icon: str,
        title: str,
        description: str = "",
        command: Optional[Callable] = None,
        border_accent: Optional[str] = None,
        **kwargs
    ):
        super().__init__(
            master,
            fg_color=COLORS["bg_surface"],
            border_color=border_accent or COLORS["border_default"],
            border_width=1,
            corner_radius=RADIUS["lg"],
            height=54,
            **kwargs
        )
        self.command = command
        self._build_ui(icon, title, description)
        self._bind_hover_and_click()

    def _build_ui(self, icon: str, title: str, description: str):
        # Icono a la izquierda
        self.icon_label = ctk.CTkLabel(
            self,
            text=icon,
            font=ctk.CTkFont(size=18),
            width=36
        )
        self.icon_label.pack(side="left", padx=(12, 6), pady=8)

        # Contenedor de textos
        text_container = ctk.CTkFrame(self, fg_color="transparent")
        text_container.pack(side="left", fill="both", expand=True, pady=8)

        self.title_label = ctk.CTkLabel(
            text_container,
            text=title,
            font=get_font("body_medium"),
            text_color=COLORS["text_primary"],
            anchor="w"
        )
        self.title_label.pack(fill="x")

        if description:
            self.desc_label = ctk.CTkLabel(
                text_container,
                text=description,
                font=get_font("small"),
                text_color=COLORS["text_secondary"],
                anchor="w"
            )
            self.desc_label.pack(fill="x")

        # Flecha indicadora a la derecha
        self.arrow_label = ctk.CTkLabel(
            self,
            text="➔",
            font=ctk.CTkFont(size=14),
            text_color=COLORS["text_muted"],
            width=24
        )
        self.arrow_label.pack(side="right", padx=12)

    def _bind_hover_and_click(self):
        widgets = [self, self.icon_label, self.title_label, self.arrow_label]
        if hasattr(self, "desc_label"):
            widgets.append(self.desc_label)

        for w in widgets:
            w.bind("<Enter>", lambda e: self._on_enter())
            w.bind("<Leave>", lambda e: self._on_leave())
            if self.command:
                w.bind("<Button-1>", lambda e: self.command())

    def _on_enter(self):
        self.configure(fg_color=COLORS["bg_surface_hover"], border_color=COLORS["cyan"])
        self.arrow_label.configure(text_color=COLORS["cyan"])

    def _on_leave(self):
        self.configure(fg_color=COLORS["bg_surface"], border_color=COLORS["border_default"])
        self.arrow_label.configure(text_color=COLORS["text_muted"])
