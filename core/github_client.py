"""
Cliente de integración con la API REST de GitHub para Stakio.
Permite validar tokens, crear repositorios remotos y sincronizar commits iniciales.
"""

import requests
from typing import Dict, Any, Tuple, Optional
from config.constants import GITHUB_API_BASE


class GitHubClient:
    """Cliente para operaciones con la API de GitHub."""

    def __init__(self, token: Optional[str] = None):
        self.token = token or ""
        self.session = requests.Session()
        self._update_headers()

    def set_token(self, token: str):
        """Actualiza el token de autenticación."""
        self.token = token.strip()
        self._update_headers()

    def _update_headers(self):
        headers = {
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "Stakio-App"
        }
        if self.token:
            headers["Authorization"] = f"Bearer {self.token}"
        self.session.headers.update(headers)

    def verify_auth(self) -> Tuple[bool, str, Dict[str, Any]]:
        """
        Verifica si el token de GitHub es válido y obtiene el nombre del usuario.
        
        :return: (es_valido, mensaje_o_username, user_data)
        """
        if not self.token:
            return False, "Token de GitHub no proporcionado", {}

        try:
            response = self.session.get(f"{GITHUB_API_BASE}/user", timeout=8)
            if response.status_code == 200:
                data = response.json()
                username = data.get("login", "Usuario")
                return True, username, data
            elif response.status_code == 401:
                return False, "Token inválido o expirado (401 Unauthorized)", {}
            else:
                return False, f"Error al verificar token (HTTP {response.status_code})", {}
        except Exception as e:
            return False, f"Error de conexión con GitHub: {str(e)}", {}

    def create_repository(
        self,
        name: str,
        description: str = "",
        private: bool = False
    ) -> Tuple[bool, str, Optional[str]]:
        """
        Crea un nuevo repositorio en la cuenta autenticada.
        
        :param name: Nombre del repositorio
        :param description: Descripción breve
        :param private: True si debe ser privado, False si es público
        :return: (éxito, mensaje, clone_url_ssh_or_https)
        """
        if not self.token:
            return False, "Se requiere autenticación para crear repositorios", None

        clean_name = name.strip().replace(" ", "-")
        payload = {
            "name": clean_name,
            "description": description,
            "private": private,
            "auto_init": False  # No auto-inicializar ya que subiremos el repo local generado
        }

        try:
            response = self.session.post(f"{GITHUB_API_BASE}/user/repos", json=payload, timeout=10)
            if response.status_code == 201:
                data = response.json()
                clone_url = data.get("clone_url")
                return True, f"Repositorio '{clean_name}' creado exitosamente en GitHub", clone_url
            elif response.status_code == 422:
                return False, f"El repositorio '{clean_name}' ya existe en tu cuenta o el nombre no es válido", None
            else:
                err_data = response.json() if response.content else {}
                err_msg = err_data.get("message", f"HTTP {response.status_code}")
                return False, f"Error de GitHub: {err_msg}", None
        except Exception as e:
            return False, f"Error de conexión al crear repositorio: {str(e)}", None
