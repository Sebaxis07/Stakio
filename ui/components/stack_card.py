"""
Componente visual StackLayerCard del Sistema de Diseño Stacksmith Forge.
Representa una capa arquitectónica (Frontend, Backend, Database, Tools) con color semántico y estado.
"""

import customtkinter as ctk
from typing import Optional, Callable, Dict, Any, List
from theme.tokens import COLORS, STACK_LAYER_COLORS, RADIUS
from theme.typography import get_font
from ui.components.status_badge import StatusPill


class StackLayerCard(ctk.CTkFrame):
    """Tarjeta interactiva para una capa del stack arquitectónico."""

    def __init__(
        self,
        master,
        layer_key: str,  # 'frontend', 'backend', 'database', 'tools'
        layer_title: str,
        options: Dict[str, Dict[str, Any]],
        selected_key: str,
        on_selection_change: Optional[Callable[[str, str], None]] = None,
        **kwargs
    ):
        self.layer_key = layer_key
        self.layer_title = layer_title
        self.layer_color = STACK_LAYER_COLORS.get(layer_key, COLORS["primary"])
        self.options = options
        self.selected_key = selected_key
        self.on_selection_change = on_selection_change

        is_configured = selected_key != "none"
        border_col = self.layer_color if is_configured else COLORS["border_default"]

        super().__init__(
            master,
            fg_color=COLORS["bg_surface"],
            border_color=border_col,
            border_width=1,
            corner_radius=RADIUS["lg"],
            **kwargs
        )

        self._build_ui()

    def _build_ui(self):
        # 1. Header: Dot de color + Nombre de Capa + Badge de Estado
        header_row = ctk.CTkFrame(self, fg_color="transparent")
        header_row.pack(fill="x", padx=16, pady=(14, 6))

        layer_dot = ctk.CTkFrame(
            header_row,
            width=10,
            height=10,
            corner_radius=5,
            fg_color=self.layer_color
        )
        layer_dot.pack(side="left", padx=(0, 8), pady=4)

        layer_label = ctk.CTkLabel(
            header_row,
            text=self.layer_title.upper(),
            font=get_font("caption"),
            text_color=self.layer_color
        )
        layer_label.pack(side="left")

        # Badge de estado (Configured / Needs setup)
        is_configured = self.selected_key != "none"
        status_text = "Configured" if is_configured else "Opcional"
        status_color = COLORS["status_success"] if is_configured else COLORS["text_muted"]

        self.status_pill = StatusPill(
            header_row,
            text=status_text,
            text_color=status_color,
            bg_color=COLORS["bg_surface_elevated"]
        )
        self.status_pill.pack(side="right")

        # 2. Selector Dropdown / OptionMenu
        dropdown_frame = ctk.CTkFrame(self, fg_color="transparent")
        dropdown_frame.pack(fill="x", padx=16, pady=(0, 6))

        opt_display_names = [opt["name"] for opt in self.options.values()]
        curr_opt_name = self.options.get(self.selected_key, {}).get("name", opt_display_names[0] if opt_display_names else "")

        self.option_menu = ctk.CTkOptionMenu(
            dropdown_frame,
            values=opt_display_names,
            command=self._on_option_chosen,
            fg_color=COLORS["bg_surface_elevated"],
            button_color=COLORS["border_default"],
            button_hover_color=COLORS["border_strong"],
            dropdown_fg_color=COLORS["bg_surface_elevated"],
            dropdown_hover_color=COLORS["bg_surface_hover"],
            dropdown_text_color=COLORS["text_primary"],
            text_color=COLORS["text_primary"],
            font=get_font("body_medium"),
            height=36,
            corner_radius=RADIUS["md"]
        )
        self.option_menu.set(curr_opt_name)
        self.option_menu.pack(fill="x")

        # 3. Descripción y detalles
        curr_desc = self.options.get(self.selected_key, {}).get("description", "")
        self.desc_label = ctk.CTkLabel(
            self,
            text=curr_desc,
            font=get_font("small"),
            text_color=COLORS["text_secondary"],
            wraplength=480,
            justify="left",
            anchor="w"
        )
        self.desc_label.pack(fill="x", padx=16, pady=(0, 14))

    def _on_option_chosen(self, chosen_name: str):
        # Encontrar la clave correspondiente
        for key, opt in self.options.items():
            if opt["name"] == chosen_name:
                self.selected_key = key
                self.desc_label.configure(text=opt.get("description", ""))
                is_configured = key != "none"
                self.configure(border_color=self.layer_color if is_configured else COLORS["border_default"])
                self.status_pill.label.configure(
                    text="Configured" if is_configured else "Opcional",
                    text_color=COLORS["status_success"] if is_configured else COLORS["text_muted"]
                )
                if self.on_selection_change:
                    self.on_selection_change(self.layer_key, key)
                break

    def set_selected_key(self, key: str):
        """Actualiza programáticamente la selección de la tarjeta."""
        if key in self.options:
            self.selected_key = key
            opt_name = self.options[key]["name"]
            self.option_menu.set(opt_name)
            self._on_option_chosen(opt_name)
