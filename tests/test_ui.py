"""
Pruebas de inicialización, Welcome Hub, navegación, FooterBar y modales de Stakio (Stacksmith Forge).
"""

import os
import json
import pytest
from pathlib import Path
from theme.tokens import COLORS, RADIUS, SPACING, STACK_LAYER_COLORS
from core.models import ProjectState
from ui.main_window import MainWindow
from ui.components.terminal_box import TerminalBox
from ui.components.step_indicator import StepIndicator
from ui.components.status_badge import ProjectStatusBadge, HealthBadge
from ui.components.buttons import PrimaryButton, SecondaryButton, QuickActionCard
from ui.components.changelog_modal import ChangelogModal
from ui.components.feedback_modal import FeedbackModal


def test_theme_tokens():
    assert COLORS["bg_app"] == "#0B1120"
    assert COLORS["bg_sidebar"] == "#0F172A"
    assert COLORS["primary"] == "#168BFF"
    assert COLORS["cyan"] == "#00D9FF"
    assert COLORS["emerald"] == "#17C98B"
    assert COLORS["amber"] == "#FFC857"
    assert STACK_LAYER_COLORS["frontend"] == "#168BFF"
    assert RADIUS["md"] == 8
    print("✅ test_theme_tokens passed.")


def test_changelog_json_validity():
    changelog_path = Path("config/changelog.json")
    assert changelog_path.exists()
    with open(changelog_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    assert len(data) > 0
    assert data[0]["version"] == "1.0.0"
    assert len(data[0]["highlights"]) > 0
    print("✅ test_changelog_json_validity passed.")


def test_ui_initialization_and_welcome_flow():
    app = MainWindow()
    assert app.winfo_exists()
    assert app.active_mode == "welcome"
    assert hasattr(app, "welcome_view")
    assert hasattr(app, "topbar")
    assert hasattr(app, "sidebar")
    assert hasattr(app, "footer_bar")

    # 1. Probar ingreso de Nombre y Ubicación en Welcome Hub
    app.welcome_view.proj_name_entry.delete(0, "end")
    app.welcome_view.proj_name_entry.insert(0, "mi-super-api-real")
    app.welcome_view.proj_dir_entry.delete(0, "end")
    app.welcome_view.proj_dir_entry.insert(0, os.path.abspath("."))
    app.welcome_view._sync_inputs_to_state()

    assert app.project_state.project_name == "mi-super-api-real"
    assert app.project_state.target_directory == os.path.abspath(".")

    # 2. Transición al Modo Arquitecto
    app.open_architect_mode(step_index=0)
    assert app.active_mode == "architect"
    assert len(app.views) == 4
    assert app.current_step == 0

    # 3. Verificar que el nombre y ubicación se reflejan exactamente en el Modo Arquitecto y Topbar
    assert app.topbar.project_name_label.cget("text") == "mi-super-api-real"
    assert app.stack_view.name_entry.get() == "mi-super-api-real"
    assert app.stack_view.dir_entry.get() == os.path.abspath(".")

    # 4. Probar navegación de pasos y filtrado de categorías en npm
    app.set_step(1)
    assert app.current_step == 1
    assert hasattr(app.npm_view, "category_buttons")
    assert "charts" in app.npm_view.category_buttons
    assert "tables" in app.npm_view.category_buttons

    # Aplicar filtro de charts
    app.npm_view._apply_category_filter("charts")
    assert app.npm_view.selected_category_id == "charts"
    assert len(app.npm_view.search_results) > 0
    assert any("recharts" in p.name for p in app.npm_view.search_results)

    # Aplicar filtro de tables
    app.npm_view._apply_category_filter("tables")
    assert app.npm_view.selected_category_id == "tables"
    assert any("table" in p.name for p in app.npm_view.search_results)

    # 5. Probar retorno al Welcome Hub
    app.show_welcome_hub()
    assert app.active_mode == "welcome"

    # Cerrar la ventana al terminar el test
    app.destroy()
    print("✅ test_ui_initialization_and_welcome_flow passed.")


if __name__ == "__main__":
    test_theme_tokens()
    test_changelog_json_validity()
    test_ui_initialization_and_welcome_flow()
