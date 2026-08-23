"""
Componente de Terminal y Visor de Logs del Sistema de Diseño Stacksmith Forge.
Presenta una consola técnica con fondo #070D17, fuente JetBrains Mono y sintaxis enriquecida.
"""

import time
import customtkinter as ctk
import tkinter as tk
from typing import Optional
from theme.tokens import COLORS, RADIUS
from theme.typography import get_font


class TerminalBox(ctk.CTkFrame):
    """Consola técnica Forge para visualización de comandos y subprocesos en tiempo real."""

    def __init__(self, master, title: str = "Terminal de Operaciones", **kwargs):
        super().__init__(
            master,
            fg_color=COLORS["bg_terminal"],
            corner_radius=RADIUS["lg"],
            border_width=1,
            border_color=COLORS["border_default"],
            **kwargs
        )

        # 1. Barra Superior Técnica (Header)
        self.header_frame = ctk.CTkFrame(
            self,
            fg_color=COLORS["bg_terminal_header"],
            height=36,
            corner_radius=RADIUS["md"]
        )
        self.header_frame.pack(fill="x", padx=4, pady=4)

        # Dots terminal macOS/Linux
        dots_frame = ctk.CTkFrame(self.header_frame, fg_color="transparent")
        dots_frame.pack(side="left", fill="y", padx=8)

        for color in ["#FF647C", "#FFC857", "#35D39A"]:
            dot = ctk.CTkFrame(dots_frame, width=9, height=9, corner_radius=5, fg_color=color)
            dot.pack(side="left", padx=2, pady=10)

        # Título de consola
        self.title_label = ctk.CTkLabel(
            self.header_frame,
            text=f"  {title}",
            font=get_font("caption"),
            text_color=COLORS["text_secondary"]
        )
        self.title_label.pack(side="left", padx=4)

        # Botones en la barra derecha
        actions_frame = ctk.CTkFrame(self.header_frame, fg_color="transparent")
        actions_frame.pack(side="right", padx=6)

        # Botón Copiar
        self.copy_btn = ctk.CTkButton(
            actions_frame,
            text="Copiar",
            width=58,
            height=24,
            font=get_font("small"),
            fg_color=COLORS["bg_surface_elevated"],
            hover_color=COLORS["bg_surface_hover"],
            text_color=COLORS["text_secondary"],
            corner_radius=RADIUS["sm"],
            command=self.copy_all
        )
        self.copy_btn.pack(side="left", padx=3)

        # Botón Limpiar
        self.clear_btn = ctk.CTkButton(
            actions_frame,
            text="Limpiar",
            width=58,
            height=24,
            font=get_font("small"),
            fg_color=COLORS["bg_surface_elevated"],
            hover_color=COLORS["bg_surface_hover"],
            text_color=COLORS["text_secondary"],
            corner_radius=RADIUS["sm"],
            command=self.clear
        )
        self.clear_btn.pack(side="left", padx=3)

        # 2. Textbox Principal de la Terminal
        self.textbox = ctk.CTkTextbox(
            self,
            font=get_font("code", mono=True),
            fg_color=COLORS["bg_terminal"],
            text_color=COLORS["text_code"],
            wrap="char",
            corner_radius=RADIUS["sm"]
        )
        self.textbox.pack(fill="both", expand=True, padx=8, pady=(0, 8))

        self._setup_color_tags()

    def _setup_color_tags(self):
        """Configura los estilos de color en el widget Text nativo."""
        try:
            raw_text = self.textbox._textbox
            raw_text.tag_config("cmd", foreground=COLORS["term_cmd"])
            raw_text.tag_config("info", foreground=COLORS["term_info"])
            raw_text.tag_config("success", foreground=COLORS["term_success"])
            raw_text.tag_config("warning", foreground=COLORS["term_warning"])
            raw_text.tag_config("error", foreground=COLORS["term_error"])
            raw_text.tag_config("path", foreground=COLORS["term_path"])
            raw_text.tag_config("timestamp", foreground=COLORS["term_timestamp"])
            raw_text.tag_config("muted", foreground=COLORS["text_muted"])
        except Exception:
            pass

    def append_log(self, text: str, is_error: bool = False, tag: Optional[str] = None, with_timestamp: bool = False):
        """
        Agrega contenido formateado a la consola con resaltado semántico y auto-scroll.
        
        :param text: Texto a insertar
        :param is_error: Resalta automáticamente como error
        :param tag: Tag explícito ('cmd', 'info', 'success', 'warning', 'error', 'path', 'muted')
        :param with_timestamp: Agrega prefijo con la hora actual
        """
        self.textbox.configure(state="normal")

        # Inserción de timestamp si aplica
        if with_timestamp:
            ts = time.strftime("%H:%M:%S | ")
            try:
                self.textbox._textbox.insert("end", ts, "timestamp")
            except Exception:
                self.textbox.insert("end", ts)

        chosen_tag = tag
        if not chosen_tag:
            if is_error or "ERR!" in text or "error" in text.lower() or "fatal" in text.lower():
                chosen_tag = "error"
            elif "🚀" in text or "npm " in text or "git " in text or text.startswith("$"):
                chosen_tag = "cmd"
            elif "✅" in text or "success" in text.lower() or "exitoso" in text.lower():
                chosen_tag = "success"
            elif "⚠️" in text or "warn" in text.lower() or "advertencia" in text.lower():
                chosen_tag = "warning"
            elif "/" in text or "\\" in text or ".ts" in text or ".json" in text:
                chosen_tag = "path"
            else:
                chosen_tag = "info"

        try:
            self.textbox._textbox.insert("end", text, chosen_tag)
        except Exception:
            self.textbox.insert("end", text)

        self.textbox.see("end")
        self.textbox.configure(state="disabled")

    def copy_all(self):
        """Copia todo el contenido de la terminal al portapapeles."""
        try:
            content = self.textbox.get("1.0", "end")
            self.clipboard_clear()
            self.clipboard_append(content)
            self.copy_btn.configure(text="¡Copiado!", text_color=COLORS["status_success"])
            self.after(1200, lambda: self.copy_btn.configure(text="Copiar", text_color=COLORS["text_secondary"]))
        except Exception as e:
            print(f"[TerminalBox] Error copiando logs: {e}")

    def clear(self):
        """Limpia todo el texto de la terminal."""
        self.textbox.configure(state="normal")
        self.textbox.delete("1.0", "end")
        self.textbox.configure(state="disabled")
