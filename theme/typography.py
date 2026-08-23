"""
Configuración tipográfica del Sistema de Diseño Stacksmith Forge.
Define las familias tipográficas, escalas de tamaño y tuplas de fuente seguras para Tkinter.
"""

from typing import Dict, Any, Tuple

# Familias tipográficas con fallbacks seguros en Windows/Mac/Linux
FONTS: Dict[str, str] = {
    "ui": "Inter",
    "mono": "JetBrains Mono"
}

# Escala de tamaños y pesos oficiales
TYPE_SCALE: Dict[str, Dict[str, Any]] = {
    "display": {"size": 28, "weight": "bold"},
    "h1": {"size": 24, "weight": "bold"},
    "h2": {"size": 20, "weight": "bold"},
    "h3": {"size": 16, "weight": "bold"},
    "body": {"size": 14, "weight": "normal"},
    "body_medium": {"size": 14, "weight": "bold"},
    "small": {"size": 12, "weight": "normal"},
    "caption": {"size": 11, "weight": "bold"},
    "code": {"size": 13, "weight": "normal"},
    "code_small": {"size": 12, "weight": "normal"}
}


def get_font(variant: str = "body", mono: bool = False) -> Tuple[str, int, str]:
    """
    Retorna una tupla de fuente (family, size, weight) compatible con CustomTkinter y Tkinter.
    Evita errores de inicialización temprana de Tk root window.
    
    :param variant: Nombre de la variante ('display', 'h1', 'h2', 'h3', 'body', 'small', 'caption', 'code')
    :param mono: Si es True, utiliza la familia JetBrains Mono / Consolas
    :return: Tupla (family, size, weight)
    """
    scale = TYPE_SCALE.get(variant, TYPE_SCALE["body"])
    family = FONTS["mono"] if (mono or variant in ("code", "code_small")) else FONTS["ui"]
    weight = scale["weight"]
    
    return (family, scale["size"], weight)
