"""
Vista de generación local de archivos y consola de ejecución CLI (Paso 3).
Adaptada al Sistema de Diseño Stacksmith Forge.
"""

import os
import sys
import shutil
import subprocess
from pathlib import Path
import customtkinter as ctk
from typing import Callable, Optional
from core.models import ProjectState
from core.generator import ProjectGenerator
from core.runner import CommandRunner
from core.workers import AsyncWorker
from ui.components.terminal_box import TerminalBox
from ui.components.buttons import PrimaryButton, SecondaryButton, DangerButton, QuickActionCard
from config.constants import (
    FRONTEND_OPTIONS,
    BACKEND_OPTIONS,
    DATABASE_ORM_OPTIONS
)
from theme.tokens import COLORS, RADIUS
from theme.typography import get_font
from theme.components import CHECKBOX_DEFAULT


class GenerateView(ctk.CTkFrame):
    """Paso 3: Ensamblado de plantillas, generación de archivos y ejecución de comandos CLI."""

    def __init__(
        self,
        master,
        project_state: ProjectState,
        on_prev: Callable[[], None],
        on_next: Callable[[], None],
        on_status_change: Optional[Callable[[str], None]] = None,
        **kwargs
    ):
        super().__init__(master, fg_color="transparent", **kwargs)
        self.state = project_state
        self.on_prev = on_prev
        self.on_next = on_next
        self.on_status_change = on_status_change

        self.runner = CommandRunner()
        self.is_generating = False
        self.generation_success = False

        self._build_ui()

    def _build_ui(self):
        # 1. Header del paso Forge
        header_frame = ctk.CTkFrame(self, fg_color="transparent")
        header_frame.pack(fill="x", padx=24, pady=(12, 8))

        title = ctk.CTkLabel(
            header_frame,
            text="3. Forja y Generación del Stack",
            font=get_font("h1"),
            text_color=COLORS["text_primary"]
        )
        title.pack(anchor="w")

        subtitle = ctk.CTkLabel(
            header_frame,
            text="Ensambla los archivos del proyecto, ejecuta subprocesos CLI y observa los logs en tiempo real.",
            font=get_font("body"),
            text_color=COLORS["text_secondary"]
        )
        subtitle.pack(anchor="w", pady=(2, 0))

        # 2. Resumen de Capas + Opciones CLI
        top_grid = ctk.CTkFrame(
            self,
            fg_color=COLORS["bg_surface"],
            corner_radius=RADIUS["lg"],
            border_width=1,
            border_color=COLORS["border_subtle"]
        )
        top_grid.pack(fill="x", padx=24, pady=(0, 10))

        summary_frame = ctk.CTkFrame(top_grid, fg_color="transparent")
        summary_frame.pack(side="left", fill="both", expand=True, padx=16, pady=12)

        self.summary_title = ctk.CTkLabel(
            summary_frame,
            text="📋 Arquitectura Seleccionada",
            font=get_font("body_medium"),
            text_color=COLORS["cyan"]
        )
        self.summary_title.pack(anchor="w", pady=(0, 4))

        self.summary_details = ctk.CTkLabel(
            summary_frame,
            text="",
            font=get_font("small"),
            text_color=COLORS["text_secondary"],
            justify="left",
            anchor="w"
        )
        self.summary_details.pack(anchor="w")

        # Columna de Opciones CLI
        options_frame = ctk.CTkFrame(top_grid, fg_color="transparent")
        options_frame.pack(side="right", padx=16, pady=12)

        ctk.CTkLabel(
            options_frame,
            text="⚙️ Automatización CLI",
            font=get_font("body_medium"),
            text_color=COLORS["text_primary"]
        ).pack(anchor="w", pady=(0, 6))

        self.npm_install_var = ctk.BooleanVar(value=self.state.run_npm_install)
        self.npm_check = ctk.CTkCheckBox(
            options_frame,
            text="Ejecutar 'npm install'",
            variable=self.npm_install_var,
            **CHECKBOX_DEFAULT
        )
        self.npm_check.pack(anchor="w", pady=2)

        self.git_init_var = ctk.BooleanVar(value=self.state.run_git_init)
        self.git_check = ctk.CTkCheckBox(
            options_frame,
            text="Inicializar repositorio Git ('git init')",
            variable=self.git_init_var,
            **CHECKBOX_DEFAULT
        )
        self.git_check.pack(anchor="w", pady=2)

        # 3. Barra de Acción Principal
        action_bar = ctk.CTkFrame(self, fg_color="transparent")
        action_bar.pack(fill="x", padx=24, pady=(0, 10))

        self.generate_btn = PrimaryButton(
            action_bar,
            text="🔨 Forjar Proyecto y Ejecutar Comandos",
            height=44,
            command=self.start_generation
        )
        self.generate_btn.pack(side="left", fill="x", expand=True, padx=(0, 8))

        self.cancel_btn = DangerButton(
            action_bar,
            text="Detener",
            width=110,
            height=44,
            state="disabled",
            command=self._cancel_process
        )
        self.cancel_btn.pack(side="right")

        # 4. Terminal Técnica Forge
        self.terminal = TerminalBox(self, title="Terminal de Salida en Tiempo Real (Forge Stream)")
        self.terminal.pack(fill="both", expand=True, padx=24, pady=(0, 10))

        # 5. Tarjetas de Acciones Rápidas Post-Generación
        self.post_actions_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.post_actions_frame.pack(fill="x", padx=24, pady=(0, 8))
        self.post_actions_frame.columnconfigure(0, weight=1)
        self.post_actions_frame.columnconfigure(1, weight=1)
        self.post_actions_frame.columnconfigure(2, weight=1)

        self.card_folder = QuickActionCard(
            self.post_actions_frame,
            icon="📂",
            title="Abrir Carpeta",
            description="Explorar en explorador de archivos",
            command=self._open_project_folder
        )
        self.card_folder.grid(row=0, column=0, sticky="ew", padx=(0, 6))

        self.card_vscode = QuickActionCard(
            self.post_actions_frame,
            icon="💻",
            title="Abrir en VS Code",
            description="Iniciar editor de código en el proyecto",
            command=self._open_in_vscode
        )
        self.card_vscode.grid(row=0, column=1, sticky="ew", padx=3)

        self.card_zip = QuickActionCard(
            self.post_actions_frame,
            icon="📦",
            title="Descargar ZIP",
            description="Empaquetar código fuente",
            command=self._export_zip
        )
        self.card_zip.grid(row=0, column=2, sticky="ew", padx=(6, 0))

        # 6. Barra Inferior de Navegación
        nav_frame = ctk.CTkFrame(self, fg_color="transparent")
        nav_frame.pack(fill="x", padx=24, pady=(4, 16))

        self.prev_btn = SecondaryButton(
            nav_frame,
            text="🠔 Volver a Explorador npm",
            command=self.on_prev
        )
        self.prev_btn.pack(side="left")

        self.next_btn = PrimaryButton(
            nav_frame,
            text="Siguiente: Sincronización GitHub  ➔",
            height=40,
            command=self.on_next
        )
        self.next_btn.pack(side="right")

        self.refresh_summary()

    def refresh_summary(self):
        """Actualiza el resumen descriptivo del stack."""
        fe_name = FRONTEND_OPTIONS.get(self.state.frontend_key, {}).get("name", "Ninguno")
        be_name = BACKEND_OPTIONS.get(self.state.backend_key, {}).get("name", "Ninguno")
        db_name = DATABASE_ORM_OPTIONS.get(self.state.database_key, {}).get("name", "Ninguno")
        dest = Path(self.state.target_directory) / self.state.project_name if self.state.target_directory else self.state.project_name
        extra_count = len(self.state.custom_packages)

        summary_text = (
            f"• Proyecto: {self.state.project_name} | Destino: {dest}\n"
            f"• Frontend: {fe_name}\n"
            f"• Backend: {be_name} | DB/ORM: {db_name}\n"
            f"• Paquetes adicionales npm: {extra_count}"
        )
        self.summary_details.configure(text=summary_text)

    def start_generation(self):
        """Inicia el proceso de forja del proyecto."""
        if self.is_generating:
            return

        self.state.run_npm_install = self.npm_install_var.get()
        self.state.run_git_init = self.git_init_var.get()

        self.is_generating = True
        self.generate_btn.configure(state="disabled", text="⏳ Forjando Proyecto...")
        self.cancel_btn.configure(state="normal")
        if self.on_status_change:
            self.on_status_change("Generating")

        self.terminal.clear()
        self.terminal.append_log("════════════════════════════════════════════════════════════════\n", tag="muted")
        self.terminal.append_log(f"  [FORJA DE ARQUITECTURA]: {self.state.project_name}\n", tag="cmd", with_timestamp=True)
        self.terminal.append_log("════════════════════════════════════════════════════════════════\n\n", tag="muted")

        AsyncWorker.run(
            task_func=self._generation_worker,
            on_success=self._on_generation_finished,
            on_error=self._on_generation_error,
            tk_root=self
        )

    def _generation_worker(self) -> bool:
        self._safe_log("📂 Creando estructura de archivos y manifiesto...\n", with_timestamp=True)
        generator = ProjectGenerator(self.state)
        success, message, created_files = generator.generate_project()

        if not success:
            self._safe_log(f"❌ Error en generador: {message}\n", is_error=True, with_timestamp=True)
            return False

        self._safe_log(f"✅ Estructura ensamblada exitosamente ({len(created_files)} archivos creados):\n", tag="success", with_timestamp=True)
        for f in created_files[:8]:
            self._safe_log(f"   + {f}\n", tag="path")
        if len(created_files) > 8:
            self._safe_log(f"   ... y {len(created_files) - 8} archivos más.\n", tag="muted")

        project_dir = str(generator.project_path)

        # Git init
        if self.state.run_git_init:
            self._safe_log("\n📦 Inicializando repositorio Git local...\n", tag="cmd", with_timestamp=True)
            self.runner.execute_command_stream(["git", "init"], cwd=project_dir, on_line=self._safe_log)
            self.runner.execute_command_stream(["git", "add", "."], cwd=project_dir, on_line=self._safe_log)
            self.runner.execute_command_stream(["git", "commit", "-m", "Initial commit from Stacksmith Forge"], cwd=project_dir, on_line=self._safe_log)

        # npm install
        if self.state.run_npm_install:
            self._safe_log("\n📥 Instalando dependencias vía 'npm install'...\n", tag="cmd", with_timestamp=True)
            ret_code = self.runner.execute_command_stream(["npm", "install"], cwd=project_dir, on_line=self._safe_log)
            if ret_code != 0:
                self._safe_log(f"⚠️ 'npm install' terminó con advertencias o error (código {ret_code}).\n", tag="warning", with_timestamp=True)

        self._safe_log("\n✨ ¡PROYECTO FORJADO Y LISTO PARA DESARROLLAR! ✨\n", tag="success", with_timestamp=True)
        return True

    def _safe_log(self, text: str, is_error: bool = False, tag: Optional[str] = None, with_timestamp: bool = False):
        self.after(0, self.terminal.append_log, text, is_error, tag, with_timestamp)

    def _on_generation_finished(self, success: bool):
        self.is_generating = False
        self.generation_success = success
        self.generate_btn.configure(state="normal", text="🔨 Re-forjar Proyecto")
        self.cancel_btn.configure(state="disabled")

        if self.on_status_change:
            self.on_status_change("Ready" if success else "Failed")

    def _on_generation_error(self, error: Exception):
        self.is_generating = False
        self.generate_btn.configure(state="normal", text="🔨 Forjar Proyecto y Ejecutar")
        self.cancel_btn.configure(state="disabled")
        self.terminal.append_log(f"\n❌ Error fatal: {error}\n", is_error=True, with_timestamp=True)
        if self.on_status_change:
            self.on_status_change("Failed")

    def _cancel_process(self):
        self.runner.cancel_current_process()
        self.cancel_btn.configure(state="disabled")

    def _open_project_folder(self):
        project_dir = Path(self.state.target_directory) / self.state.project_name
        if project_dir.exists():
            if sys.platform == "win32":
                os.startfile(str(project_dir))
            elif sys.platform == "darwin":
                subprocess.Popen(["open", str(project_dir)])
            else:
                subprocess.Popen(["xdg-open", str(project_dir)])
        else:
            self.terminal.append_log("⚠️ Primero debes forjar el proyecto antes de abrirlo.\n", tag="warning")

    def _open_in_vscode(self):
        project_dir = Path(self.state.target_directory) / self.state.project_name
        if project_dir.exists():
            try:
                subprocess.Popen(["code", str(project_dir)], shell=True)
            except Exception as e:
                self.terminal.append_log(f"No se pudo abrir VS Code: {e}\n", is_error=True)
        else:
            self.terminal.append_log("⚠️ Primero debes forjar el proyecto antes de abrirlo en VS Code.\n", tag="warning")

    def _export_zip(self):
        project_dir = Path(self.state.target_directory) / self.state.project_name
        if project_dir.exists():
            zip_target = Path(self.state.target_directory) / f"{self.state.project_name}-archive"
            try:
                zip_path = shutil.make_archive(str(zip_target), 'zip', str(project_dir))
                self.terminal.append_log(f"📦 Archivo ZIP exportado exitosamente en: {zip_path}\n", tag="success", with_timestamp=True)
            except Exception as e:
                self.terminal.append_log(f"❌ Error exportando ZIP: {e}\n", is_error=True)
        else:
            self.terminal.append_log("⚠️ Primero debes forjar el proyecto antes de exportarlo en ZIP.\n", tag="warning")
