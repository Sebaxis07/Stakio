"""
Módulo ejecutor de comandos CLI y subprocesos para Stakio.
Permite ejecutar procesos en segundo plano transmitiendo la salida en tiempo real.
"""

import subprocess
import threading
import sys
import shutil
from typing import Callable, Optional, List, Union


class CommandRunner:
    """Ejecutor de comandos de consola con streaming de logs hacia la interfaz."""

    def __init__(self):
        self._current_process: Optional[subprocess.Popen] = None
        self._is_cancelled: bool = False

    @staticmethod
    def is_tool_installed(tool_name: str) -> bool:
        """Verifica si una herramienta CLI (ej. 'git', 'npm', 'node') está en el PATH del sistema."""
        return shutil.which(tool_name) is not None

    def cancel_current_process(self):
        """Cancela y termina el subproceso en ejecución si existe."""
        self._is_cancelled = True
        if self._current_process and self._current_process.poll() is None:
            try:
                self._current_process.terminate()
                self._current_process.kill()
            except Exception as e:
                print(f"[CommandRunner] Error terminando proceso: {e}")

    def execute_command_stream(
        self,
        command: Union[str, List[str]],
        cwd: str,
        on_line: Callable[[str, bool], None],
        on_finish: Optional[Callable[[int, bool], None]] = None
    ) -> int:
        """
        Ejecuta un comando en el directorio dado y transmite cada línea de salida.
        
        :param command: Comando a ejecutar (string o lista de argumentos)
        :param cwd: Directorio de trabajo
        :param on_line: Callback invocado con cada línea de log (texto, es_error)
        :param on_finish: Callback invocado al terminar con (código_salida, fue_cancelado)
        :return: Código de retorno del proceso
        """
        self._is_cancelled = False
        cmd_display = command if isinstance(command, str) else " ".join(command)
        on_line(f"🚀 [EJECUTANDO]: {cmd_display}\n", False)

        use_shell = sys.platform == "win32"
        
        try:
            # En Windows se usa creationflags para evitar ventanas CMD emergentes innecesarias
            creationflags = 0
            if sys.platform == "win32":
                creationflags = getattr(subprocess, "CREATE_NO_WINDOW", 0)

            self._current_process = subprocess.Popen(
                command,
                cwd=cwd,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,  # Combinamos stderr con stdout para mantener el orden cronológico
                text=True,
                bufsize=1,
                universal_newlines=True,
                shell=use_shell,
                creationflags=creationflags,
                encoding="utf-8",
                errors="replace"
            )

            # Lectura en tiempo real línea a línea
            if self._current_process.stdout:
                for line in iter(self._current_process.stdout.readline, ''):
                    if self._is_cancelled:
                        break
                    if line:
                        is_err = "ERR!" in line or "error" in line.lower() or "fatal" in line.lower()
                        on_line(line, is_err)

                self._current_process.stdout.close()

            return_code = self._current_process.wait()

            if self._is_cancelled:
                on_line("\n⚠️ [PROCESO CANCELADO POR EL USUARIO]\n", True)
                if on_finish:
                    on_finish(-1, True)
                return -1

            if return_code == 0:
                on_line(f"✅ [EXITOSO]: Código de salida {return_code}\n", False)
            else:
                on_line(f"❌ [FALLIDO]: El comando terminó con código de error {return_code}\n", True)

            if on_finish:
                on_finish(return_code, False)

            return return_code

        except FileNotFoundError:
            err_msg = f"❌ [ERROR]: No se encontró el comando '{cmd_display}'. Verifica que esté instalado en tu sistema.\n"
            on_line(err_msg, True)
            if on_finish:
                on_finish(127, False)
            return 127
        except Exception as e:
            err_msg = f"❌ [EXCEPCIÓN]: Error ejecutando subproceso: {str(e)}\n"
            on_line(err_msg, True)
            if on_finish:
                on_finish(1, False)
            return 1
        finally:
            self._current_process = None
