"""
Módulo de gestión de concurrencia y workers para Stakio.
Permite ejecutar tareas pesadas en segundo plano y despachar resultados de forma
segura al hilo principal de la interfaz gráfica (CustomTkinter).
"""

import threading
from typing import Callable, Any, Optional


class AsyncWorker:
    """Ejecuta una función en un hilo separado y despacha el resultado a la UI."""

    @staticmethod
    def run(
        task_func: Callable[[], Any],
        on_success: Optional[Callable[[Any], None]] = None,
        on_error: Optional[Callable[[Exception], None]] = None,
        tk_root: Optional[Any] = None
    ) -> threading.Thread:
        """
        Ejecuta `task_func` en un hilo daemon.
        
        :param task_func: Función a ejecutar en segundo plano
        :param on_success: Callback con el resultado exitoso
        :param on_error: Callback si ocurre una excepción
        :param tk_root: Instancia de CustomTkinter / Tk para enrutar con root.after()
        """
        def _worker_target():
            try:
                result = task_func()
                if on_success:
                    if tk_root and hasattr(tk_root, "after"):
                        tk_root.after(0, on_success, result)
                    else:
                        on_success(result)
            except Exception as e:
                print(f"[AsyncWorker Error]: {e}")
                if on_error:
                    if tk_root and hasattr(tk_root, "after"):
                        tk_root.after(0, on_error, e)
                    else:
                        on_error(e)

        thread = threading.Thread(target=_worker_target, daemon=True)
        thread.start()
        return thread


class Debouncer:
    """Controlador de rebote (debounce) para búsquedas en tiempo real."""

    def __init__(self, delay_ms: int = 400, tk_root: Optional[Any] = None):
        self.delay_ms = delay_ms
        self.tk_root = tk_root
        self._timer_id: Optional[str] = None

    def debounce(self, callback: Callable[[], None]):
        """Cancela cualquier llamada pendiente y programa una nueva."""
        if self._timer_id and self.tk_root and hasattr(self.tk_root, "after_cancel"):
            try:
                self.tk_root.after_cancel(self._timer_id)
            except Exception:
                pass

        if self.tk_root and hasattr(self.tk_root, "after"):
            self._timer_id = self.tk_root.after(self.delay_ms, callback)
        else:
            callback()
