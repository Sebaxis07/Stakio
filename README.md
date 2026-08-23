# ⚡ Stakio (Stacksmith Forge)

<div align="center">

<img src="./Logo/Logo.png" alt="Stakio Logo" width="120" />

### **Compositor y Automatizador de Arquitectura Full-Stack de Alto Rendimiento**

*Diseña arquitecturas tipadas, explora el registro de npm en tiempo real y forja proyectos listos para producción en segundos.*

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![CustomTkinter](https://img.shields.io/badge/UI-CustomTkinter-00D9FF?style=for-the-badge)](https://github.com/TomSchimansky/CustomTkinter)
[![TypeScript](https://img.shields.io/badge/Stack-TypeScript-3178C6?style=for-the-badge&logo=typescript&logoColor=white)](https://www.typescriptlang.org/)
[![npm](https://img.shields.io/badge/Registry-npm%20Official%20API-CB3837?style=for-the-badge&logo=npm&logoColor=white)](https://www.npmjs.com/)
[![License](https://img.shields.io/badge/License-MIT-17C98B?style=for-the-badge)](LICENSE)
[![Tests](https://img.shields.io/badge/Tests-100%25%20Passing-brightgreen?style=for-the-badge&logo=pytest&logoColor=white)](tests/)

</div>

---

## 📖 Acerca de Stakio

**Stakio** es una aplicación de escritorio nativa, modular y ultra-rápida construida bajo el sistema de diseño **Stacksmith Forge**. Permite a desarrolladores y arquitectos de software seleccionar visualmente capas tecnológicas (Frontend, Backend, Bases de Datos, ORMs y librerías de soporte), validar compatibilidades semánticas y generar localmente todo el scaffolding del proyecto con dependencias reales y configuración de TypeScript estricta.

A diferencia de los asistentes genéricos o generadores simulados, Stakio es **100% local-first y en tiempo real**: se conecta directamente a la API oficial de `registry.npmjs.org`, crea archivos físicos estructurados en disco y ejecuta subprocesos con streaming CLI en vivo (`npm install`, `git init`) sin bloquear la interfaz.

---

## ✨ Características Principales

### 🚀 1. Launcher & Welcome Hub
- **Configuración Real**: Define el nombre y la carpeta destino con selector nativo de directorios.
- **Plantillas Populares (1 Clic)**: Presets probados y optimizados (*PERN Stack*, *Next.js Fullstack Pro*, *Fastify API Ultra-Fast*).
- **Diagnóstico en Background**: Detección asíncrona del entorno local (`Node.js` y `Git CLI`) sin retrasos al abrir la aplicación.

### 🏛️ 2. Compositor de Arquitectura (Paso 1)
- **Frontend / Cliente**: React 18 + Vite (TS), Next.js 14 (App Router), Vue 3 + Vite o Sin Frontend (API-only).
- **Backend / Servidor**: Node.js + Express (TS), Fastify (TS), NestJS modular o Sin Servidor (BaaS).
- **Persistencia & ORM**: PostgreSQL con Prisma ORM, PostgreSQL con Drizzle ORM, MongoDB con Mongoose o SQLite (`better-sqlite3`).
- **Sincronización Bidireccional**: Los cambios de nombre y ubicación física se propagan inmediatamente en la barra superior y en los manifiestos `package.json`.

### 📦 3. Explorador e Inteligencia npm con Filtros (Paso 2)
- **Filtros por Categoría**: Acceso instantáneo a paquetes de:
  - 📊 **Gráficos & Charts**: `recharts`, `chart.js`, `apexcharts`, `victory`.
  - 📋 **Tablas & Grids**: `@tanstack/react-table`, `ag-grid-react`, `react-data-grid`.
  - 🎨 **UI & Animación**: `lucide-react`, `framer-motion`, `tailwindcss`, `clsx`, `tailwind-merge`.
  - 🛡️ **Auth & Seguridad**: `jsonwebtoken`, `bcryptjs`, `helmet`, `cors`, `zod`.
  - ⚡ **API & Estado**: `@tanstack/react-query`, `axios`, `swr`.
  - 🗄️ **Base de Datos**: `@prisma/client`, `drizzle-orm`, `mongoose`.
  - 🛠️ **Utilidades**: `date-fns`, `dayjs`, `nanoid`, `dotenv`.
- **Búsqueda en Vivo**: Consulta en tiempo real contra `https://registry.npmjs.org/-/v1/search` con debouncing de 350ms.
- **Gestión Atómica en 1ms**: Separación clara entre `dependencies` de producción y `devDependencies`.

### 🔨 4. Forja y Generador de Código con Consola CLI (Paso 3)
- Scaffolding limpio de código TypeScript (`src/server.ts`, `prisma/schema.prisma`, `tsconfig.json`, `.env.example`, `.gitignore`, `README.md`).
- Terminal integrada con streaming en tiempo real de `stdout` y `stderr`.
- Botones de acción post-generación (*Abrir Carpeta* y *Abrir en VS Code*).

### 🌐 5. Sincronización con GitHub (Paso 4)
- Conexión vía Personal Access Token (PAT) con la API REST de GitHub.
- Creación automática de repositorios públicos o privados.
- Configuración de remote y push del commit inicial.

### 📊 6. Footer de Estado, Novedades & Feedback
- **Changelog Integrado**: Historial de versiones y notas de parche desacopladas en `config/changelog.json`.
- **Canal de Feedback Dual**: Acceso directo a GitHub Issues o formulario integrado con guardado local en `logs/feedback.json`.

---

## ⚡ Rendimiento y Arquitectura (60 FPS)

Stakio está diseñado para garantizar una experiencia fluida y reactiva:
- **Actualización In-Place**: Las tarjetas de paquetes actualizan su estado visual en 1 ms sin destruir ni redibujar listas completas.
- **Slim Widgets**: Reducción del 70% en el consumo de canvas de CustomTkinter.
- **Caché en Memoria (0ms)**: Cambio instantáneo entre categorías y vistas.
- **Ejecución Asíncrona (`AsyncWorker`)**: Todas las operaciones de red, subprocesos y diagnósticos se ejecutan fuera del hilo principal de la interfaz.

---

## 📁 Estructura del Proyecto

```text
Stakio app/
├── config/
│   ├── constants.py          # Tokens de diseño, opciones de stack, categorías y URLs de APIs
│   ├── presets.json          # Plantillas de arquitectura preconfiguradas
│   └── changelog.json        # Notas de versión y novedades del sistema
├── core/
│   ├── models.py             # Modelos fuertemente tipados (ProjectState, PackageInfo)
│   ├── npm_client.py         # Cliente HTTP oficial del registro de npm
│   ├── generator.py          # Motor de scaffolding y ensamblado de archivos TypeScript
│   ├── runner.py             # Ejecutor de subprocesos asíncronos con streaming CLI
│   ├── github_client.py      # Cliente REST API de GitHub para validación y push
│   └── workers.py            # Motor de concurrencia seguro para GUI y debouncing
├── theme/
│   ├── tokens.py             # Paleta Dark Forge (#0B1120, #00D9FF, #168BFF, etc.)
│   ├── typography.py         # Escala tipográfica y tuplas de fuentes seguras
│   └── components.py         # Estilos globales de inputs y widgets
├── ui/
│   ├── main_window.py        # Ventana principal y enrutador entre Welcome y Modo Arquitecto
│   ├── components/
│   │   ├── buttons.py        # Botones Primarios, Secundarios y Quick Actions
│   │   ├── changelog_modal.py# Modal de Novedades y Notas de Versión
│   │   ├── feedback_modal.py # Modal de Feedback y Reporte de Bugs
│   │   ├── footer_bar.py     # Barra inferior de estado (Footer / Status Bar)
│   │   ├── package_card.py   # Tarjeta interactiva y atómica de paquetes npm
│   │   ├── stack_card.py     # Tarjetas de selección por capa de arquitectura
│   │   ├── status_badge.py   # Badges de estado, salud de paquetes y compatibilidad
│   │   ├── step_indicator.py # Sidebar técnico con indicador cian y logotipo
│   │   ├── terminal_box.py   # Consola de streaming de logs CLI en tiempo real
│   │   └── topbar.py         # Barra superior con navegación y estado
│   └── views/
│       ├── welcome_view.py   # Pantalla inicial: Nombre, Ubicación física y Presets
│       ├── stack_view.py     # Paso 1: Configuración de Capas de Arquitectura
│       ├── npm_view.py       # Paso 2: Explorador e Inteligencia npm con filtros
│       ├── generate_view.py  # Paso 3: Consola de Forja y Scaffolding
│       └── github_view.py    # Paso 4: Sincronización y Publicación en GitHub
├── landing/
│   ├── index.html            # Landing page técnica en HTML5 + Tailwind CSS
│   └── LandingPage.tsx       # Componente modular en React
├── tests/
│   ├── test_core.py          # Pruebas unitarias de modelos, generador, npm y runner
│   └── test_ui.py            # Pruebas de integración de la UI, footer y changelog
├── Logo/
│   └── Logo.png              # Logotipo oficial de Stakio
├── main.py                   # Punto de entrada de la aplicación
├── requirements.txt          # Dependencias de Python
└── README.md                 # Documentación técnica
```

---

## 🛠️ Instalación y Puesta en Marcha

### Prerrequisitos
- **Python 3.10 o superior**
- **Node.js 18+ y npm** (para compilar e instalar los proyectos forjados)
- **Git** (opcional, para inicialización de repositorios y sync con GitHub)

### 1. Clonar el repositorio
```bash
git clone https://github.com/stakio-app/stakio.git
cd "Stakio app"
```

### 2. Crear entorno virtual (Recomendado)
```bash
# En Windows
python -m venv venv
.\venv\Scripts\activate

# En macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 4. Ejecutar Stakio
```bash
python main.py
```

---

## 🧪 Ejecución de Pruebas Automatizadas

La suite de pruebas valida la agregación de dependencias, la API de npm, la generación de código en disco, la ejecución CLI y los componentes gráficos:

```bash
python -m pytest -v
```

**Resultado esperado:**
```text
tests/test_core.py::test_models_dependency_aggregation PASSED [ 14%]
tests/test_core.py::test_npm_client_search             PASSED [ 28%]
tests/test_core.py::test_project_generator_scaffolding PASSED [ 42%]
tests/test_core.py::test_command_runner_execution      PASSED [ 57%]
tests/test_ui.py::test_theme_tokens                    PASSED [ 71%]
tests/test_ui.py::test_changelog_json_validity         PASSED [ 85%]
tests/test_ui.py::test_ui_initialization_and_welcome_flow PASSED [100%]
============================== 7 passed in 7.07s ==============================
```

---

## 🎨 Paleta de Tokens (Stacksmith Forge)

| Token | Código HEX | Rol Semántico |
| :--- | :--- | :--- |
| `bg_app` | `#0B1120` | Fondo principal profundo de la aplicación |
| `bg_sidebar` | `#0F172A` | Fondo de barra lateral y footer |
| `bg_surface` | `#111C30` | Fondo de tarjetas y paneles |
| `cyan` | `#00D9FF` | Acento primario, indicador activo y glow |
| `primary` | `#168BFF` | Azul eléctrico de acciones primarias |
| `emerald` | `#17C98B` | Estado de éxito, salud óptima y terminal |
| `amber` | `#FFC857` | Presets destacados y avisos |
| `border_subtle` | `#1E293B` | Bordes técnicos sutiles |

---

## 🤝 Contribuciones y Feedback

Las contribuciones son bienvenidas:
1. Haz un Fork del proyecto.
2. Crea una rama para tu feature (`git checkout -b feature/nueva-capa-stack`).
3. Haz commit de tus cambios (`git commit -m 'feat: soporte para Bun runtime'`).
4. Haz push a la rama (`git push origin feature/nueva-capa-stack`).
5. Abre un **Pull Request**.

Si encuentras algún problema o deseas proponer mejoras, utiliza nuestro [Centro de Feedback](https://github.com/stakio-app/stakio/issues/new) o el botón **💬 Enviar Feedback** en la barra inferior de la aplicación.

---

## 📄 Licencia

Este proyecto está bajo la Licencia MIT. Consulta el archivo [LICENSE](LICENSE) para más detalles.

<div align="center">
Desarrollado con ⚡ y precisión para la comunidad de desarrolladores.
</div>
