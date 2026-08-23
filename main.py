"""
Stakio - Compositor y Automatizador de Stacks Full-Stack.
Punto de entrada principal de la aplicación de escritorio.
"""

import sys
import os

# Asegurar que el directorio raíz esté en el PYTHONPATH
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from ui.main_window import MainWindow


def main():
    """Función principal de arranque de Stakio."""
    try:
        app = MainWindow()
        app.mainloop()
    except KeyboardInterrupt:
        print("\n[Stakio] Aplicación cerrada por el usuario.")
        sys.exit(0)
    except Exception as e:
        print(f"\n[Stakio Error Fatal]: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
