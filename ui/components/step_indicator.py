"""
Barra lateral de navegación (Sidebar) del Sistema de Diseño Stacksmith Forge.
Incluye el logotipo oficial, indicador vertical activo cian de 3px y tipografía Inter.
"""

from pathlib import Path
from PIL import Image
import customtkinter as ctk
from typing import List, Callable, Dict, Any, Optional
from theme.tokens import COLORS, RADIUS
from theme.typography import get_font


class StepIndicator(ctk.CTkFrame):
    """Barra lateral técnica con forja de arquitectura y navegación modular."""

    def __init__(
        self,
        master,
        steps: List[Dict[str, str]],
        current_step: int = 0,
        on_step_change: Optional[Callable[[int], None]] = None,
        **kwargs
    ):
        super().__init__(
            master,
            fg_color=COLORS["bg_sidebar"],
            width=245,
            corner_radius=0,
            border_width=1,
            border_color=COLORS["border_subtle"],
            **kwargs
        )
        self.steps = steps
        self.current_step = current_step
        self.on_step_change = on_step_change
        self.step_containers: List[ctk.CTkFrame] = []
        self.step_indicators: List[ctk.CTkFrame] = []
        self.step_labels: List[ctk.CTkLabel] = []

        self._logo_image = self._load_logo_image()
        self._build_ui()

    def _load_logo_image(self) -> Optional[ctk.CTkImage]:
        """Carga el archivo de logo desde la carpeta Logo si existe."""
        possible_paths = [
            Path(__file__).resolve().parent.parent.parent / "Logo" / "Logo.png",
            Path(__file__).resolve().parent.parent.parent / "logo" / "Logo.png",
            Path(__file__).resolve().parent.parent.parent / "logo" / "logo.png"
        ]
        for p in possible_paths:
            if p.exists():
                try:
                    pil_img = Image.open(p)
                    return ctk.CTkImage(light_image=pil_img, dark_image=pil_img, size=(38, 38))
                except Exception as e:
                    print(f"[StepIndicator] Error cargando logo: {e}")
        return None

    def _build_ui(self):
        # 1. Brand / Header de la Forja
        brand_frame = ctk.CTkFrame(self, fg_color="transparent")
        brand_frame.pack(fill="x", padx=16, pady=(20, 20))

        logo_row = ctk.CTkFrame(brand_frame, fg_color="transparent")
        logo_row.pack(fill="x")

        if self._logo_image:
            logo_widget = ctk.CTkLabel(logo_row, image=self._logo_image, text="")
            logo_widget.pack(side="left", padx=(0, 10))
        else:
            forge_icon = ctk.CTkLabel(logo_row, text="⚡", font=ctk.CTkFont(size=24), text_color=COLORS["cyan"])
            forge_icon.pack(side="left", padx=(0, 10))

        text_col = ctk.CTkFrame(logo_row, fg_color="transparent")
        text_col.pack(side="left", fill="both", expand=True)

        app_title = ctk.CTkLabel(
            text_col,
            text="Stakio",
            font=get_font("h2"),
            text_color=COLORS["text_primary"],
            anchor="w"
        )
        app_title.pack(fill="x")

        app_sub = ctk.CTkLabel(
            text_col,
            text="Stacksmith Forge",
            font=get_font("caption"),
            text_color=COLORS["cyan"],
            anchor="w"
        )
        app_sub.pack(fill="x")

        # Separador sutil
        sep = ctk.CTkFrame(self, height=1, fg_color=COLORS["border_subtle"])
        sep.pack(fill="x", padx=16, pady=(0, 16))

        # 2. Navegación por Pasos / Módulos
        nav_container = ctk.CTkFrame(self, fg_color="transparent")
        nav_container.pack(fill="both", expand=True, padx=8)

        for idx, step in enumerate(self.steps):
            is_active = (idx == self.current_step)

            # Contenedor de la fila
            row = ctk.CTkFrame(
                nav_container,
                fg_color=COLORS["bg_surface_elevated"] if is_active else "transparent",
                corner_radius=RADIUS["md"],
                height=44
            )
            row.pack(fill="x", pady=3)
            self.step_containers.append(row)

            # Línea indicadora vertical izquierda de 3px
            ind = ctk.CTkFrame(
                row,
                width=3,
                height=26,
                fg_color=COLORS["cyan"] if is_active else "transparent",
                corner_radius=1
            )
            ind.pack(side="left", padx=(4, 8), pady=8)
            self.step_indicators.append(ind)

            # Icono + Título
            label_text = f" {step.get('icon', '•')}  {step['title']}"
            lbl = ctk.CTkLabel(
                row,
                text=label_text,
                font=get_font("body_medium" if is_active else "body"),
                text_color=COLORS["text_primary"] if is_active else COLORS["text_secondary"],
                anchor="w"
            )
            lbl.pack(side="left", fill="both", expand=True, pady=6)
            self.step_labels.append(lbl)

            # Eventos de click y hover
            self._bind_row_events(row, ind, lbl, idx)

        # 3. Footer Informativo de la Forja
        footer_frame = ctk.CTkFrame(self, fg_color=COLORS["bg_surface"], corner_radius=RADIUS["md"], border_width=1, border_color=COLORS["border_subtle"])
        footer_frame.pack(side="bottom", fill="x", padx=12, pady=16)

        ctk.CTkLabel(
            footer_frame,
            text="🔨 Forja de Arquitectura",
            font=get_font("caption"),
            text_color=COLORS["amber"],
            anchor="w"
        ).pack(fill="x", padx=10, pady=(8, 2))

        ctk.CTkLabel(
            footer_frame,
            text="Compositor modular con validación semántica en tiempo real.",
            font=get_font("small"),
            text_color=COLORS["text_muted"],
            wraplength=190,
            justify="left"
        ).pack(fill="x", padx=10, pady=(0, 8))

    def _bind_row_events(self, row: ctk.CTkFrame, ind: ctk.CTkFrame, lbl: ctk.CTkLabel, idx: int):
        for w in (row, ind, lbl):
            w.bind("<Button-1>", lambda e, i=idx: self.select_step(i))
            w.bind("<Enter>", lambda e, i=idx: self._on_hover_enter(i))
            w.bind("<Leave>", lambda e, i=idx: self._on_hover_leave(i))

    def _on_hover_enter(self, idx: int):
        if idx != self.current_step:
            self.step_containers[idx].configure(fg_color=COLORS["bg_surface_hover"])
            self.step_labels[idx].configure(text_color=COLORS["text_primary"])

    def _on_hover_leave(self, idx: int):
        if idx != self.current_step:
            self.step_containers[idx].configure(fg_color="transparent")
            self.step_labels[idx].configure(text_color=COLORS["text_secondary"])

    def select_step(self, step_idx: int):
        """Cambia el paso activo y actualiza los estilos visuales de la barra."""
        if 0 <= step_idx < len(self.steps):
            self.current_step = step_idx
            for idx in range(len(self.steps)):
                is_active = (idx == step_idx)
                self.step_containers[idx].configure(
                    fg_color=COLORS["bg_surface_elevated"] if is_active else "transparent"
                )
                self.step_indicators[idx].configure(
                    fg_color=COLORS["cyan"] if is_active else "transparent"
                )
                self.step_labels[idx].configure(
                    text_color=COLORS["text_primary"] if is_active else COLORS["text_secondary"],
                    font=get_font("body_medium" if is_active else "body")
                )

            if self.on_step_change:
                self.on_step_change(step_idx)
