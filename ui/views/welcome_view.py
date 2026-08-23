"""
Vista de Bienvenida y Launcher de Proyectos (Welcome Hub) para Stakio.
Optimizada para alto rendimiento: diagnóstico asíncrono en background,
cero bloqueos en el arranque e inputs con sincronización fluida.
"""

import os
import shutil
import subprocess
from pathlib import Path
import customtkinter as ctk
from tkinter import filedialog
from typing import Callable, Optional, Dict, Any
from PIL import Image
from core.models import ProjectState
from core.workers import AsyncWorker, Debouncer
from config.constants import APP_NAME
from theme.tokens import COLORS, RADIUS
from theme.typography import get_font
from theme.components import ENTRY_DEFAULT
from ui.components.buttons import PrimaryButton, SecondaryButton


class WelcomeView(ctk.CTkFrame):
    """Pantalla inicial de bienvenida, configuración básica y launcher rápido."""

    def __init__(
        self,
        master,
        project_state: ProjectState,
        on_start_wizard: Callable[[], None],
        on_load_preset: Callable[[Dict[str, Any]], None],
        on_open_architect: Callable[[], None],
        on_project_update: Optional[Callable[[str], None]] = None,
        **kwargs
    ):
        super().__init__(master, fg_color=COLORS["bg_app"], **kwargs)
        self.state = project_state
        self.on_start_wizard = on_start_wizard
        self.on_load_preset = on_load_preset
        self.on_open_architect = on_open_architect
        self.on_project_update = on_project_update

        self.debouncer = Debouncer(delay_ms=250, tk_root=self)

        # Asegurar directorio por defecto real en el sistema
        if not self.state.target_directory:
            self.state.target_directory = os.getcwd()

        self.logo_image = self._load_logo()
        self._build_ui()
        self._start_async_diagnostics()

    def _load_logo(self) -> Optional[ctk.CTkImage]:
        logo_path = Path(__file__).resolve().parent.parent.parent / "Logo" / "Logo.png"
        if logo_path.exists():
            try:
                pil_img = Image.open(logo_path)
                return ctk.CTkImage(light_image=pil_img, dark_image=pil_img, size=(52, 52))
            except Exception as e:
                print(f"[WelcomeView] Error cargando logo: {e}")
        return None

    def _build_ui(self):
        scroll = ctk.CTkScrollableFrame(self, fg_color="transparent")
        scroll.pack(fill="both", expand=True, padx=32, pady=20)

        # 1. Hero de Bienvenida
        hero_frame = ctk.CTkFrame(scroll, fg_color="transparent")
        hero_frame.pack(fill="x", pady=(10, 20))

        if self.logo_image:
            logo_lbl = ctk.CTkLabel(hero_frame, image=self.logo_image, text="")
            logo_lbl.pack(pady=(0, 6))

        ctk.CTkLabel(
            hero_frame,
            text=f"¡Bienvenido a {APP_NAME}!",
            font=get_font("h1"),
            text_color=COLORS["text_primary"]
        ).pack()

        ctk.CTkLabel(
            hero_frame,
            text="Compositor y Forja de Arquitectura Full-Stack · Diseña, Inspecciona y Genera en segundos",
            font=get_font("body"),
            text_color=COLORS["text_secondary"]
        ).pack(pady=(3, 0))

        # 2. Bloque Principal: Crear Proyecto (Nombre + Ruta) vs Presets (2 Columnas)
        main_grid = ctk.CTkFrame(scroll, fg_color="transparent")
        main_grid.pack(fill="x", pady=(0, 16))
        main_grid.columnconfigure(0, weight=1)
        main_grid.columnconfigure(1, weight=1)

        # Columna Izquierda: Configuración del Proyecto (Nombre y Ubicación)
        guide_card = ctk.CTkFrame(
            main_grid,
            fg_color=COLORS["bg_surface"],
            corner_radius=RADIUS["lg"],
            border_width=1,
            border_color=COLORS["border_subtle"]
        )
        guide_card.grid(row=0, column=0, sticky="nsew", padx=(0, 10), pady=4)

        g_inner = ctk.CTkFrame(guide_card, fg_color="transparent")
        g_inner.pack(fill="both", expand=True, padx=20, pady=20)

        ctk.CTkLabel(
            g_inner,
            text="✨ Configurar Nuevo Proyecto",
            font=get_font("h3"),
            text_color=COLORS["cyan"]
        ).pack(anchor="w", pady=(0, 4))

        ctk.CTkLabel(
            g_inner,
            text="Define el nombre y la carpeta real donde se guardará tu proyecto:",
            font=get_font("body"),
            text_color=COLORS["text_secondary"]
        ).pack(anchor="w", pady=(0, 12))

        # 1. Input: Nombre del Proyecto
        ctk.CTkLabel(g_inner, text="Nombre del Proyecto:", font=get_font("small"), text_color=COLORS["text_primary"]).pack(anchor="w", pady=(0, 2))
        self.proj_name_entry = ctk.CTkEntry(g_inner, **ENTRY_DEFAULT)
        self.proj_name_entry.insert(0, self.state.project_name)
        self.proj_name_entry.pack(fill="x", pady=(0, 10))
        self.proj_name_entry.bind("<KeyRelease>", self._on_name_change)

        # 2. Input: Ubicación / Directorio Destino
        ctk.CTkLabel(g_inner, text="Ubicación en tu disco duro:", font=get_font("small"), text_color=COLORS["text_primary"]).pack(anchor="w", pady=(0, 2))
        dir_frame = ctk.CTkFrame(g_inner, fg_color="transparent")
        dir_frame.pack(fill="x", pady=(0, 16))

        self.proj_dir_entry = ctk.CTkEntry(dir_frame, **ENTRY_DEFAULT)
        self.proj_dir_entry.insert(0, self.state.target_directory)
        self.proj_dir_entry.pack(side="left", fill="x", expand=True, padx=(0, 6))
        self.proj_dir_entry.bind("<KeyRelease>", self._on_dir_change)

        browse_btn = SecondaryButton(dir_frame, text="...", width=38, command=self._browse_directory)
        browse_btn.pack(side="right")

        # Botón Principal
        start_btn = PrimaryButton(
            g_inner,
            text="🚀 Crear y Configurar Capas del Stack ➔",
            height=40,
            command=self._handle_start_wizard
        )
        start_btn.pack(fill="x", pady=(4, 0))

        # Columna Derecha: Presets Populares (1 Clic)
        presets_card = ctk.CTkFrame(
            main_grid,
            fg_color=COLORS["bg_surface"],
            corner_radius=RADIUS["lg"],
            border_width=1,
            border_color=COLORS["border_subtle"]
        )
        presets_card.grid(row=0, column=1, sticky="nsew", padx=(10, 0), pady=4)

        p_inner = ctk.CTkFrame(presets_card, fg_color="transparent")
        p_inner.pack(fill="both", expand=True, padx=20, pady=20)

        ctk.CTkLabel(
            p_inner,
            text="⚡ Plantillas Populares (1 Clic)",
            font=get_font("h3"),
            text_color=COLORS["amber"]
        ).pack(anchor="w", pady=(0, 4))

        ctk.CTkLabel(
            p_inner,
            text="Aplica una arquitectura probada y optimizada al instante:",
            font=get_font("body"),
            text_color=COLORS["text_secondary"]
        ).pack(anchor="w", pady=(0, 12))

        # Lista de plantillas
        presets_data = [
            {
                "name": "🚀 PERN Stack Moderno",
                "badge": "React 18 + Express TS + PostgreSQL Prisma",
                "fe": "react_vite_ts",
                "be": "node_express_ts",
                "db": "postgres_prisma"
            },
            {
                "name": "▲ Next.js Fullstack Pro",
                "badge": "Next.js 14 + Tailwind + Prisma + Postgres",
                "fe": "nextjs_app_ts",
                "be": "none",
                "db": "postgres_prisma"
            },
            {
                "name": "⚡ Fastify API Ultra-Fast",
                "badge": "Fastify TS + Drizzle ORM + PostgreSQL",
                "fe": "none",
                "be": "node_fastify_ts",
                "db": "postgres_drizzle"
            }
        ]

        for p in presets_data:
            btn = ctk.CTkButton(
                p_inner,
                text=f"{p['name']}\n{p['badge']}",
                font=get_font("small"),
                fg_color=COLORS["bg_surface_elevated"],
                hover_color=COLORS["bg_surface_hover"],
                text_color=COLORS["text_primary"],
                border_width=1,
                border_color=COLORS["border_subtle"],
                height=48,
                corner_radius=RADIUS["md"],
                anchor="w",
                command=lambda pr=p: self._apply_preset_and_launch(pr)
            )
            btn.pack(fill="x", pady=4)

        # 3. Diagnóstico del Entorno Local & Acceso al Modo Arquitecto
        diag_frame = ctk.CTkFrame(
            scroll,
            fg_color=COLORS["bg_surface_elevated"],
            corner_radius=RADIUS["lg"],
            border_width=1,
            border_color=COLORS["border_subtle"]
        )
        diag_frame.pack(fill="x", pady=(0, 16))

        d_inner = ctk.CTkFrame(diag_frame, fg_color="transparent")
        d_inner.pack(fill="x", padx=20, pady=12)

        ctk.CTkLabel(
            d_inner,
            text="🛠️ Diagnóstico del Sistema:",
            font=get_font("body_medium"),
            text_color=COLORS["text_primary"]
        ).pack(side="left", padx=(0, 14))

        # Node check badge
        self.node_badge = ctk.CTkLabel(
            d_inner,
            text="⏳ Comprobando Node.js...",
            font=get_font("caption"),
            text_color=COLORS["text_muted"],
            fg_color=COLORS["bg_surface"],
            corner_radius=RADIUS["sm"],
            padx=10,
            pady=4
        )
        self.node_badge.pack(side="left", padx=4)

        # Git check badge
        self.git_badge = ctk.CTkLabel(
            d_inner,
            text="⏳ Comprobando Git...",
            font=get_font("caption"),
            text_color=COLORS["text_muted"],
            fg_color=COLORS["bg_surface"],
            corner_radius=RADIUS["sm"],
            padx=10,
            pady=4
        )
        self.git_badge.pack(side="left", padx=4)

        # Botón directo al Modo Arquitecto
        direct_btn = SecondaryButton(
            d_inner,
            text="🏛️ Abrir Modo Arquitecto ➔",
            height=32,
            command=self._handle_open_architect
        )
        direct_btn.pack(side="right")

    def _start_async_diagnostics(self):
        """Ejecuta la detección de Node y Git en segundo plano sin congelar la interfaz."""
        def _check():
            node = self._get_node_version_sync()
            git = self._get_git_version_sync()
            return {"node": node, "git": git}

        def _on_done(res):
            node_ver = res.get("node")
            git_ver = res.get("git")

            node_color = COLORS["emerald"] if node_ver else COLORS["status_error"]
            node_text = f"✓ Node.js ({node_ver})" if node_ver else "✕ Node.js no encontrado"
            self.node_badge.configure(text=node_text, text_color=node_color)

            git_color = COLORS["emerald"] if git_ver else COLORS["status_error"]
            git_text = f"✓ Git ({git_ver})" if git_ver else "✕ Git CLI no encontrado"
            self.git_badge.configure(text=git_text, text_color=git_color)

        AsyncWorker.run(task_func=_check, on_success=_on_done, tk_root=self)

    def _sync_inputs_to_state(self):
        """Sincroniza los inputs de nombre y directorio hacia el estado global."""
        name = self.proj_name_entry.get().strip() or "mi-app"
        directory = self.proj_dir_entry.get().strip() or os.getcwd()
        self.state.project_name = name
        self.state.target_directory = directory
        if self.on_project_update:
            self.on_project_update(name)

    def _on_name_change(self, event=None):
        self.debouncer.debounce(self._sync_inputs_to_state)

    def _on_dir_change(self, event=None):
        self.debouncer.debounce(self._sync_inputs_to_state)

    def _browse_directory(self):
        selected = filedialog.askdirectory(
            initialdir=self.state.target_directory or os.getcwd(),
            title="Seleccionar Carpeta para tu Proyecto"
        )
        if selected:
            self.state.target_directory = selected
            self.proj_dir_entry.delete(0, "end")
            self.proj_dir_entry.insert(0, selected)
            self._sync_inputs_to_state()

    def _handle_start_wizard(self):
        self._sync_inputs_to_state()
        self.on_start_wizard()

    def _handle_open_architect(self):
        self._sync_inputs_to_state()
        self.on_open_architect()

    def _apply_preset_and_launch(self, preset_data: Dict[str, Any]):
        self._sync_inputs_to_state()
        self.state.frontend_key = preset_data.get("fe", "none")
        self.state.backend_key = preset_data.get("be", "none")
        self.state.database_key = preset_data.get("db", "none")
        self.on_load_preset(preset_data)

    def _get_node_version_sync(self) -> Optional[str]:
        if shutil.which("node"):
            try:
                res = subprocess.run(["node", "-v"], capture_output=True, text=True, timeout=2)
                return res.stdout.strip()
            except Exception:
                pass
        return None

    def _get_git_version_sync(self) -> Optional[str]:
        if shutil.which("git"):
            try:
                res = subprocess.run(["git", "--version"], capture_output=True, text=True, timeout=2)
                parts = res.stdout.strip().split()
                return parts[2] if len(parts) >= 3 else "instalado"
            except Exception:
                pass
        return None
