"""
Vista de configuración de arquitectura y selección de stack base (Paso 1).
Adaptada al Sistema de Diseño Stacksmith Forge con StackLayerCards semánticas.
"""

import os
import json
from pathlib import Path
import customtkinter as ctk
from tkinter import filedialog
from typing import Callable, Optional, Dict, Any, List
from core.models import ProjectState, PackageInfo
from core.workers import Debouncer
from ui.components.stack_card import StackLayerCard
from ui.components.buttons import PrimaryButton, SecondaryButton
from config.constants import (
    FRONTEND_OPTIONS,
    BACKEND_OPTIONS,
    DATABASE_ORM_OPTIONS
)
from theme.tokens import COLORS, RADIUS
from theme.typography import get_font
from theme.components import ENTRY_DEFAULT


class StackView(ctk.CTkFrame):
    """Paso 1: Configuración de pilares de stack, metadatos y directorio."""

    def __init__(
        self,
        master,
        project_state: ProjectState,
        on_next: Callable[[], None],
        on_project_update: Optional[Callable[[str], None]] = None,
        **kwargs
    ):
        super().__init__(master, fg_color="transparent", **kwargs)
        self.state = project_state
        self.on_next = on_next
        self.on_project_update = on_project_update
        self.debouncer = Debouncer(delay_ms=250, tk_root=self)

        self.presets = self._load_presets()
        self._build_ui()

    def _load_presets(self) -> List[Dict[str, Any]]:
        presets_path = Path(__file__).resolve().parent.parent.parent / "config" / "presets.json"
        if presets_path.exists():
            try:
                with open(presets_path, "r", encoding="utf-8") as f:
                    return json.load(f)
            except Exception as e:
                print(f"[StackView] Error cargando presets: {e}")
        return []

    def _build_ui(self):
        scroll_frame = ctk.CTkScrollableFrame(self, fg_color="transparent")
        scroll_frame.pack(fill="both", expand=True, padx=24, pady=12)

        # 1. Encabezado del paso Forge
        header_frame = ctk.CTkFrame(scroll_frame, fg_color="transparent")
        header_frame.pack(fill="x", pady=(0, 16))

        title = ctk.CTkLabel(
            header_frame,
            text="1. Arquitectura y Pilares del Stack",
            font=get_font("h1"),
            text_color=COLORS["text_primary"]
        )
        title.pack(anchor="w")

        subtitle = ctk.CTkLabel(
            header_frame,
            text="Define el nombre, directorio y configura cada capa arquitectónica en la forja.",
            font=get_font("body"),
            text_color=COLORS["text_secondary"]
        )
        subtitle.pack(anchor="w", pady=(2, 0))

        # 2. Presets Rápidos de la Forja
        if self.presets:
            preset_card = ctk.CTkFrame(
                scroll_frame,
                fg_color=COLORS["bg_surface"],
                corner_radius=RADIUS["lg"],
                border_width=1,
                border_color=COLORS["border_subtle"]
            )
            preset_card.pack(fill="x", pady=(0, 16))

            p_header = ctk.CTkFrame(preset_card, fg_color="transparent")
            p_header.pack(fill="x", padx=16, pady=(12, 6))

            ctk.CTkLabel(
                p_header,
                text="⚡ Presets Preconfigurados",
                font=get_font("body_medium"),
                text_color=COLORS["amber"]
            ).pack(side="left")

            preset_names = ["Seleccionar preset de stack..."] + [p["name"] for p in self.presets]
            self.preset_dropdown = ctk.CTkOptionMenu(
                preset_card,
                values=preset_names,
                command=self._on_preset_selected,
                fg_color=COLORS["bg_surface_elevated"],
                button_color=COLORS["border_default"],
                button_hover_color=COLORS["border_strong"],
                dropdown_fg_color=COLORS["bg_surface_elevated"],
                dropdown_hover_color=COLORS["bg_surface_hover"],
                dropdown_text_color=COLORS["text_primary"],
                text_color=COLORS["text_primary"],
                font=get_font("body"),
                height=34,
                corner_radius=RADIUS["md"]
            )
            self.preset_dropdown.pack(fill="x", padx=16, pady=(0, 14))

        # 3. Ubicación e Identificación
        id_card = ctk.CTkFrame(
            scroll_frame,
            fg_color=COLORS["bg_surface"],
            corner_radius=RADIUS["lg"],
            border_width=1,
            border_color=COLORS["border_subtle"]
        )
        id_card.pack(fill="x", pady=(0, 16))

        id_header = ctk.CTkFrame(id_card, fg_color="transparent")
        id_header.pack(fill="x", padx=16, pady=(12, 8))
        ctk.CTkLabel(id_header, text="📁 Configuración del Proyecto", font=get_font("body_medium"), text_color=COLORS["text_primary"]).pack(side="left")

        id_body = ctk.CTkFrame(id_card, fg_color="transparent")
        id_body.pack(fill="x", padx=16, pady=(0, 16))

        # Nombre del Proyecto
        ctk.CTkLabel(id_body, text="Nombre del Proyecto:", font=get_font("small"), text_color=COLORS["text_secondary"]).grid(row=0, column=0, sticky="w", pady=(0, 4))
        
        name_entry_cfg = ENTRY_DEFAULT.copy()
        self.name_entry = ctk.CTkEntry(id_body, placeholder_text="ej. mi-fullstack-app", **name_entry_cfg)
        self.name_entry.insert(0, self.state.project_name)
        self.name_entry.grid(row=1, column=0, sticky="ew", pady=(0, 12))
        self.name_entry.bind("<KeyRelease>", self._on_name_change)

        # Selector de Directorio
        ctk.CTkLabel(id_body, text="Directorio Destino:", font=get_font("small"), text_color=COLORS["text_secondary"]).grid(row=2, column=0, sticky="w", pady=(0, 4))
        
        dir_frame = ctk.CTkFrame(id_body, fg_color="transparent")
        dir_frame.grid(row=3, column=0, sticky="ew")

        default_dir = self.state.target_directory or os.getcwd()
        self.state.target_directory = default_dir

        self.dir_entry = ctk.CTkEntry(dir_frame, **ENTRY_DEFAULT)
        self.dir_entry.insert(0, default_dir)
        self.dir_entry.pack(side="left", fill="x", expand=True, padx=(0, 8))
        self.dir_entry.bind("<KeyRelease>", self._on_dir_entry_change)

        self.browse_btn = SecondaryButton(
            dir_frame,
            text="Examinar...",
            width=100,
            command=self._browse_directory
        )
        self.browse_btn.pack(side="right")
        id_body.columnconfigure(0, weight=1)

        # 4. Tarjetas Semánticas de Capas del Stack
        layers_section_title = ctk.CTkLabel(
            scroll_frame,
            text="Capas de la Arquitectura",
            font=get_font("h2"),
            text_color=COLORS["text_primary"]
        )
        layers_section_title.pack(anchor="w", pady=(8, 12))

        # Tarjeta Frontend
        self.fe_card = StackLayerCard(
            scroll_frame,
            layer_key="frontend",
            layer_title="Frontend / Cliente",
            options=FRONTEND_OPTIONS,
            selected_key=self.state.frontend_key,
            on_selection_change=self._on_layer_changed
        )
        self.fe_card.pack(fill="x", pady=(0, 12))

        # Tarjeta Backend
        self.be_card = StackLayerCard(
            scroll_frame,
            layer_key="backend",
            layer_title="Backend / API Server",
            options=BACKEND_OPTIONS,
            selected_key=self.state.backend_key,
            on_selection_change=self._on_layer_changed
        )
        self.be_card.pack(fill="x", pady=(0, 12))

        # Tarjeta Base de Datos / ORM
        self.db_card = StackLayerCard(
            scroll_frame,
            layer_key="database",
            layer_title="Persistencia / Base de Datos & ORM",
            options=DATABASE_ORM_OPTIONS,
            selected_key=self.state.database_key,
            on_selection_change=self._on_layer_changed
        )
        self.db_card.pack(fill="x", pady=(0, 16))

        # 5. Barra Inferior
        nav_frame = ctk.CTkFrame(scroll_frame, fg_color="transparent")
        nav_frame.pack(fill="x", pady=(10, 20))

        self.next_btn = PrimaryButton(
            nav_frame,
            text="Siguiente: Explorar Librerías npm  ➔",
            height=40,
            command=self._handle_next
        )
        self.next_btn.pack(side="right")

    def _sync_inputs_to_state(self):
        name = self.name_entry.get().strip() or "mi-app"
        self.state.project_name = name
        self.state.target_directory = self.dir_entry.get().strip()
        if self.on_project_update:
            self.on_project_update(name)

    def _on_name_change(self, event=None):
        self.debouncer.debounce(self._sync_inputs_to_state)

    def _on_dir_entry_change(self, event=None):
        self.debouncer.debounce(self._sync_inputs_to_state)

    def _browse_directory(self):
        selected = filedialog.askdirectory(initialdir=self.state.target_directory or os.getcwd(), title="Seleccionar Carpeta Destino")
        if selected:
            self.state.target_directory = selected
            self.dir_entry.delete(0, "end")
            self.dir_entry.insert(0, selected)

    def _on_layer_changed(self, layer_key: str, chosen_key: str):
        if layer_key == "frontend":
            self.state.frontend_key = chosen_key
        elif layer_key == "backend":
            self.state.backend_key = chosen_key
        elif layer_key == "database":
            self.state.database_key = chosen_key

    def _on_preset_selected(self, choice: str):
        preset = next((p for p in self.presets if p["name"] == choice), None)
        if not preset:
            return

        self.fe_card.set_selected_key(preset.get("frontend", "none"))
        self.be_card.set_selected_key(preset.get("backend", "none"))
        self.db_card.set_selected_key(preset.get("database", "none"))

        self.state.frontend_key = preset.get("frontend", "none")
        self.state.backend_key = preset.get("backend", "none")
        self.state.database_key = preset.get("database", "none")

        # Cargar paquetes adicionales del preset
        self.state.custom_packages.clear()
        for dep in preset.get("extra_dependencies", []):
            self.state.custom_packages.append(PackageInfo(
                name=dep["name"],
                version=dep["version"].replace("^", ""),
                is_dev=False,
                description="Paquete recomendado por el preset"
            ))
        for dev_dep in preset.get("extra_dev_dependencies", []):
            self.state.custom_packages.append(PackageInfo(
                name=dev_dep["name"],
                version=dev_dep["version"].replace("^", ""),
                is_dev=True,
                description="Paquete dev recomendado por el preset"
            ))

    def _handle_next(self):
        self._on_name_change()
        self._on_dir_entry_change()
        self.on_next()

    def refresh_fields(self):
        """Sincroniza los campos visuales de nombre, directorio y capas desde el estado."""
        if hasattr(self, "name_entry"):
            self.name_entry.delete(0, "end")
            self.name_entry.insert(0, self.state.project_name)
        if hasattr(self, "dir_entry"):
            self.dir_entry.delete(0, "end")
            self.dir_entry.insert(0, self.state.target_directory or os.getcwd())
        if hasattr(self, "fe_card"):
            self.fe_card.set_selected_key(self.state.frontend_key)
        if hasattr(self, "be_card"):
            self.be_card.set_selected_key(self.state.backend_key)
        if hasattr(self, "db_card"):
            self.db_card.set_selected_key(self.state.database_key)
