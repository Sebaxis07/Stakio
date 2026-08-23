"""
Vista de integración y sincronización con GitHub (Paso 4).
Adaptada al Sistema de Diseño Stacksmith Forge.
"""

from pathlib import Path
import customtkinter as ctk
from typing import Callable, Optional
from core.models import ProjectState
from core.github_client import GitHubClient
from core.runner import CommandRunner
from core.workers import AsyncWorker
from ui.components.terminal_box import TerminalBox
from ui.components.buttons import PrimaryButton, SecondaryButton
from theme.tokens import COLORS, RADIUS
from theme.typography import get_font
from theme.components import ENTRY_DEFAULT, SWITCH_DEFAULT


class GitHubView(ctk.CTkFrame):
    """Paso 4: Integración opcional para crear repositorios y sincronizar con GitHub."""

    def __init__(
        self,
        master,
        project_state: ProjectState,
        on_prev: Callable[[], None],
        on_status_change: Optional[Callable[[str], None]] = None,
        **kwargs
    ):
        super().__init__(master, fg_color="transparent", **kwargs)
        self.state = project_state
        self.on_prev = on_prev
        self.on_status_change = on_status_change

        self.github_client = GitHubClient()
        self.runner = CommandRunner()
        self.is_authenticated = False
        self.username = ""

        self._build_ui()

    def _build_ui(self):
        scroll_frame = ctk.CTkScrollableFrame(self, fg_color="transparent")
        scroll_frame.pack(fill="both", expand=True, padx=24, pady=12)

        # 1. Header del paso Forge
        header_frame = ctk.CTkFrame(scroll_frame, fg_color="transparent")
        header_frame.pack(fill="x", pady=(0, 16))

        title = ctk.CTkLabel(
            header_frame,
            text="4. Sincronización y Publicación en GitHub",
            font=get_font("h1"),
            text_color=COLORS["text_primary"]
        )
        title.pack(anchor="w")

        subtitle = ctk.CTkLabel(
            header_frame,
            text="Conecta un Personal Access Token (PAT) para crear el repositorio remoto y subir el commit inicial.",
            font=get_font("body"),
            text_color=COLORS["text_secondary"]
        )
        subtitle.pack(anchor="w", pady=(2, 0))

        # 2. Autenticación con Token
        auth_card = ctk.CTkFrame(
            scroll_frame,
            fg_color=COLORS["bg_surface"],
            corner_radius=RADIUS["lg"],
            border_width=1,
            border_color=COLORS["border_subtle"]
        )
        auth_card.pack(fill="x", pady=(0, 16))

        a_header = ctk.CTkFrame(auth_card, fg_color="transparent")
        a_header.pack(fill="x", padx=16, pady=(12, 6))
        ctk.CTkLabel(a_header, text="🔑 Autenticación (Personal Access Token)", font=get_font("body_medium"), text_color=COLORS["amber"]).pack(side="left")

        a_body = ctk.CTkFrame(auth_card, fg_color="transparent")
        a_body.pack(fill="x", padx=16, pady=(0, 14))

        ctk.CTkLabel(a_body, text="Ingresa tu GitHub PAT (permiso 'repo'):", font=get_font("small"), text_color=COLORS["text_secondary"]).pack(anchor="w", pady=(0, 4))

        token_row = ctk.CTkFrame(a_body, fg_color="transparent")
        token_row.pack(fill="x", pady=(0, 8))

        self.token_entry = ctk.CTkEntry(token_row, placeholder_text="ghp_xxxxxxxxxxxxxxxxxxxxxx", show="*", **ENTRY_DEFAULT)
        self.token_entry.pack(side="left", fill="x", expand=True, padx=(0, 8))

        self.verify_btn = PrimaryButton(
            token_row,
            text="Verificar Token",
            width=130,
            command=self._verify_token
        )
        self.verify_btn.pack(side="right")

        self.auth_status_label = ctk.CTkLabel(
            a_body,
            text="Sin autenticar. Requiere token con permisos de repositorio.",
            font=get_font("small"),
            text_color=COLORS["text_muted"]
        )
        self.auth_status_label.pack(anchor="w")

        # 3. Configuración del Repositorio Remoto
        repo_card = ctk.CTkFrame(
            scroll_frame,
            fg_color=COLORS["bg_surface"],
            corner_radius=RADIUS["lg"],
            border_width=1,
            border_color=COLORS["border_subtle"]
        )
        repo_card.pack(fill="x", pady=(0, 16))

        r_header = ctk.CTkFrame(repo_card, fg_color="transparent")
        r_header.pack(fill="x", padx=16, pady=(12, 6))
        ctk.CTkLabel(r_header, text="🚀 Creación del Repositorio", font=get_font("body_medium"), text_color=COLORS["text_primary"]).pack(side="left")

        r_body = ctk.CTkFrame(repo_card, fg_color="transparent")
        r_body.pack(fill="x", padx=16, pady=(0, 16))

        ctk.CTkLabel(r_body, text="Nombre del Repositorio:", font=get_font("small"), text_color=COLORS["text_secondary"]).pack(anchor="w", pady=(0, 2))
        self.repo_name_entry = ctk.CTkEntry(r_body, **ENTRY_DEFAULT)
        self.repo_name_entry.insert(0, self.state.project_name)
        self.repo_name_entry.pack(fill="x", pady=(0, 8))

        ctk.CTkLabel(r_body, text="Descripción del Repositorio:", font=get_font("small"), text_color=COLORS["text_secondary"]).pack(anchor="w", pady=(0, 2))
        self.repo_desc_entry = ctk.CTkEntry(r_body, **ENTRY_DEFAULT)
        self.repo_desc_entry.insert(0, f"Proyecto {self.state.project_name} full-stack con Stakio")
        self.repo_desc_entry.pack(fill="x", pady=(0, 10))

        self.is_private_var = ctk.BooleanVar(value=False)
        self.private_switch = ctk.CTkSwitch(
            r_body,
            text="Repositorio Privado (🔒)",
            variable=self.is_private_var,
            **SWITCH_DEFAULT
        )
        self.private_switch.pack(anchor="w", pady=(0, 14))

        self.create_repo_btn = PrimaryButton(
            r_body,
            text="🚀 Crear Repositorio y Subir Commit Inicial (git push)",
            height=42,
            command=self._create_and_push_repo
        )
        self.create_repo_btn.pack(fill="x")

        # 4. Terminal Forge para logs de Git
        self.terminal = TerminalBox(scroll_frame, title="Logs de GitHub y Git Remote (Forge Sync)", height=220)
        self.terminal.pack(fill="x", pady=(0, 16))

        # 5. Barra Inferior
        nav_frame = ctk.CTkFrame(scroll_frame, fg_color="transparent")
        nav_frame.pack(fill="x", pady=(0, 10))

        self.prev_btn = SecondaryButton(
            nav_frame,
            text="🠔 Volver a Forja",
            command=self.on_prev
        )
        self.prev_btn.pack(side="left")

    def _verify_token(self):
        token = self.token_entry.get().strip()
        if not token:
            self.auth_status_label.configure(text="Por favor ingresa un token válido.", text_color=COLORS["status_warning"])
            return

        self.github_client.set_token(token)
        self.auth_status_label.configure(text="Verificando token con GitHub API...", text_color=COLORS["cyan"])
        self.verify_btn.configure(state="disabled", text="Verificando...")

        AsyncWorker.run(
            task_func=self.github_client.verify_auth,
            on_success=self._on_auth_success,
            on_error=self._on_auth_error,
            tk_root=self
        )

    def _on_auth_success(self, result):
        is_valid, user_or_msg, user_data = result
        self.verify_btn.configure(state="normal", text="Verificar Token")

        if is_valid:
            self.is_authenticated = True
            self.username = user_or_msg
            self.state.github_token = self.token_entry.get().strip()
            self.auth_status_label.configure(
                text=f"✓ Autenticado como: @{self.username} ({user_data.get('name', '')})",
                text_color=COLORS["status_success"]
            )
            self.terminal.append_log(f"✅ Conexión establecida con GitHub para @{self.username}\n", tag="success", with_timestamp=True)
        else:
            self.is_authenticated = False
            self.auth_status_label.configure(text=f"❌ {user_or_msg}", text_color=COLORS["status_error"])

    def _on_auth_error(self, error: Exception):
        self.verify_btn.configure(state="normal", text="Verificar Token")
        self.auth_status_label.configure(text=f"Error: {error}", text_color=COLORS["status_error"])

    def _create_and_push_repo(self):
        if not self.is_authenticated:
            self.terminal.append_log("⚠️ Primero debes ingresar y verificar tu Token de GitHub.\n", tag="warning", with_timestamp=True)
            return

        repo_name = self.repo_name_entry.get().strip() or self.state.project_name
        description = self.repo_desc_entry.get().strip()
        is_private = self.is_private_var.get()

        project_dir = Path(self.state.target_directory) / self.state.project_name
        if not project_dir.exists():
            self.terminal.append_log("❌ Error: Debes forjar el proyecto en el paso anterior antes de subirlo.\n", is_error=True, with_timestamp=True)
            return

        self.create_repo_btn.configure(state="disabled", text="⏳ Creando y Subiendo...")
        self.terminal.append_log(f"🚀 Creando repositorio '{repo_name}' en GitHub...\n", tag="cmd", with_timestamp=True)

        AsyncWorker.run(
            task_func=lambda: self._sync_github_worker(repo_name, description, is_private, str(project_dir)),
            on_success=lambda res: self.create_repo_btn.configure(state="normal", text="🚀 Crear Repositorio y Subir Commit Inicial (git push)"),
            on_error=lambda err: self.create_repo_btn.configure(state="normal", text="🚀 Crear Repositorio y Subir Commit Inicial (git push)"),
            tk_root=self
        )

    def _sync_github_worker(self, repo_name: str, description: str, is_private: bool, project_dir: str):
        success, message, clone_url = self.github_client.create_repository(
            name=repo_name,
            description=description,
            private=is_private
        )

        if not success or not clone_url:
            self.after(0, self.terminal.append_log, f"❌ {message}\n", True, "error", True)
            return

        self.after(0, self.terminal.append_log, f"✅ {message}\n", False, "success", True)
        self.after(0, self.terminal.append_log, f"🔗 URL Remota: {clone_url}\n", False, "cmd", True)

        token = self.github_client.token
        authed_clone_url = clone_url.replace("https://", f"https://{token}@")

        def _log(line, err):
            sanitized = line.replace(token, "******") if token else line
            self.after(0, self.terminal.append_log, sanitized, err)

        self.runner.execute_command_stream(["git", "branch", "-M", "main"], cwd=project_dir, on_line=_log)
        self.runner.execute_command_stream(["git", "remote", "remove", "origin"], cwd=project_dir, on_line=_log)
        self.runner.execute_command_stream(["git", "remote", "add", "origin", authed_clone_url], cwd=project_dir, on_line=_log)
        self.runner.execute_command_stream(["git", "push", "-u", "origin", "main"], cwd=project_dir, on_line=_log)

        self.after(0, self.terminal.append_log, "\n🎉 ¡Repositorio publicado exitosamente en GitHub!\n", False, "success", True)
        if self.on_status_change:
            self.after(0, self.on_status_change, "Published")
