"""
Constantes, opciones tecnológicas del stack, presets y categorías para Stakio.
"""

from typing import Dict, Any, List

APP_NAME = "Stakio"
APP_TAGLINE = "Compositor y Automatizador de Stacks Full-Stack"
APP_VERSION = "1.0.0"

# URLs del Registro Oficial de npm y GitHub
NPM_SEARCH_API = "https://registry.npmjs.org/-/v1/search"
NPM_PACKAGE_API = "https://registry.npmjs.org"
GITHUB_API_BASE = "https://api.github.com"

# Opciones de Frontend
FRONTEND_OPTIONS: Dict[str, Dict[str, Any]] = {
    "react_vite_ts": {
        "name": "React + Vite (TypeScript)",
        "icon": "⚛️",
        "description": "Entorno SPA moderno, ultra rápido y fuertemente tipado",
        "default_deps": {"react": "^18.3.1", "react-dom": "^18.3.1"},
        "default_dev_deps": {"@types/react": "^18.3.3", "@types/react-dom": "^18.3.0", "typescript": "^5.5.4", "vite": "^5.4.0", "@vitejs/plugin-react": "^4.3.1"}
    },
    "nextjs_app_ts": {
        "name": "Next.js (App Router TS)",
        "icon": "▲",
        "description": "Framework React full-stack con Server Components y SSR nativo",
        "default_deps": {"next": "^14.2.5", "react": "^18.3.1", "react-dom": "^18.3.1"},
        "default_dev_deps": {"@types/node": "^20.14.0", "@types/react": "^18.3.3", "typescript": "^5.5.4"}
    },
    "vue_vite_ts": {
        "name": "Vue 3 + Vite (TypeScript)",
        "icon": "💚",
        "description": "Framework progresivo y reactivo con Composition API",
        "default_deps": {"vue": "^3.4.34"},
        "default_dev_deps": {"@vitejs/plugin-vue": "^5.1.2", "typescript": "^5.5.4", "vite": "^5.4.0"}
    },
    "none": {
        "name": "Sin Frontend (Solo API Backend)",
        "icon": "🔌",
        "description": "No incluir capa de cliente frontend",
        "default_deps": {},
        "default_dev_deps": {}
    }
}

# Opciones de Backend
BACKEND_OPTIONS: Dict[str, Dict[str, Any]] = {
    "node_express_ts": {
        "name": "Node.js + Express (TypeScript)",
        "icon": "⚡",
        "description": "Servidor HTTP robusto, minimalista y ampliamente adoptado",
        "default_deps": {"express": "^4.19.2", "cors": "^2.8.5", "dotenv": "^16.4.5"},
        "default_dev_deps": {"typescript": "^5.5.4", "ts-node-dev": "^2.0.0", "@types/express": "^4.17.21", "@types/cors": "^2.8.17", "@types/node": "^20.14.0"}
    },
    "node_fastify_ts": {
        "name": "Node.js + Fastify (TypeScript)",
        "icon": "🚀",
        "description": "Framework de backend de alto rendimiento con bajo overhead",
        "default_deps": {"fastify": "^4.28.1", "@fastify/cors": "^9.0.1", "dotenv": "^16.4.5"},
        "default_dev_deps": {"typescript": "^5.5.4", "ts-node-dev": "^2.0.0", "@types/node": "^20.14.0"}
    },
    "nestjs_ts": {
        "name": "NestJS (Arquitectura Modular TS)",
        "icon": "🦁",
        "description": "Framework empresarial escalable con inyección de dependencias",
        "default_deps": {"@nestjs/common": "^10.3.10", "@nestjs/core": "^10.3.10", "@nestjs/platform-express": "^10.3.10", "reflect-metadata": "^0.2.2", "rxjs": "^7.8.1"},
        "default_dev_deps": {"typescript": "^5.5.4", "@nestjs/cli": "^10.4.2", "@types/node": "^20.14.0"}
    },
    "none": {
        "name": "Sin Backend (Frontend estático / BaaS)",
        "icon": "🌐",
        "description": "No incluir capa de servidor backend",
        "default_deps": {},
        "default_dev_deps": {}
    }
}

# Opciones de Base de Datos y ORM
DATABASE_ORM_OPTIONS: Dict[str, Dict[str, Any]] = {
    "postgres_prisma": {
        "name": "PostgreSQL + Prisma ORM",
        "icon": "🐘",
        "description": "Base relacional con esquema fuertemente tipado y migraciones",
        "default_deps": {"@prisma/client": "^5.17.0"},
        "default_dev_deps": {"prisma": "^5.17.0"}
    },
    "postgres_drizzle": {
        "name": "PostgreSQL + Drizzle ORM",
        "icon": "💧",
        "description": "ORM TypeScript ligero, veloz y sin generación pesada",
        "default_deps": {"drizzle-orm": "^0.32.0", "postgres": "^3.4.4"},
        "default_dev_deps": {"drizzle-kit": "^0.23.0"}
    },
    "mongodb_mongoose": {
        "name": "MongoDB + Mongoose",
        "icon": "🍃",
        "description": "Base de datos de documentos NoSQL con modelado de datos",
        "default_deps": {"mongoose": "^8.5.1"},
        "default_dev_deps": {"@types/mongoose": "^5.11.97"}
    },
    "sqlite_better": {
        "name": "SQLite (better-sqlite3)",
        "icon": "🪶",
        "description": "Base de datos embebida local ultra rápida ideal para prototipos",
        "default_deps": {"better-sqlite3": "^11.1.2"},
        "default_dev_deps": {"@types/better-sqlite3": "^7.6.11"}
    },
    "none": {
        "name": "Sin Base de Datos / ORM",
        "icon": "🚫",
        "description": "No configurar capa de persistencia de datos",
        "default_deps": {},
        "default_dev_deps": {}
    }
}

