"""
Motor de generación de plantillas y estructura de archivos para Stakio.
Ensambla dinámicamente el proyecto full-stack según la selección del usuario.
"""

import os
import json
from pathlib import Path
from typing import Dict, List, Any, Tuple
from core.models import ProjectState
from config.constants import FRONTEND_OPTIONS, BACKEND_OPTIONS, DATABASE_ORM_OPTIONS


class ProjectGenerator:
    """Generador de scaffolding de proyectos full-stack."""

    def __init__(self, state: ProjectState):
        self.state = state
        self.project_path = Path(state.target_directory) / state.project_name
        self.created_files: List[str] = []
        self.created_dirs: List[str] = []

    def generate_project(self) -> Tuple[bool, str, List[str]]:
        """
        Ejecuta la creación física de carpetas y archivos en el disco.
        
        :return: Tupla con (éxito, mensaje, lista_de_archivos_creados)
        """
        try:
            if not self.state.target_directory:
                return False, "No se ha especificado un directorio de destino.", []

            # 1. Crear directorio raíz del proyecto
            self.project_path.mkdir(parents=True, exist_ok=True)
            self.created_dirs.append(str(self.project_path))

            # 2. Generar package.json
            self._generate_package_json()

            # 3. Generar tsconfig.json
            self._generate_tsconfig()

            # 4. Generar .gitignore
            self._generate_gitignore()

            # 5. Generar .env y .env.example
            self._generate_env_files()

            # 6. Generar README.md
            self._generate_readme()

            # 7. Generar código de Backend (si aplica)
            self._generate_backend_code()

            # 8. Generar código de Frontend (si aplica)
            self._generate_frontend_code()

            # 9. Generar configuración de Base de Datos y ORM (si aplica)
            self._generate_database_code()

            return True, f"Proyecto creado exitosamente en {self.project_path}", self.created_files

        except Exception as e:
            return False, f"Error durante la generación de archivos: {str(e)}", self.created_files

    def _write_file(self, relative_path: str, content: str):
        """Escribe un archivo de forma segura creando los directorios padre necesarios."""
        full_path = self.project_path / relative_path
        full_path.parent.mkdir(parents=True, exist_ok=True)
        with open(full_path, "w", encoding="utf-8") as f:
            f.write(content.strip() + "\n")
        self.created_files.append(str(relative_path))

    def _generate_package_json(self):
        """Construye el package.json ensamblando scripts y dependencias seleccionadas."""
        scripts: Dict[str, str] = {
            "dev": "npm run start:dev",
            "build": "tsc",
            "start": "node dist/server.js"
        }

        # Ajuste de scripts según frontend/backend
        if self.state.frontend_key == "react_vite_ts" or self.state.frontend_key == "vue_vite_ts":
            if self.state.backend_key != "none":
                scripts["dev:client"] = "vite"
                scripts["dev:server"] = "ts-node-dev --respawn --transpile-only src/server.ts"
                scripts["dev"] = "npm run dev:server"
            else:
                scripts["dev"] = "vite"
                scripts["build"] = "tsc && vite build"
                scripts["preview"] = "vite preview"
        elif self.state.frontend_key == "nextjs_app_ts":
            scripts["dev"] = "next dev"
            scripts["build"] = "next build"
            scripts["start"] = "next start"
        elif self.state.backend_key != "none":
            scripts["dev"] = "ts-node-dev --respawn --transpile-only src/server.ts"
            scripts["build"] = "tsc"
            scripts["start"] = "node dist/server.js"

        if "prisma" in self.state.database_key:
            scripts["prisma:generate"] = "prisma generate"
            scripts["prisma:migrate"] = "prisma migrate dev"
            scripts["prisma:studio"] = "prisma studio"
        elif "drizzle" in self.state.database_key:
            scripts["db:generate"] = "drizzle-kit generate"
            scripts["db:push"] = "drizzle-kit push"

        pkg_data = {
            "name": self.state.project_name.lower().replace(" ", "-"),
            "version": "0.1.0",
            "private": True,
            "description": f"Proyecto {self.state.project_name} generado automáticamente con Stakio",
            "scripts": scripts,
            "dependencies": self.state.get_all_dependencies(),
            "devDependencies": self.state.get_all_dev_dependencies()
        }

        self._write_file("package.json", json.dumps(pkg_data, indent=2, ensure_ascii=False))

    def _generate_tsconfig(self):
        """Genera una configuración moderna y estricta de TypeScript."""
        tsconfig = {
            "compilerOptions": {
                "target": "ES2022",
                "module": "NodeNext",
                "moduleResolution": "NodeNext",
                "lib": ["ES2022", "DOM", "DOM.Iterable"],
                "esModuleInterop": True,
                "strict": True,
                "skipLibCheck": True,
                "forceConsistentCasingInFileNames": True,
                "outDir": "./dist",
                "rootDir": "./src",
                "resolveJsonModule": True,
                "declaration": False,
                "sourceMap": True,
                "jsx": "react-jsx" if "react" in self.state.frontend_key else "preserve"
            },
            "include": ["src/**/*"],
            "exclude": ["node_modules", "dist"]
        }
        self._write_file("tsconfig.json", json.dumps(tsconfig, indent=2))

    def _generate_gitignore(self):
        """Genera el archivo .gitignore estándar para Node, TypeScript y frameworks web."""
        content = """# Dependencias
node_modules/
.pnp
.pnp.js

# Build y distribución
dist/
build/
out/
.next/
*.tsbuildinfo

# Variables de entorno
.env
.env.local
.env.development.local
.env.test.local
.env.production.local

# Logs
npm-debug.log*
yarn-debug.log*
yarn-error.log*
pnpm-debug.log*
lerna-debug.log*

# Base de datos local
*.sqlite
*.sqlite-journal
*.db

# IDEs y OS
.DS_Store
Thumbs.db
.vscode/*
!.vscode/extensions.json
!.vscode/settings.json
.idea/
"""
        self._write_file(".gitignore", content)

    def _generate_env_files(self):
        """Genera el archivo .env.example y .env con valores iniciales sugeridos."""
        env_lines = [
            "# Configuración del Servidor",
            "PORT=4000",
            "NODE_ENV=development",
            ""
        ]

        if "postgres" in self.state.database_key:
            env_lines.extend([
                "# Base de Datos PostgreSQL",
                "DATABASE_URL=postgresql://postgres:postgres@localhost:5432/stakio_db?schema=public",
                ""
            ])
        elif "mongodb" in self.state.database_key:
            env_lines.extend([
                "# Base de Datos MongoDB",
                "MONGODB_URI=mongodb://localhost:27017/stakio_db",
                ""
            ])
        elif "sqlite" in self.state.database_key:
            env_lines.extend([
                "# Base de Datos SQLite",
                "DATABASE_URL=file:./dev.db",
                ""
            ])

        env_lines.extend([
            "# Seguridad y Tokens",
            "JWT_SECRET=super_secret_jwt_key_stakio_change_me_in_production",
            "CORS_ORIGIN=http://localhost:3000,http://localhost:5173",
            ""
        ])

        env_content = "\n".join(env_lines)
        self._write_file(".env.example", env_content)
        self._write_file(".env", env_content)

    def _generate_readme(self):
        """Genera un README.md profesional con badges, árbol y comandos de arranque."""
        frontend_info = FRONTEND_OPTIONS.get(self.state.frontend_key, {}).get("name", "Ninguno")
        backend_info = BACKEND_OPTIONS.get(self.state.backend_key, {}).get("name", "Ninguno")
        db_info = DATABASE_ORM_OPTIONS.get(self.state.database_key, {}).get("name", "Ninguno")

        custom_pkgs_md = "\n".join([f"- **`{p.name}`** (`{p.version}`): {p.description}" for p in self.state.custom_packages])
        if not custom_pkgs_md:
            custom_pkgs_md = "_No se añadieron paquetes extras manuales._"

        content = f"""# 🚀 {self.state.project_name}

> Proyecto full-stack configurado y generado automáticamente con **[Stakio](https://github.com/)**.

---

## 🛠️ Stack Tecnológico

- **Frontend:** `{frontend_info}`
- **Backend:** `{backend_info}`
- **Base de Datos / ORM:** `{db_info}`

### 📦 Paquetes Adicionales Integrados
{custom_pkgs_md}

---

## ⚡ Guía de Inicio Rápido

### 1. Clonar / Instalar dependencias
```bash
npm install
```

### 2. Configurar variables de entorno
Copia el archivo `.env.example` a `.env` y edita los valores necesarios:
```bash
cp .env.example .env
```

### 3. Iniciar en modo desarrollo
```bash
npm run dev
```

### 4. Compilar para producción
```bash
npm run build
npm start
```

---

## 📂 Estructura del Proyecto

```text
{self.state.project_name}/
├── src/
│   ├── config/          # Configuraciones globales (DB, constantes)
│   ├── routes/          # Rutas y endpoints API
│   ├── controllers/     # Controladores y lógica de negocio
│   └── server.ts        # Punto de entrada del servidor
├── .env.example         # Plantilla de variables de entorno
├── .gitignore           # Archivos ignorados por Git
├── package.json         # Dependencias y scripts
├── tsconfig.json        # Configuración de TypeScript
└── README.md            # Documentación del proyecto
```

---
_Generado con ❤️ por Stakio Compositor Full-Stack._
"""
        self._write_file("README.md", content)

    def _generate_backend_code(self):
        """Genera el servidor backend en TypeScript según el framework seleccionado."""
        if self.state.backend_key == "none":
            return

        if self.state.backend_key == "node_express_ts":
            server_ts = """import express, { Request, Response } from 'express';
import cors from 'cors';
import dotenv from 'dotenv';
import { apiRouter } from './routes/api.routes';

dotenv.config();

const app = express();
const PORT = process.env.PORT || 4000;

// Middlewares
app.use(cors({ origin: process.env.CORS_ORIGIN?.split(',') || '*' }));
app.use(express.json());

// Rutas
app.use('/api', apiRouter);

app.get('/health', (req: Request, res: Response) => {
  res.status(200).json({
    status: 'online',
    timestamp: new Date().toISOString(),
    service: 'Stakio Express API'
  });
});

app.listen(PORT, () => {
  console.log(`⚡ [Servidor listo]: http://localhost:${PORT}`);
  console.log(`🔍 [Health Check]: http://localhost:${PORT}/health`);
});
"""
            self._write_file("src/server.ts", server_ts)

            routes_ts = """import { Router, Request, Response } from 'express';

export const apiRouter = Router();

apiRouter.get('/welcome', (req: Request, res: Response) => {
  res.json({
    message: '¡Bienvenido a la API generada con Stakio!',
    version: '1.0.0',
    endpoints: [
      { method: 'GET', path: '/health', description: 'Estado del servicio' },
      { method: 'GET', path: '/api/welcome', description: 'Mensaje de bienvenida' }
    ]
  });
});
"""
            self._write_file("src/routes/api.routes.ts", routes_ts)

        elif self.state.backend_key == "node_fastify_ts":
            server_ts = """import Fastify from 'fastify';
import cors from '@fastify/cors';
import dotenv from 'dotenv';
import { apiRoutes } from './routes/api.routes';

dotenv.config();

const fastify = Fastify({ logger: true });
const PORT = Number(process.env.PORT) || 4000;

async function bootstrap() {
  await fastify.register(cors, { origin: true });
  await fastify.register(apiRoutes, { prefix: '/api' });

  fastify.get('/health', async () => {
    return { status: 'online', timestamp: new Date().toISOString(), service: 'Stakio Fastify API' };
  });

  try {
    await fastify.listen({ port: PORT, host: '0.0.0.0' });
    console.log(`🚀 Fastify corriendo en http://localhost:${PORT}`);
  } catch (err) {
    fastify.log.error(err);
    process.exit(1);
  }
}

bootstrap();
"""
            self._write_file("src/server.ts", server_ts)

            routes_ts = """import { FastifyInstance } from 'fastify';

export async function apiRoutes(fastify: FastifyInstance) {
  fastify.get('/welcome', async () => {
    return {
      message: '¡Bienvenido a tu API con Fastify generada por Stakio!',
      version: '1.0.0'
    };
  });
}
"""
            self._write_file("src/routes/api.routes.ts", routes_ts)

    def _generate_frontend_code(self):
        """Genera el código inicial de cliente según el framework elegido."""
        if self.state.frontend_key == "none":
            return

        if self.state.frontend_key == "react_vite_ts":
            vite_config = """import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';

export default defineConfig({
  plugins: [react()],
  server: {
    port: 3000,
    open: true
  }
});
"""
            self._write_file("vite.config.ts", vite_config)

            index_html = f"""<!DOCTYPE html>
<html lang="es">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>{self.state.project_name} - Stakio App</title>
  </head>
  <body>
    <div id="root"></div>
    <script type="module" src="/src/main.tsx"></script>
  </body>
</html>
"""
            self._write_file("index.html", index_html)

            main_tsx = """import React from 'react';
import ReactDOM from 'react-dom/client';
import App from './App';
import './index.css';

ReactDOM.createRoot(document.getElementById('root')!).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>
);
"""
            self._write_file("src/main.tsx", main_tsx)

            app_tsx = """import React, { useState } from 'react';

export default function App() {
  const [count, setCount] = useState(0);

  return (
    <div style={{
      minHeight: '100vh',
      display: 'flex',
      flexDirection: 'column',
      alignItems: 'center',
      justifyContent: 'center',
      background: 'linear-gradient(135deg, #0f172a 0%, #1e1b4b 100%)',
      color: '#f8fafc',
      fontFamily: 'system-ui, sans-serif',
      padding: '2rem'
    }}>
      <div style={{
        background: '#1e293b',
        padding: '2.5rem',
        borderRadius: '1rem',
        border: '1px solid #334155',
        boxShadow: '0 20px 25px -5px rgba(0, 0, 0, 0.5)',
        textAlign: 'center',
        maxWidth: '520px'
      }}>
        <h1 style={{ fontSize: '2rem', marginBottom: '0.5rem', color: '#38bdf8' }}>
          __PROJECT_NAME__
        </h1>
        <p style={{ color: '#94a3b8', marginBottom: '1.5rem' }}>
          Generado exitosamente con <strong>Stakio</strong>
        </p>
        <button
          onClick={() => setCount(c => c + 1)}
          style={{
            backgroundColor: '#3b82f6',
            color: 'white',
            border: 'none',
            padding: '0.75rem 1.5rem',
            fontSize: '1rem',
            borderRadius: '0.5rem',
            cursor: 'pointer',
            fontWeight: 600,
            transition: 'background-color 0.2s'
          }}
        >
          Contador interactivo: {count}
        </button>
      </div>
    </div>
  );
}
""".replace("__PROJECT_NAME__", self.state.project_name)
            self._write_file("src/App.tsx", app_tsx)
            self._write_file("src/index.css", "body { margin: 0; padding: 0; box-sizing: border-box; }")

    def _generate_database_code(self):
        """Genera archivos de configuración de bases de datos y esquemas de ORM."""
        if self.state.database_key == "none":
            return

        if "prisma" in self.state.database_key:
            provider = "postgresql" if "postgres" in self.state.database_key else "sqlite"
            prisma_schema = f"""generator client {{
  provider = "prisma-client-js"
}}

datasource db {{
  provider = "{provider}"
  url      = env("DATABASE_URL")
}}

model User {{
  id        String   @id @default(uuid())
  email     String   @unique
  name      String?
  createdAt DateTime @default(now())
  updatedAt DateTime @updatedAt
}}
"""
            self._write_file("prisma/schema.prisma", prisma_schema)

            db_client_ts = """import { PrismaClient } from '@prisma/client';

const globalForPrisma = globalThis as unknown as { prisma: PrismaClient | undefined };

export const prisma =
  globalForPrisma.prisma ??
  new PrismaClient({
    log: process.env.NODE_ENV === 'development' ? ['query', 'error', 'warn'] : ['error'],
  });

if (process.env.NODE_ENV !== 'production') globalForPrisma.prisma = prisma;
"""
            self._write_file("src/config/db.ts", db_client_ts)

        elif "drizzle" in self.state.database_key:
            drizzle_schema = """import { pgTable, serial, text, timestamp } from 'drizzle-orm/pg-core';

export const users = pgTable('users', {
  id: serial('id').primaryKey(),
  name: text('name').notNull(),
  email: text('email').notNull().unique(),
  createdAt: timestamp('created_at').defaultNow().notNull()
});
"""
            self._write_file("src/db/schema.ts", drizzle_schema)

            drizzle_config = """import type { Config } from 'drizzle-kit';
import * as dotenv from 'dotenv';
dotenv.config();

export default {
  schema: './src/db/schema.ts',
  out: './drizzle',
  driver: 'pg',
  dbCredentials: {
    connectionString: process.env.DATABASE_URL || ''
  }
} satisfies Config;
"""
            self._write_file("drizzle.config.ts", drizzle_config)
