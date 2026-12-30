#!/usr/bin/env python3
"""Nexvar Launcher — GTK 4 desktop application launcher."""

from __future__ import annotations

import configparser
import json
import os
import shlex
import shutil
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any


CATEGORY_MAP = {
    "AudioVideo": "MEDIA",
    "Development": "DEV",
    "Education": "EDUCATION",
    "Game": "GAMES",
    "Graphics": "GRAPHICS",
    "Network": "INTERNET",
    "Office": "OFFICE",
    "Settings": "SYSTEM",
    "System": "SYSTEM",
    "Utility": "UTILITY",
}

MIN_UI_SCALE = 0.75
MAX_UI_SCALE = 1.50

UI_STYLES = ("minimal", "apple")
SUPPORTED_LANGUAGES = ("en", "id")

DEFAULT_PREFS = {
    "favorites": [],
    "recent": [],
    "theme": "system",
    "ui_style": "minimal",
    "view_mode": "grid",
    "sort_mode": "name_asc",
    "ui_scale": 1.0,
    "show_splash": True,
    "language": "en",
}


def clamp_ui_scale(value: Any) -> float:
    """Normalize UI scale into a safe, crisp step between 75% and 150%."""
    try:
        numeric = float(value)
    except (TypeError, ValueError):
        return 1.0
    if numeric != numeric:  # NaN guard
        return 1.0
    clamped = max(MIN_UI_SCALE, min(MAX_UI_SCALE, numeric))
    return round(clamped * 20) / 20


@dataclass(frozen=True)
class DesktopApp:
    desktop_id: str
    name: str
    command: str
    icon: str
    categories: tuple[str, ...]
    comment: str
    terminal: bool
    desktop_file: str = ""

    @property
    def category(self) -> str:
        for item in self.categories:
            if item in CATEGORY_MAP:
                return CATEGORY_MAP[item]
        return "OTHER"

    @property
    def initials(self) -> str:
        words = [word for word in self.name.replace("-", " ").split() if word]
        if not words:
            return "•"
        if len(words) == 1:
            return words[0][:2].upper()
        return f"{words[0][0]}{words[1][0]}".upper()


@dataclass
class Preferences:
    favorites: set[str] = field(default_factory=set)
    recent: list[str] = field(default_factory=list)
    theme: str = "system"
    ui_style: str = "minimal"
    view_mode: str = "grid"
    sort_mode: str = "name_asc"
    ui_scale: float = 1.0
    show_splash: bool = True
    language: str = "en"

    def to_dict(self) -> dict[str, Any]:
        return {
            "favorites": sorted(self.favorites),
            "recent": self.recent[:20],
            "theme": self.theme if self.theme in ("system", "light", "dark") else "system",
            "ui_style": self.ui_style if self.ui_style in UI_STYLES else "minimal",
            "view_mode": self.view_mode if self.view_mode in ("grid", "list") else "grid",
            "sort_mode": (
                self.sort_mode
                if self.sort_mode in ("name_asc", "name_desc", "recent", "category")
                else "name_asc"
            ),
            "ui_scale": clamp_ui_scale(self.ui_scale),
            "show_splash": bool(self.show_splash),
            "language": self.language if self.language in SUPPORTED_LANGUAGES else "en",
        }


def preferences_path() -> Path:
    config_home = Path(os.environ.get("XDG_CONFIG_HOME", Path.home() / ".config"))
    return config_home / "nexvar-launcher" / "preferences.json"


def _legacy_preferences_path() -> Path:
    config_home = Path(os.environ.get("XDG_CONFIG_HOME", Path.home() / ".config"))
    return config_home / "hak5-launcher" / "preferences.json"


