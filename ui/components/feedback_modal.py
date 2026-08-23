"""
Modal de Feedback y Reporte de Errores para Stakio.
Permite reportar issues en GitHub o enviar feedback directo a través de formulario local.
"""

import os
import json
import webbrowser
import platform
from datetime import datetime
from pathlib import Path
import customtkinter as ctk
from theme.tokens import COLORS, RADIUS
from theme.typography import get_font
from theme.components import ENTRY_DEFAULT
from ui.components.buttons import PrimaryButton, SecondaryButton


class FeedbackModal(ctk.CTkToplevel):
    """Ventana modal para feedback, reporte de bugs y sugerencias."""

    def __init__(self, master=None, **kwargs):
        super().__init__(master, **kwargs)

        self.title("Enviar Feedback & Reportar Problemas · Stakio")
        self.geometry("580x560")
        self.minsize(520, 500)
        self.configure(fg_color=COLORS["bg_app"])

        self.transient(master)
        self.grab_set()

        self._build_ui()

    def _build_ui(self):
        # 1. Header
        header = ctk.CTkFrame(self, fg_color=COLORS["bg_sidebar"], height=60, corner_radius=0)
        header.pack(fill="x")

        h_inner = ctk.CTkFrame(header, fg_color="transparent")
        h_inner.pack(fill="both", expand=True, padx=20, pady=12)

        ctk.CTkLabel(
            h_inner,
            text="💬 Centro de Feedback & Reportes",
            font=get_font("h2"),
            text_color=COLORS["text_primary"]
        ).pack(side="left")

        # 2. Contenido Scrollable
        scroll = ctk.CTkScrollableFrame(self, fg_color="transparent")
        scroll.pack(fill="both", expand=True, padx=20, pady=14)

        # Canal A: GitHub Issues
        gh_card = ctk.CTkFrame(
            scroll,
            fg_color=COLORS["bg_surface"],
            corner_radius=RADIUS["lg"],
            border_width=1,
            border_color=COLORS["border_subtle"]
        )
        gh_card.pack(fill="x", pady=(0, 14))

        gh_inner = ctk.CTkFrame(gh_card, fg_color="transparent")
        gh_inner.pack(fill="x", padx=16, pady=14)

        ctk.CTkLabel(
            gh_inner,
            text="🐞 Canal Oficial: GitHub Issues",
            font=get_font("body_medium"),
            text_color=COLORS["cyan"]
        ).pack(anchor="w", pady=(0, 2))

        ctk.CTkLabel(
            gh_inner,
            text="Para desarrolladores. Reporta bugs públicos o solicita nuevas plantillas:",
            font=get_font("small"),
            text_color=COLORS["text_secondary"]
        ).pack(anchor="w", pady=(0, 10))

        gh_btn = SecondaryButton(
            gh_inner,
            text="Abrir GitHub Issues en el Navegador ➔",
            height=34,
            command=self._open_github_issues
        )
        gh_btn.pack(fill="x")

        # Canal B: Formulario Integrado
        form_card = ctk.CTkFrame(
            scroll,
            fg_color=COLORS["bg_surface"],
            corner_radius=RADIUS["lg"],
            border_width=1,
            border_color=COLORS["border_subtle"]
        )
        form_card.pack(fill="x", pady=(0, 10))

        f_inner = ctk.CTkFrame(form_card, fg_color="transparent")
        f_inner.pack(fill="x", padx=16, pady=14)

        ctk.CTkLabel(
            f_inner,
            text="✉️ Formulario Rápido Integrado",
            font=get_font("body_medium"),
            text_color=COLORS["amber"]
        ).pack(anchor="w", pady=(0, 8))

        # Selector de Tipo
        ctk.CTkLabel(f_inner, text="Tipo de mensaje:", font=get_font("small"), text_color=COLORS["text_secondary"]).pack(anchor="w", pady=(0, 2))
        self.type_menu = ctk.CTkOptionMenu(
            f_inner,
            values=["🐛 Error / Bug", "💡 Sugerencia / Idea de Stack", "⭐ Felicitación / Comentario"],
            fg_color=COLORS["bg_surface_elevated"],
            button_color=COLORS["border_default"],
            dropdown_fg_color=COLORS["bg_surface_elevated"],
            dropdown_hover_color=COLORS["bg_surface_hover"],
            dropdown_text_color=COLORS["text_primary"],
            text_color=COLORS["text_primary"],
            font=get_font("small"),
            height=32,
            corner_radius=RADIUS["md"]
        )
        self.type_menu.pack(fill="x", pady=(0, 10))

        # Área de Texto
        ctk.CTkLabel(f_inner, text="Mensaje o descripción del problema:", font=get_font("small"), text_color=COLORS["text_secondary"]).pack(anchor="w", pady=(0, 2))
        self.msg_textbox = ctk.CTkTextbox(
            f_inner,
            height=90,
            fg_color=COLORS["bg_surface_elevated"],
            border_width=1,
            border_color=COLORS["border_default"],
            corner_radius=RADIUS["md"],
            font=get_font("body")
        )
        self.msg_textbox.pack(fill="x", pady=(0, 10))

        # Checkbox de Diagnóstico
        self.attach_logs_var = ctk.BooleanVar(value=True)
        ctk.CTkCheckBox(
            f_inner,
            text="Adjuntar diagnóstico del sistema (SO, Python version)",
            variable=self.attach_logs_var,
            font=get_font("small"),
            text_color=COLORS["text_secondary"],
            fg_color=COLORS["primary"],
            hover_color=COLORS["primary_hover"]
        ).pack(anchor="w", pady=(0, 12))

        # Estado de envío
        self.status_lbl = ctk.CTkLabel(f_inner, text="", font=get_font("small"))
        self.status_lbl.pack(anchor="w", pady=(0, 6))

        # Botón Enviar
        self.send_btn = PrimaryButton(
            f_inner,
            text="✉️ Guardar y Enviar Feedback",
            height=36,
            command=self._handle_submit_feedback
        )
        self.send_btn.pack(fill="x")

        # 3. Footer
        footer = ctk.CTkFrame(self, fg_color=COLORS["bg_sidebar"], height=46, corner_radius=0)
        footer.pack(fill="x", side="bottom")

        close_btn = SecondaryButton(footer, text="Cerrar", width=90, height=30, command=self.destroy)
        close_btn.pack(side="right", padx=16, pady=8)

    def _open_github_issues(self):
        webbrowser.open("https://github.com/stakio-app/stakio/issues/new")

    def _handle_submit_feedback(self):
        text = self.msg_textbox.get("1.0", "end").strip()
        if not text:
            self.status_lbl.configure(text="Por favor escribe un mensaje antes de enviar.", text_color=COLORS["status_warning"])
            return

        feedback_entry = {
            "timestamp": datetime.now().isoformat(),
            "type": self.type_menu.get(),
            "message": text,
            "system_info": {
                "os": platform.platform(),
                "python": platform.python_version()
            } if self.attach_logs_var.get() else None
        }

        # Guardar en logs/feedback.json localmente de forma segura
        try:
            logs_dir = Path(__file__).resolve().parent.parent.parent / "logs"
            logs_dir.mkdir(exist_ok=True)
            feedback_file = logs_dir / "feedback.json"

            data = []
            if feedback_file.exists():
                try:
                    with open(feedback_file, "r", encoding="utf-8") as f:
                        data = json.load(f)
                except Exception:
                    data = []

            data.append(feedback_entry)
            with open(feedback_file, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=2, ensure_ascii=False)

            self.msg_textbox.delete("1.0", "end")
            self.status_lbl.configure(text="✓ ¡Muchas gracias! Tu feedback ha sido registrado exitosamente.", text_color=COLORS["status_success"])
            self.send_btn.configure(state="disabled")

        except Exception as e:
            self.status_lbl.configure(text=f"Error registrando feedback: {e}", text_color=COLORS["status_error"])
