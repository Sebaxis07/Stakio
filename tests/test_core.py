"""
Pruebas automatizadas de unidad e integración para el núcleo de Stakio.
"""

import os
import shutil
import tempfile
import json
import pytest
from core.models import ProjectState, PackageInfo
from core.npm_client import NpmClient
from core.generator import ProjectGenerator
from core.runner import CommandRunner


def test_models_dependency_aggregation():
    state = ProjectState(
        project_name="test-app",
        frontend_key="react_vite_ts",
        backend_key="node_express_ts",
        database_key="postgres_prisma"
    )
    
    state.custom_packages.append(PackageInfo(name="zod", version="3.23.8", is_dev=False))
    state.custom_packages.append(PackageInfo(name="tailwindcss", version="3.4.7", is_dev=True))

    deps = state.get_all_dependencies()
    dev_deps = state.get_all_dev_dependencies()

    assert "react" in deps
    assert "express" in deps
    assert "@prisma/client" in deps
    assert "zod" in deps

    assert "vite" in dev_deps
    assert "prisma" in dev_deps
    assert "tailwindcss" in dev_deps
    print("✅ test_models_dependency_aggregation passed.")


def test_npm_client_search():
    client = NpmClient(timeout=10)
    results = client.search_packages("zod", size=5)

    assert len(results) > 0
    names = [p.name for p in results]
    assert "zod" in names
    
    zod_pkg = next(p for p in results if p.name == "zod")
    assert zod_pkg.version != ""
    assert "https://www.npmjs.com/package/zod" in zod_pkg.npm_url
    print(f"✅ test_npm_client_search passed. Found {len(results)} packages for 'zod'.")


def test_project_generator_scaffolding():
    temp_dir = tempfile.mkdtemp(prefix="stakio_test_")
    try:
        state = ProjectState(
            project_name="my-demo-service",
            target_directory=temp_dir,
            frontend_key="react_vite_ts",
            backend_key="node_express_ts",
            database_key="postgres_prisma"
        )
        state.custom_packages.append(PackageInfo(name="zod", version="3.23.8", is_dev=False))

        generator = ProjectGenerator(state)
        success, message, created_files = generator.generate_project()

        assert success is True
        assert len(created_files) > 0

        # Verificar existencia de archivos clave
        project_root = generator.project_path
        assert (project_root / "package.json").exists()
        assert (project_root / "tsconfig.json").exists()
        assert (project_root / ".gitignore").exists()
        assert (project_root / ".env.example").exists()
        assert (project_root / "README.md").exists()
        assert (project_root / "src" / "server.ts").exists()
        assert (project_root / "prisma" / "schema.prisma").exists()

        # Validar JSON de package.json
        with open(project_root / "package.json", "r", encoding="utf-8") as f:
            pkg_json = json.load(f)

        assert pkg_json["name"] == "my-demo-service"
        assert "express" in pkg_json["dependencies"]
        assert "react" in pkg_json["dependencies"]
        assert "zod" in pkg_json["dependencies"]
        assert "prisma" in pkg_json["devDependencies"]

        print(f"✅ test_project_generator_scaffolding passed. Generated {len(created_files)} files.")
    finally:
        shutil.rmtree(temp_dir, ignore_errors=True)


def test_command_runner_execution():
    runner = CommandRunner()
    logs = []

    def _on_log(line: str, is_err: bool):
        logs.append(line)

    code = runner.execute_command_stream(["python", "--version"], cwd=os.getcwd(), on_line=_on_log)
    assert code == 0
    assert len(logs) > 0
    assert any("Python" in line or "🚀" in line for line in logs)
    print("✅ test_command_runner_execution passed.")


if __name__ == "__main__":
    test_models_dependency_aggregation()
    test_npm_client_search()
    test_project_generator_scaffolding()
    test_command_runner_execution()
    print("\n🎉 Todas las pruebas del núcleo pasaron exitosamente.")
