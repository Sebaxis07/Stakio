"""
Definición de estilos de componentes y configuraciones de widgets para CustomTkinter.
Basado en los tokens y principios del Sistema de Diseño Stacksmith Forge.
"""

from typing import Dict, Any
from theme.tokens import COLORS, RADIUS, SPACING
from theme.typography import get_font

# Estilo para Botón Primario (Generar, Crear Repo, Confirmar)
BUTTON_PRIMARY: Dict[str, Any] = {
    "fg_color": COLORS["primary"],
    "hover_color": COLORS["primary_hover"],
    "text_color": COLORS["text_on_accent"],
    "corner_radius": RADIUS["md"],
    "height": 38,
    "font": get_font("body_medium")
}

# Estilo para Botón Secundario (Cancelar, Ver detalles, Volver)
BUTTON_SECONDARY: Dict[str, Any] = {
    "fg_color": COLORS["bg_surface_elevated"],
    "hover_color": COLORS["bg_surface_hover"],
    "border_width": 1,
    "border_color": COLORS["border_default"],
    "text_color": COLORS["text_primary"],
    "corner_radius": RADIUS["md"],
    "height": 38,
    "font": get_font("body")
}

# Estilo para Botón de Peligro / Destructivo
BUTTON_DANGER: Dict[str, Any] = {
    "fg_color": "#5A2432",
    "hover_color": "#743044",
    "border_width": 1,
    "border_color": COLORS["status_error"],
    "text_color": COLORS["text_primary"],
    "corner_radius": RADIUS["md"],
    "height": 38,
    "font": get_font("body_medium")
}

# Estilo para Tarjetas de Acción Rápida (Descargar ZIP, Abrir en VS Code, etc.)
BUTTON_QUICK_ACTION: Dict[str, Any] = {
    "fg_color": COLORS["bg_surface"],
    "hover_color": COLORS["bg_surface_hover"],
    "border_width": 1,
    "border_color": COLORS["border_default"],
    "text_color": COLORS["text_primary"],
    "corner_radius": RADIUS["lg"],
    "height": 48
}

# Estilo para Campos de Entrada de Texto
ENTRY_DEFAULT: Dict[str, Any] = {
    "fg_color": COLORS["bg_input"],
    "border_color": COLORS["border_default"],
    "text_color": COLORS["text_primary"],
    "placeholder_text_color": COLORS["text_muted"],
    "border_width": 1,
    "corner_radius": RADIUS["md"],
    "height": 38,
    "font": get_font("body")
}

# Estilo para Tarjetas Base
CARD_SURFACE: Dict[str, Any] = {
    "fg_color": COLORS["bg_surface"],
    "border_color": COLORS["border_subtle"],
    "border_width": 1,
    "corner_radius": RADIUS["lg"]
}

# Estilo para Tarjetas Elevadas
CARD_ELEVATED: Dict[str, Any] = {
    "fg_color": COLORS["bg_surface_elevated"],
    "border_color": COLORS["border_default"],
    "border_width": 1,
    "corner_radius": RADIUS["lg"]
}

# Estilo para Tarjetas Activas / Seleccionadas
CARD_ACTIVE: Dict[str, Any] = {
    "fg_color": COLORS["bg_surface_active"],
    "border_color": COLORS["cyan"],
    "border_width": 1,
    "corner_radius": RADIUS["lg"]
}

# Estilo para Switch
SWITCH_DEFAULT: Dict[str, Any] = {
    "fg_color": "#304761",
    "progress_color": COLORS["emerald"],
    "button_color": "#F8FAFC",
    "button_hover_color": "#FFFFFF",
    "font": get_font("body"),
    "text_color": COLORS["text_primary"]
}

# Estilo para Checkbox
CHECKBOX_DEFAULT: Dict[str, Any] = {
    "fg_color": COLORS["primary"],
    "hover_color": COLORS["primary_hover"],
    "border_color": COLORS["border_strong"],
    "checkmark_color": "#FFFFFF",
    "corner_radius": RADIUS["sm"],
    "font": get_font("body"),
    "text_color": COLORS["text_primary"]
}

# Estilo para Terminal
TERMINAL_STYLE: Dict[str, Any] = {
    "fg_color": COLORS["bg_terminal"],
    "text_color": COLORS["text_code"],
    "corner_radius": RADIUS["lg"],
    "font": get_font("code", mono=True)
}
