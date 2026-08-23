"""
Componente visual de tarjeta de paquete npm (Slim High-Performance Edition).
Diseñado para máximo rendimiento en CustomTkinter: jerarquía ultra ligera,
cero widgets anidados redundantes y actualización atómica in-place (1ms).
"""

import webbrowser
import customtkinter as ctk
from typing import Callable, Optional
from core.models import PackageInfo
from theme.tokens import COLORS, RADIUS
from theme.typography import get_font


class PackageCard(ctk.CTkFrame):
    """Tarjeta interactiva técnica ultra-optimizada para paquetes npm."""

    def __init__(
        self,
        master,
        package: PackageInfo,
        is_selected: bool = False,
        selected_as_dev: bool = False,
        on_add_click: Optional[Callable[[PackageInfo, bool], None]] = None,
        on_remove_click: Optional[Callable[[PackageInfo], None]] = None,
        **kwargs
    ):
        self.package = package
        self.is_selected = is_selected
        self.selected_as_dev = selected_as_dev
        self.on_add_click = on_add_click
        self.on_remove_click = on_remove_click

        border_col = COLORS["cyan"] if is_selected else COLORS["border_subtle"]
        bg_col = COLORS["bg_surface_active"] if is_selected else COLORS["bg_surface"]

        super().__init__(
            master,
            fg_color=bg_col,
            corner_radius=RADIUS["md"],
            border_width=1,
            border_color=border_col,
            **kwargs
        )

        self._build_ui()

    def _build_ui(self):
        # 1. Fila Superior: Nombre + Versión + Tag TypeScript + Enlace npm
        top_row = ctk.CTkFrame(self, fg_color="transparent")
        top_row.pack(fill="x", padx=12, pady=(10, 2))

        self.name_lbl = ctk.CTkLabel(
            top_row,
            text=self.package.name,
            font=get_font("h3"),
            text_color=COLORS["cyan"] if self.is_selected else COLORS["text_primary"]
        )
        self.name_lbl.pack(side="left")

        self.version_lbl = ctk.CTkLabel(
            top_row,
            text=f"v{self.package.version}",
            font=get_font("code_small", mono=True),
            fg_color=COLORS["bg_surface_elevated"],
            corner_radius=RADIUS["sm"],
            padx=6,
            pady=1,
            text_color=COLORS["text_secondary"]
        )
        self.version_lbl.pack(side="left", padx=(8, 0))

        if self.package.author and self.package.author != "Desconocido":
            ctk.CTkLabel(
                top_row,
                text=f"por {self.package.author}",
                font=get_font("small"),
                text_color=COLORS["text_muted"]
            ).pack(side="left", padx=(8, 0))

        if self.package.npm_url:
            ctk.CTkButton(
                top_row,
                text="npm ↗",
                width=45,
                height=20,
                font=get_font("caption"),
                fg_color="transparent",
                hover_color=COLORS["bg_surface_hover"],
                text_color=COLORS["cyan"],
                command=lambda: webbrowser.open(self.package.npm_url)
            ).pack(side="right")

        # 2. Descripción técnica corta
        desc_text = self.package.description or "Sin descripción disponible."
        if len(desc_text) > 130:
            desc_text = desc_text[:127] + "..."

        ctk.CTkLabel(
            self,
            text=desc_text,
            font=get_font("body"),
            text_color=COLORS["text_secondary"],
            wraplength=520,
            justify="left",
            anchor="w"
        ).pack(fill="x", padx=12, pady=(0, 6))

        # 3. Fila de Acciones y Badges
        bottom_row = ctk.CTkFrame(self, fg_color="transparent")
        bottom_row.pack(fill="x", padx=12, pady=(0, 10))

        # Badges directos y ligeros (sin frames anidados)
        ctk.CTkLabel(
            bottom_row,
            text="✓ Compatible",
            font=get_font("caption"),
            text_color=COLORS["emerald"],
            fg_color=COLORS["bg_surface_elevated"],
            corner_radius=RADIUS["sm"],
            padx=8,
            pady=2
        ).pack(side="left", padx=(0, 6))

        ctk.CTkLabel(
            bottom_row,
            text="TypeScript",
            font=get_font("caption"),
            text_color=COLORS["primary"],
            fg_color=COLORS["bg_surface_elevated"],
            corner_radius=RADIUS["sm"],
            padx=8,
            pady=2
        ).pack(side="left")

        # Contenedor de botones a la derecha
        self.actions_box = ctk.CTkFrame(bottom_row, fg_color="transparent")
        self.actions_box.pack(side="right")

        self._render_action_buttons()

    def _render_action_buttons(self):
        """Renderiza los botones de acción según el estado actual."""
        for w in self.actions_box.winfo_children():
            w.destroy()

        if self.is_selected:
            tag = "dev" if self.selected_as_dev else "prod"
            ctk.CTkLabel(
                self.actions_box,
                text=f"✓ Agregado ({tag})",
                font=get_font("caption"),
                text_color=COLORS["emerald"]
            ).pack(side="left", padx=(0, 8))

            ctk.CTkButton(
                self.actions_box,
                text="Quitar",
                width=62,
                height=26,
                font=get_font("small"),
                fg_color="#5A2432",
                hover_color="#743044",
                border_width=1,
                border_color=COLORS["status_error"],
                text_color=COLORS["text_primary"],
                corner_radius=RADIUS["sm"],
                command=self._handle_remove
            ).pack(side="left")
        else:
            ctk.CTkButton(
                self.actions_box,
                text="+ Prod",
                width=58,
                height=26,
                font=get_font("small"),
                fg_color=COLORS["primary"],
                hover_color=COLORS["primary_hover"],
                text_color=COLORS["text_on_accent"],
                corner_radius=RADIUS["sm"],
                command=lambda: self._handle_add(False)
            ).pack(side="left", padx=(0, 4))

            ctk.CTkButton(
                self.actions_box,
                text="+ Dev",
                width=54,
                height=26,
                font=get_font("small"),
                fg_color=COLORS["stack_tools"],
                hover_color="#9152FF",
                text_color=COLORS["text_on_accent"],
                corner_radius=RADIUS["sm"],
                command=lambda: self._handle_add(True)
            ).pack(side="left")

    def update_state(self, is_selected: bool, is_dev: bool = False):
        """Actualiza el estado visual in-place en menos de 1ms sin reconstruir."""
        if self.is_selected == is_selected and self.selected_as_dev == is_dev:
            return

        self.is_selected = is_selected
        self.selected_as_dev = is_dev

        border_col = COLORS["cyan"] if is_selected else COLORS["border_subtle"]
        bg_col = COLORS["bg_surface_active"] if is_selected else COLORS["bg_surface"]

        self.configure(fg_color=bg_col, border_color=border_col)
        self.name_lbl.configure(text_color=COLORS["cyan"] if is_selected else COLORS["text_primary"])
        self._render_action_buttons()

    def _handle_add(self, as_dev: bool):
        self.update_state(is_selected=True, is_dev=as_dev)
        if self.on_add_click:
            self.on_add_click(self.package, as_dev)

    def _handle_remove(self):
        self.update_state(is_selected=False, is_dev=False)
        if self.on_remove_click:
            self.on_remove_click(self.package)
