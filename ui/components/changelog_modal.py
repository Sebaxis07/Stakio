"""
Modal de Novedades y Notas de Versión (Changelog) para Stakio.
Lee y renderiza la información de lanzamientos directamente desde config/changelog.json.
"""

import json
from pathlib import Path
import customtkinter as ctk
from typing import Optional, List, Dict, Any
from theme.tokens import COLORS, RADIUS
from theme.typography import get_font
from ui.components.buttons import PrimaryButton


class ChangelogModal(ctk.CTkToplevel):
    """Ventana modal con el historial de versiones y notas de parche de Stakio."""

    def __init__(self, master=None, **kwargs):
        super().__init__(master, **kwargs)

        self.title("Novedades y Notas de Versión · Stakio")
        self.geometry("620x560")
        self.minsize(540, 460)
        self.configure(fg_color=COLORS["bg_app"])

        # Hacer modal
        self.transient(master)
        self.grab_set()

        self.changelog_data = self._load_changelog()
        self._build_ui()

    def _load_changelog(self) -> List[Dict[str, Any]]:
        changelog_path = Path(__file__).resolve().parent.parent.parent / "config" / "changelog.json"
        if changelog_path.exists():
            try:
                with open(changelog_path, "r", encoding="utf-8") as f:
                    return json.load(f)
            except Exception as e:
                print(f"[ChangelogModal] Error leyendo changelog.json: {e}")
        return []

    def _build_ui(self):
        # 1. Header
        header = ctk.CTkFrame(self, fg_color=COLORS["bg_sidebar"], height=60, corner_radius=0)
        header.pack(fill="x")

        h_inner = ctk.CTkFrame(header, fg_color="transparent")
        h_inner.pack(fill="both", expand=True, padx=20, pady=12)

        ctk.CTkLabel(
            h_inner,
            text="🚀 Novedades y Notas de Versión",
            font=get_font("h2"),
            text_color=COLORS["text_primary"]
        ).pack(side="left")

        # 2. Contenido Scrollable
        scroll = ctk.CTkScrollableFrame(self, fg_color="transparent")
        scroll.pack(fill="both", expand=True, padx=20, pady=16)

        if not self.changelog_data:
            empty_lbl = ctk.CTkLabel(
                scroll,
                text="No se encontraron notas de versión disponibles.",
                font=get_font("body"),
                text_color=COLORS["text_muted"]
            )
            empty_lbl.pack(pady=40)
        else:
            for release in self.changelog_data:
                self._render_release_card(scroll, release)

        # 3. Footer con botón de cerrar
        footer = ctk.CTkFrame(self, fg_color=COLORS["bg_sidebar"], height=50, corner_radius=0)
        footer.pack(fill="x", side="bottom")

        close_btn = PrimaryButton(
            footer,
            text="Entendido",
            width=110,
            height=32,
            command=self.destroy
        )
        close_btn.pack(side="right", padx=20, pady=10)

    def _render_release_card(self, parent, release: Dict[str, Any]):
        card = ctk.CTkFrame(
            parent,
            fg_color=COLORS["bg_surface"],
            corner_radius=RADIUS["lg"],
            border_width=1,
            border_color=COLORS["border_subtle"]
        )
        card.pack(fill="x", pady=(0, 14))

        # Encabezado de la versión
        top_row = ctk.CTkFrame(card, fg_color="transparent")
        top_row.pack(fill="x", padx=16, pady=(14, 8))

        ver_pill = ctk.CTkLabel(
            top_row,
            text=f"v{release.get('version', '1.0.0')}",
            font=get_font("body_medium"),
            text_color=COLORS["cyan"],
            fg_color=COLORS["cyan_soft"],
            corner_radius=RADIUS["sm"],
            padx=10,
            pady=2
        )
        ver_pill.pack(side="left")

        date_lbl = ctk.CTkLabel(
            top_row,
            text=release.get("date", ""),
            font=get_font("small"),
            text_color=COLORS["text_muted"]
        )
        date_lbl.pack(side="left", padx=(10, 0))

        # Título del lanzamiento
        if "title" in release:
            ctk.CTkLabel(
                card,
                text=release["title"],
                font=get_font("body_medium"),
                text_color=COLORS["text_primary"]
            ).pack(anchor="w", padx=16, pady=(0, 10))

        # Lista de puntos destacados
        for item in release.get("highlights", []):
            item_row = ctk.CTkFrame(card, fg_color="transparent")
            item_row.pack(fill="x", padx=16, pady=4)

            # Badge de tipo (Nuevo, Mejora, Fix, Seguridad)
            tag_color = COLORS["cyan"]
            if item.get("type") == "improvement":
                tag_color = COLORS["amber"]
            elif item.get("type") == "fix":
                tag_color = COLORS["status_error"]
            elif item.get("type") == "security":
                tag_color = COLORS["emerald"]

            tag_lbl = ctk.CTkLabel(
                item_row,
                text=item.get("tag", "•"),
                font=get_font("caption"),
                text_color=tag_color,
                fg_color=COLORS["bg_surface_elevated"],
                corner_radius=RADIUS["sm"],
                padx=6,
                pady=1
            )
            tag_lbl.pack(side="left", anchor="n", pady=2)

            text_frame = ctk.CTkFrame(item_row, fg_color="transparent")
            text_frame.pack(side="left", fill="x", expand=True, padx=(8, 0))

            ctk.CTkLabel(
                text_frame,
                text=item.get("title", ""),
                font=get_font("body_medium"),
                text_color=COLORS["text_primary"]
            ).pack(anchor="w")

            ctk.CTkLabel(
                text_frame,
                text=item.get("description", ""),
                font=get_font("small"),
                text_color=COLORS["text_secondary"],
                wraplength=480,
                justify="left"
            ).pack(anchor="w", pady=(1, 4))
