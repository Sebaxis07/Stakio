"""
Modelos de datos y estructuras tipadas para Stakio.
"""

from dataclasses import dataclass, field
from typing import List, Dict, Optional, Any


@dataclass
class PackageInfo:
    """Información representativa de un paquete de npm."""
    name: str
    version: str
    description: str = ""
    author: str = ""
    keywords: List[str] = field(default_factory=list)
    npm_url: str = ""
    homepage: str = ""
    repository: str = ""
    is_dev: bool = False
    score_final: float = 0.0

    def to_dict(self) -> Dict[str, Any]:
        return {
            "name": self.name,
            "version": self.version,
            "description": self.description,
            "author": self.author,
            "keywords": self.keywords,
            "npm_url": self.npm_url,
            "homepage": self.homepage,
            "repository": self.repository,
            "is_dev": self.is_dev,
            "score_final": self.score_final
        }


@dataclass
class ProjectState:
    """Estado global del proyecto compuesto en la UI."""
    project_name: str = "mi-fullstack-app"
    target_directory: str = ""
    frontend_key: str = "react_vite_ts"
    backend_key: str = "node_express_ts"
    database_key: str = "postgres_prisma"
    
    # Paquetes adicionales agregados por el usuario
    custom_packages: List[PackageInfo] = field(default_factory=list)
    
    # Configuración de inicialización CLI
    run_npm_install: bool = True
    run_git_init: bool = True
    
    # Configuración de GitHub
    github_token: str = ""
    github_repo_name: str = ""
    github_repo_description: str = ""
    github_is_private: bool = False
    github_sync_enabled: bool = False

    def get_all_dependencies(self) -> Dict[str, str]:
        """Obtiene el diccionario combinado de dependencias de producción."""
        from config.constants import FRONTEND_OPTIONS, BACKEND_OPTIONS, DATABASE_ORM_OPTIONS

        deps: Dict[str, str] = {}
        
        # Dependencias de frontend
        if self.frontend_key in FRONTEND_OPTIONS:
            deps.update(FRONTEND_OPTIONS[self.frontend_key].get("default_deps", {}))
            
        # Dependencias de backend
        if self.backend_key in BACKEND_OPTIONS:
            deps.update(BACKEND_OPTIONS[self.backend_key].get("default_deps", {}))
            
        # Dependencias de base de datos / ORM
        if self.database_key in DATABASE_ORM_OPTIONS:
            deps.update(DATABASE_ORM_OPTIONS[self.database_key].get("default_deps", {}))
            
        # Dependencias custom agregadas desde el buscador
        for pkg in self.custom_packages:
            if not pkg.is_dev:
                deps[pkg.name] = pkg.version if pkg.version.startswith(("^", "~", ">=")) else f"^{pkg.version}"
                
        return deps

    def get_all_dev_dependencies(self) -> Dict[str, str]:
        """Obtiene el diccionario combinado de dependencias de desarrollo."""
        from config.constants import FRONTEND_OPTIONS, BACKEND_OPTIONS, DATABASE_ORM_OPTIONS

        dev_deps: Dict[str, str] = {}
        
        if self.frontend_key in FRONTEND_OPTIONS:
            dev_deps.update(FRONTEND_OPTIONS[self.frontend_key].get("default_dev_deps", {}))
            
        if self.backend_key in BACKEND_OPTIONS:
            dev_deps.update(BACKEND_OPTIONS[self.backend_key].get("default_dev_deps", {}))
            
        if self.database_key in DATABASE_ORM_OPTIONS:
            dev_deps.update(DATABASE_ORM_OPTIONS[self.database_key].get("default_dev_deps", {}))
            
        for pkg in self.custom_packages:
            if pkg.is_dev:
                dev_deps[pkg.name] = pkg.version if pkg.version.startswith(("^", "~", ">=")) else f"^{pkg.version}"
                
        return dev_deps
