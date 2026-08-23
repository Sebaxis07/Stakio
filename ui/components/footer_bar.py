"""
Barra inferior de estado y pie de página (FooterBar) para Stakio.
Incluye indicador de versión/changelog, enlace directo a GitHub y centro de feedback.
"""

import webbrowser
import customtkinter as ctk
from config.constants import APP_VERSION
from theme.tokens import COLORS, RADIUS
from theme.typography import get_font
from ui.components.changelog_modal import ChangelogModal
from ui.components.feedback_modal import FeedbackModal


class FooterBar(ctk.CTkFrame):
    """Barra inferior con versión, novedades, enlace a GitHub y feedback."""

    def __init__(self, master, **kwargs):
        super().__init__(
            master,
            height=32,
            fg_color=COLORS["bg_sidebar"],
            border_width=1,
            border_color=COLORS["border_subtle"],
            corner_radius=0,
            **kwargs
        )
        self._build_ui()

    def _build_ui(self):
        # Lado Izquierdo: Versión y Novedades
        left_frame = ctk.CTkFrame(self, fg_color="transparent")
        left_frame.pack(side="left", fill="y", padx=14)

        self.changelog_btn = ctk.CTkButton(
            left_frame,
            text=f"v{APP_VERSION} · Novedades",
            font=get_font("caption"),
            text_color=COLORS["cyan"],
            fg_color="transparent",
            hover_color=COLORS["bg_surface_elevated"],
            height=24,
            corner_radius=RADIUS["sm"],
            command=self._open_changelog
        )
        self.changelog_btn.pack(side="left")

        # Separador central
        sep = ctk.CTkLabel(self, text="|", font=get_font("caption"), text_color=COLORS["border_strong"])
        sep.pack(side="left", padx=6)

        # Enlace a GitHub
        self.github_btn = ctk.CTkButton(
            self,
            text="⭐ GitHub",
            font=get_font("caption"),
            text_color=COLORS["text_secondary"],
            fg_color="transparent",
            hover_color=COLORS["bg_surface_elevated"],
            height=24,
            corner_radius=RADIUS["sm"],
            command=self._open_github
        )
        self.github_btn.pack(side="left")

        # Lado Derecho: Enviar Feedback
        right_frame = ctk.CTkFrame(self, fg_color="transparent")
        right_frame.pack(side="right", fill="y", padx=14)

        self.feedback_btn = ctk.CTkButton(
            right_frame,
            text="💬 Enviar Feedback",
            font=get_font("caption"),
            text_color=COLORS["amber"],
            fg_color="transparent",
            hover_color=COLORS["bg_surface_elevated"],
            height=24,
            corner_radius=RADIUS["sm"],
            command=self._open_feedback
        )
        self.feedback_btn.pack(side="right")

    def _open_changelog(self):
        ChangelogModal(self.winfo_toplevel())

    def _open_github(self):
        webbrowser.open("https://github.com/stakio-app/stakio")

    def _open_feedback(self):
        FeedbackModal(self.winfo_toplevel())