# Categorías de filtrado rápido para npm
PACKAGE_CATEGORIES: List[Dict[str, str]] = [
    {"id": "all", "name": "✨ Todos", "query": ""},
    {"id": "charts", "name": "📊 Gráficos & Charts", "query": "recharts chart.js"},
    {"id": "tables", "name": "📋 Tablas & Grids", "query": "table datagrid"},
    {"id": "ui", "name": "🎨 UI & Animación", "query": "lucide tailwind framer"},
    {"id": "auth", "name": "🛡️ Auth & Seguridad", "query": "auth jwt security"},
    {"id": "state_api", "name": "⚡ API & Estado", "query": "axios query swr"},
    {"id": "db_orm", "name": "🗄️ Base de Datos", "query": "prisma drizzle mongoose"},
    {"id": "utils", "name": "🛠️ Utilidades", "query": "date-fns lodash nanoid"}
]

# Paquetes populares recomendados clasificados por categoría
POPULAR_PACKAGES: List[Dict[str, Any]] = [
    # General / Validación
    {"name": "zod", "desc": "Validación de esquemas y contratos TypeScript", "category": "auth", "is_dev": False},
    
    # Gráficos & Charts
    {"name": "recharts", "desc": "Biblioteca de gráficos interactivos basada en React y D3", "category": "charts", "is_dev": False},
    {"name": "chart.js", "desc": "Librería simple y flexible de gráficos HTML5 Canvas", "category": "charts", "is_dev": False},
    {"name": "apexcharts", "desc": "Gráficos modernos y responsivos con animaciones fluidas", "category": "charts", "is_dev": False},
    {"name": "victory", "desc": "Componentes de gráficos modulares para React", "category": "charts", "is_dev": False},
    
    # Tablas & Grids
    {"name": "@tanstack/react-table", "desc": "Motor headless potente para tablas y datagrids en React", "category": "tables", "is_dev": False},
    {"name": "ag-grid-react", "desc": "DataGrid empresarial de alto rendimiento para grandes volúmenes", "category": "tables", "is_dev": False},
    {"name": "react-data-grid", "desc": "Data grid similar a Excel con edición de celdas", "category": "tables", "is_dev": False},
    
    # UI & Estilos & Animaciones
    {"name": "lucide-react", "desc": "Colección de iconos SVG modernos y consistentes para React", "category": "ui", "is_dev": False},
    {"name": "framer-motion", "desc": "Biblioteca líder de animaciones declarativas para React", "category": "ui", "is_dev": False},
    {"name": "tailwindcss", "desc": "Framework CSS de clases utilitarias para desarrollo rápido", "category": "ui", "is_dev": True},
    {"name": "clsx", "desc": "Utilidad ligera para construir cadenas de classNames condicionales", "category": "ui", "is_dev": False},
    {"name": "tailwind-merge", "desc": "Fusiona clases de Tailwind CSS sin conflictos de especificidad", "category": "ui", "is_dev": False},
    
    # Auth & Seguridad
    {"name": "jsonwebtoken", "desc": "Generación y verificación de tokens de autenticación JWT", "category": "auth", "is_dev": False},
    {"name": "bcryptjs", "desc": "Hashing criptográfico seguro de contraseñas", "category": "auth", "is_dev": False},
    {"name": "helmet", "desc": "Protección de cabeceras HTTP de seguridad para APIs Node/Express", "category": "auth", "is_dev": False},
    {"name": "cors", "desc": "Middleware para habilitar Cross-Origin Resource Sharing (CORS)", "category": "auth", "is_dev": False},
    
    # API & Estado
    {"name": "@tanstack/react-query", "desc": "Gestión asíncrona de estado del servidor, caché y sincronización", "category": "state_api", "is_dev": False},
    {"name": "axios", "desc": "Cliente HTTP basado en promesas para Node y navegador", "category": "state_api", "is_dev": False},
    {"name": "swr", "desc": "Estrategia React Hooks para obtención de datos con caché", "category": "state_api", "is_dev": False},
    
    # Base de Datos & ORM
    {"name": "@prisma/client", "desc": "Cliente ORM tipado para PostgreSQL, MySQL, SQLite y MongoDB", "category": "db_orm", "is_dev": False},
    {"name": "drizzle-orm", "desc": "ORM TypeScript ligero, rápido y sin overhead de generación", "category": "db_orm", "is_dev": False},
    {"name": "mongoose", "desc": "Modelado elegante de objetos para MongoDB en Node.js", "category": "db_orm", "is_dev": False},
    
    # Utilidades & Fechas
    {"name": "date-fns", "desc": "Conjunto modular de herramientas para manipulación de fechas", "category": "utils", "is_dev": False},
    {"name": "dayjs", "desc": "Librería minimalista de fechas compatible con Moment.js (2KB)", "category": "utils", "is_dev": False},
    {"name": "nanoid", "desc": "Generador de IDs únicos y seguros para URLs", "category": "utils", "is_dev": False},
    {"name": "dotenv", "desc": "Carga de variables de entorno desde archivo .env a process.env", "category": "utils", "is_dev": False}
]
