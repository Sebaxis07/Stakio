"""
Badges y componentes de estado visual para el Sistema de Diseño Stacksmith Forge.
"""

import customtkinter as ctk
from typing import Optional
from theme.tokens import COLORS, RADIUS
from theme.typography import get_font


class ProjectStatusBadge(ctk.CTkFrame):
    """Badge de estado del ciclo de vida del proyecto (Draft, Ready, Generating, Published, Failed)."""

    STATUS_CONFIG = {
        "Draft": {"color": COLORS["text_muted"], "bg": COLORS["bg_surface_elevated"], "icon": "📝", "label": "Draft"},
        "Validating": {"color": COLORS["cyan"], "bg": COLORS["cyan_soft"], "icon": "🔍", "label": "Validating"},
        "Ready": {"color": COLORS["emerald"], "bg": "#0E382B", "icon": "✓", "label": "Ready to Build"},
        "Generating": {"color": COLORS["amber"], "bg": COLORS["amber_soft"], "icon": "🔨", "label": "Generating..."},
        "Published": {"color": COLORS["status_success"], "bg": "#0E382B", "icon": "🚀", "label": "Published"},
        "Failed": {"color": COLORS["status_error"], "bg": "#4A1A24", "icon": "✕", "label": "Failed"}
    }

    def __init__(self, master, initial_status: str = "Draft", **kwargs):
        super().__init__(
            master,
            corner_radius=RADIUS["pill"],
            fg_color=COLORS["bg_surface_elevated"],
            border_width=1,
            border_color=COLORS["border_default"],
            **kwargs
        )
        self.current_status = initial_status

        self.label = ctk.CTkLabel(
            self,
            text="",
            font=get_font("caption"),
            padx=10,
            pady=3
        )
        self.label.pack()
        self.set_status(initial_status)

    def set_status(self, status: str):
        """Actualiza el estado visual del badge."""
        self.current_status = status
        config = self.STATUS_CONFIG.get(status, self.STATUS_CONFIG["Draft"])

        self.configure(fg_color=config["bg"], border_color=config["color"])
        self.label.configure(
            text=f"{config['icon']}  {config['label']}",
            text_color=config["color"]
        )


class HealthBadge(ctk.CTkFrame):
    """Badge indicador de salud para paquetes npm con 5 niveles."""

    HEALTH_LEVELS = {
        "healthy": {"color": COLORS["health_healthy"], "label": "Healthy", "icon": "●"},
        "good": {"color": COLORS["health_good"], "label": "Good", "icon": "●"},
        "review": {"color": COLORS["health_review"], "label": "Review", "icon": "▲"},
        "risk": {"color": COLORS["health_risk"], "label": "Risk", "icon": "⚠️"},
        "critical": {"color": COLORS["health_critical"], "label": "Critical", "icon": "✕"}
    }

    def __init__(self, master, level: str = "healthy", **kwargs):
        super().__init__(
            master,
            corner_radius=RADIUS["sm"],
            fg_color=COLORS["bg_surface_elevated"],
            border_width=1,
            border_color=COLORS["border_subtle"],
            **kwargs
        )
        config = self.HEALTH_LEVELS.get(level.lower(), self.HEALTH_LEVELS["healthy"])

        self.label = ctk.CTkLabel(
            self,
            text=f"{config['icon']} {config['label']}",
            font=get_font("caption"),
            text_color=config["color"],
            padx=6,
            pady=1
        )
        self.label.pack()


class StatusPill(ctk.CTkFrame):
    """Píldora de estado genérica con color y texto personalizable."""

    def __init__(self, master, text: str, text_color: str, bg_color: Optional[str] = None, border_color: Optional[str] = None, **kwargs):
        border_args = {}
        if border_color:
            border_args["border_width"] = 1
            border_args["border_color"] = border_color
        else:
            border_args["border_width"] = 0

        super().__init__(
            master,
            corner_radius=RADIUS["pill"],
            fg_color=bg_color or COLORS["bg_surface_elevated"],
            **border_args,
            **kwargs
        )
        self.label = ctk.CTkLabel(
            self,
            text=text,
            font=get_font("caption"),
            text_color=text_color,
            padx=8,
            pady=2
        )
        self.label.pack()
