"""
Tokens de color, espaciado, radios y efectos del Sistema de Diseño Stacksmith Forge.
Fuente única de verdad visual para la aplicación.
"""

from typing import Dict, Any

# Tokens de color oficiales
COLORS: Dict[str, str] = {
    # Fondos
    "bg_app": "#0B1120",
    "bg_sidebar": "#0F172A",
    "bg_surface": "#111C2E",
    "bg_surface_elevated": "#16243A",
    "bg_surface_hover": "#1C2E48",
    "bg_surface_active": "#203957",
    "bg_input": "#0D1829",
    "bg_terminal": "#070D17",
    "bg_terminal_header": "#0D1725",

    # Bordes
    "border_subtle": "#243650",
    "border_default": "#304761",
    "border_strong": "#42617F",

    # Acentos de Marca
    "primary": "#168BFF",
    "primary_hover": "#3AA0FF",
    "primary_pressed": "#0B6ED1",
    
    "cyan": "#00D9FF",
    "cyan_soft": "#123E52",
    
    "emerald": "#17C98B",
    "emerald_hover": "#36D9A0",
    
    "orange": "#F28C28",
    "orange_hover": "#FFAA4D",
    
    "amber": "#FFC857",
    "amber_soft": "#493A1A",
    
    "graphite": "#344054",
    "graphite_light": "#66758A",

    # Colores Semánticos del Stack
    "stack_frontend": "#168BFF",
    "stack_backend": "#17C98B",
    "stack_database": "#F28C28",
    "stack_tools": "#A970FF",
    "stack_infrastructure": "#66758A",

    # Texto y Contraste
    "text_primary": "#F1F5F9",
    "text_secondary": "#B8C5D6",
    "text_muted": "#8293A8",
    "text_disabled": "#52647A",
    "text_on_accent": "#FFFFFF",
    "text_code": "#D9E5F2",

    # Estados
    "status_success": "#35D39A",
    "status_warning": "#FFC857",
    "status_error": "#FF647C",
    "status_info": "#44B7FF",

    # Indicador de salud npm
    "health_healthy": "#35D39A",
    "health_good": "#74D99E",
    "health_review": "#FFC857",
    "health_risk": "#F28C28",
    "health_critical": "#FF647C",

    # Consola y Terminal
    "term_cmd": "#7DD3FC",
    "term_info": "#B8C5D6",
    "term_success": "#35D39A",
    "term_warning": "#FFC857",
    "term_error": "#FF647C",
    "term_path": "#A970FF",
    "term_timestamp": "#52647A"
}

# Mapeo de capas del stack a colores
STACK_LAYER_COLORS: Dict[str, str] = {
    "frontend": COLORS["stack_frontend"],
    "backend": COLORS["stack_backend"],
    "database": COLORS["stack_database"],
    "tools": COLORS["stack_tools"],
    "infrastructure": COLORS["stack_infrastructure"]
}

# Escala de espaciado en píxeles (base 4px)
SPACING: Dict[str, int] = {
    "xs": 4,
    "sm": 8,
    "md": 12,
    "lg": 16,
    "xl": 20,
    "2xl": 24,
    "3xl": 32,
    "4xl": 40,
    "5xl": 48
}

# Radios de curvatura en píxeles
RADIUS: Dict[str, int] = {
    "sm": 4,       # Badges, inputs pequeños
    "md": 8,       # Inputs y botones
    "lg": 12,      # Tarjetas
    "xl": 16,      # Paneles principales
    "pill": 999    # Chips y estados
}

# Sombras y efectos
SHADOWS: Dict[str, str] = {
    "card": "0 8px 24px rgba(0, 0, 0, 0.20)",
    "modal": "0 16px 48px rgba(0, 0, 0, 0.36)"
}

EFFECTS: Dict[str, str] = {
    "glow_cyan": "0 0 16px rgba(0, 217, 255, 0.20)",
    "glow_blue": "0 0 16px rgba(22, 139, 255, 0.22)",
    "glow_amber": "0 0 18px rgba(255, 200, 87, 0.26)"
}