def load_preferences(path: Path | None = None) -> tuple[Preferences, str | None]:
    target = path if path is not None else preferences_path()
    try:
        raw = json.loads(target.read_text(encoding="utf-8"))
    except FileNotFoundError:
        if path is not None:
            return Preferences(), None
        try:
            raw = json.loads(_legacy_preferences_path().read_text(encoding="utf-8"))
        except FileNotFoundError:
            return Preferences(), None
        except (OSError, json.JSONDecodeError) as error:
            return Preferences(), f"Preference warning: {error}"
    except (OSError, json.JSONDecodeError) as error:
        return Preferences(), f"Preference warning: {error}"

    if not isinstance(raw, dict):
        return Preferences(), None

    favorites = raw.get("favorites", [])
    recent = raw.get("recent", [])
    theme = raw.get("theme", "system")
    ui_style = raw.get("ui_style", "minimal")
    view_mode = raw.get("view_mode", "grid")
    sort_mode = raw.get("sort_mode", "name_asc")
    ui_scale = clamp_ui_scale(raw.get("ui_scale", 1.0))
    show_splash = raw.get("show_splash", True)
    language = raw.get("language", "en")

    return (
        Preferences(
            favorites={item for item in favorites if isinstance(item, str)}
            if isinstance(favorites, list)
            else set(),
            recent=[item for item in recent if isinstance(item, str)][:20]
            if isinstance(recent, list)
            else [],
            theme=theme if theme in ("system", "light", "dark") else "system",
            ui_style=ui_style if ui_style in UI_STYLES else "minimal",
            view_mode=view_mode if view_mode in ("grid", "list") else "grid",
            sort_mode=(
                sort_mode
                if sort_mode in ("name_asc", "name_desc", "recent", "category")
                else "name_asc"
            ),
            ui_scale=ui_scale,
            show_splash=show_splash if isinstance(show_splash, bool) else True,
            language=language if language in SUPPORTED_LANGUAGES else "en",
        ),
        None,
    )


def save_preferences(prefs: Preferences, path: Path | None = None) -> str | None:
    target = path if path is not None else preferences_path()
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(json.dumps(prefs.to_dict(), indent=2), encoding="utf-8")
    except OSError as error:
        return f"Unable to save preferences: {error}"
    return None


def desktop_roots() -> list[Path]:
    roots: list[Path] = []
    user_data = os.environ.get("XDG_DATA_HOME", str(Path.home() / ".local/share"))
    roots.append(Path(user_data) / "applications")
    roots.extend(
        Path(base) / "applications"
        for base in os.environ.get("XDG_DATA_DIRS", "/usr/local/share:/usr/share").split(":")
        if base
    )
    return roots


def discover_apps(roots: list[Path] | None = None) -> list[DesktopApp]:
    """Read installed .desktop launchers, preferring user entries over system ones."""
    entries: dict[str, DesktopApp] = {}
    seen_ids: set[str] = set()

    for root in roots if roots is not None else desktop_roots():
        if not root.is_dir():
            continue
        for file_path in sorted(root.rglob("*.desktop")):
            desktop_id = file_path.relative_to(root).as_posix().replace("/", "-")
            if desktop_id in seen_ids:
                continue
            seen_ids.add(desktop_id)

            parser = configparser.ConfigParser(interpolation=None, strict=False)
            parser.optionxform = str
            try:
                with file_path.open(encoding="utf-8", errors="replace") as desktop_file:
                    parser.read_file(desktop_file)
            except (OSError, configparser.Error):
                continue

            entry = parser["Desktop Entry"] if parser.has_section("Desktop Entry") else {}
            if (
                not entry
                or entry.get("Type") != "Application"
                or entry.get("Hidden", "").lower() == "true"
                or entry.get("NoDisplay", "").lower() == "true"
                or not entry.get("Name", "").strip()
                or not entry.get("Exec", "").strip()
            ):
                continue

            categories = tuple(filter(None, entry.get("Categories", "").split(";")))
            entries[desktop_id] = DesktopApp(
                desktop_id=desktop_id,
                name=entry.get("Name", "").strip(),
                command=entry.get("Exec", "").strip(),
                icon=entry.get("Icon", "").strip(),
                categories=categories,
                comment=entry.get("Comment", "").strip(),
                terminal=entry.get("Terminal", "").lower() == "true",
                desktop_file=str(file_path),
            )

    return sorted(entries.values(), key=lambda app: app.name.casefold())


