"""
Cliente para interactuar con la API pública de registro de npm.
Permite buscar paquetes, obtener versiones recientes y metadata detallada.
"""

import requests
from typing import List, Optional, Dict, Any
from config.constants import NPM_SEARCH_API, NPM_PACKAGE_API
from core.models import PackageInfo


class NpmClient:
    """Cliente HTTP para consultas al registro oficial de npm."""

    def __init__(self, timeout: int = 8):
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update({
            "User-Agent": "Stakio-FullStack-Composer/1.0.0 (Python/CustomTkinter)"
        })

    def search_packages(self, query: str, size: int = 20) -> List[PackageInfo]:
        """
        Busca paquetes en npm según el término ingresado.
        
        :param query: Término de búsqueda (ej. 'zod', 'prisma', 'express')
        :param size: Cantidad máxima de resultados a retornar (por defecto 20)
        :return: Lista de objetos PackageInfo con la información parseada
        """
        if not query or not query.strip():
            return []

        clean_query = query.strip()
        params = {
            "text": clean_query,
            "size": min(size, 50)
        }

        try:
            response = self.session.get(
                NPM_SEARCH_API,
                params=params,
                timeout=self.timeout
            )
            response.raise_for_status()
            data = response.json()

            results: List[PackageInfo] = []
            objects = data.get("objects", [])

            for item in objects:
                pkg_data = item.get("package", {})
                score_data = item.get("score", {})

                # Extracción del autor o mantenedores
                author_name = "Desconocido"
                if "author" in pkg_data and isinstance(pkg_data["author"], dict):
                    author_name = pkg_data["author"].get("name", "Desconocido")
                elif "publisher" in pkg_data and isinstance(pkg_data["publisher"], dict):
                    author_name = pkg_data["publisher"].get("username", "Desconocido")

                # Extracción de enlaces
                links = pkg_data.get("links", {})
                npm_link = links.get("npm", f"https://www.npmjs.com/package/{pkg_data.get('name', '')}")
                homepage_link = links.get("homepage", "")
                repository_link = links.get("repository", "")

                package_info = PackageInfo(
                    name=pkg_data.get("name", ""),
                    version=pkg_data.get("version", "latest"),
                    description=pkg_data.get("description", "Sin descripción disponible"),
                    author=author_name,
                    keywords=pkg_data.get("keywords", [])[:6] if pkg_data.get("keywords") else [],
                    npm_url=npm_link,
                    homepage=homepage_link,
                    repository=repository_link,
                    score_final=score_data.get("final", 0.0)
                )

                if package_info.name:
                    results.append(package_info)

            return results

        except requests.exceptions.Timeout:
            print(f"[NpmClient Error] Tiempo de espera agotado buscando '{query}'")
            return []
        except requests.exceptions.RequestException as e:
            print(f"[NpmClient Error] Error al conectar con npm registry: {e}")
            return []
        except Exception as e:
            print(f"[NpmClient Error] Error inesperado procesando búsqueda: {e}")
            return []

    def get_package_latest_version(self, package_name: str) -> Optional[str]:
        """
        Obtiene la última versión publicada de un paquete específico.
        
        :param package_name: Nombre exacto del paquete en npm
        :return: String con la versión (ej. '1.2.3') o None si no se encuentra
        """
        try:
            url = f"{NPM_PACKAGE_API}/{package_name}/latest"
            response = self.session.get(url, timeout=self.timeout)
            if response.status_code == 200:
                data = response.json()
                return data.get("version")
            return None
        except Exception as e:
            print(f"[NpmClient Error] Error al obtener versión de '{package_name}': {e}")
            return None