def filter_and_sort_apps(
    apps: list[DesktopApp],
    *,
    category: str = "ALL",
    query: str = "",
    favorites: set[str] | None = None,
    recent: list[str] | None = None,
    sort_mode: str = "name_asc",
) -> list[DesktopApp]:
    """Filter installed apps by category/search query and apply selected ordering."""
    fav_set = favorites or set()
    recent_list = recent or []
    recent_rank = {desktop_id: idx for idx, desktop_id in enumerate(recent_list)}
    needle = query.strip().casefold()

    source = apps
    if category == "RECENT":
        app_by_id = {app.desktop_id: app for app in apps}
        source = [app_by_id[item] for item in recent_list if item in app_by_id]

    filtered: list[DesktopApp] = []
    for app in source:
        if category == "FAVORITES" and app.desktop_id not in fav_set:
            continue
        if category not in ("ALL", "FAVORITES", "RECENT") and app.category != category:
            continue
        if needle:
            searchable = f"{app.name} {app.comment} {app.category} {app.desktop_id}".casefold()
            if needle not in searchable:
                continue
        filtered.append(app)

    if category == "RECENT" and sort_mode == "name_asc":
        return filtered
    if sort_mode == "name_desc":
        return sorted(filtered, key=lambda app: app.name.casefold(), reverse=True)
    if sort_mode == "recent":
        return sorted(
            filtered,
            key=lambda app: (recent_rank.get(app.desktop_id, 10_000), app.name.casefold()),
        )
    if sort_mode == "category":
        return sorted(filtered, key=lambda app: (app.category, app.name.casefold()))
    return sorted(filtered, key=lambda app: app.name.casefold())


def command_for_app(app: DesktopApp) -> list[str]:
    """Expand desktop-entry field codes and return a safe argv for Popen."""
    tokens = shlex.split(app.command)
    command: list[str] = []
    field_codes = {"%f", "%F", "%u", "%U"}
    for token in tokens:
        if token in field_codes:
            continue
        if token == "%i":
            if app.icon:
                command.extend(("--icon", app.icon))
            continue
        token = token.replace("%%", "\0")
        token = token.replace("%c", app.name).replace("%k", app.desktop_file)
        for code in field_codes:
            token = token.replace(code, "")
        command.append(token.replace("\0", "%"))
    if not command:
        raise ValueError(f"Entri {app.name!r} tidak memiliki perintah yang dapat dijalankan.")
    if app.terminal:
        terminal = (
            shutil.which("x-terminal-emulator")
            or shutil.which("kitty")
            or shutil.which("alacritty")
            or shutil.which("ghostty")
            or shutil.which("wezterm")
            or shutil.which("foot")
            or shutil.which("gnome-terminal")
            or shutil.which("xterm")
        )
        if not terminal:
            raise FileNotFoundError(
                "Aplikasi ini membutuhkan terminal, tetapi tidak ada emulator terminal yang ditemukan."
            )
        command = [terminal, "-e", *command]
    return command


def _has_gtk4() -> bool:
    try:
        import gi

        gi.require_version("Gtk", "4.0")
        gi.require_version("Adw", "1")
        from gi.repository import Adw, Gtk  # noqa: F401
    except Exception:
        return False
    return True


def _reexec_system_python_for_gtk() -> None:
    """If launched from a venv without PyGObject, transparently switch to system python3."""
    if os.environ.get("NEXVAR_NO_REEXEC", os.environ.get("HAK5_NO_REEXEC")) == "1":
        return
    for candidate in ("/usr/bin/python3", shutil.which("python3")):
        if not candidate:
            continue
        if Path(candidate).resolve() == Path(sys.executable).resolve():
            continue
        probe = subprocess.run(
            [
                candidate,
                "-c",
                "import gi; gi.require_version('Gtk','4.0'); gi.require_version('Adw','1')",
            ],
            capture_output=True,
            check=False,
        )
        if probe.returncode == 0:
            os.environ["NEXVAR_NO_REEXEC"] = "1"
            os.execv(candidate, [candidate, str(Path(__file__).resolve()), *sys.argv[1:]])


def main() -> int:
    if not _has_gtk4():
        _reexec_system_python_for_gtk()
        raise SystemExit(
            "Nexvar Launcher requires GTK 4 and Libadwaita (python3-gi / pygobject). "
            "Run with: python3 app.py"
        )

    from ui_gtk import run_launcher

    return run_launcher()


if __name__ == "__main__":
    raise SystemExit(main())
