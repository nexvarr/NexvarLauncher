"""GTK 4 + Libadwaita Liquid Glass UI for Nexvar Launcher."""

from __future__ import annotations

import os
import shlex
import shutil
import subprocess
import threading
import time
from pathlib import Path
from typing import Callable
from urllib.parse import urlparse

import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")
from gi.repository import Adw, Gdk, GdkPixbuf, Gio, GLib, Gtk, Pango  # noqa: E402

from app import (  # noqa: E402
    MAX_UI_SCALE,
    MIN_UI_SCALE,
    DesktopApp,
    Preferences,
    clamp_ui_scale,
    command_for_app,
    discover_apps,
    filter_and_sort_apps,
    load_preferences,
    save_preferences,
)
from blackarch import (  # noqa: E402
    SECURITY_TOOL_SECTIONS,
    SecurityTool,
    filter_favorite_security_tools,
    filter_security_tools,
    group_label,
    install_command_for_tool,
    launch_command_for_tool,
    load_blackarch_tools,
    security_tool_favorite_key,
    security_group_filter,
)
from ui_style import CATEGORY_META, build_css, category_css_slug  # noqa: E402
from ui_i18n import LANGUAGE_OPTIONS, translate  # noqa: E402

SCALE_PRESETS: tuple[float, ...] = (0.80, 0.90, 1.00, 1.15, 1.30)
SECURITY_TOOLS_PAGE_SIZE = 32
SECURITY_CARD_THEME_BY_SECTION = {
    "recon-intelligence": "cyan",
    "web-database": "emerald",
    "exploitation-post-ex": "red",
    "password-crypto": "amber",
    "network-sniffing": "cyan",
    "wireless-hardware": "violet",
    "reverse-malware": "sky",
    "forensics-defense": "sky",
    "platform-utilities": "blue",
}
SECURITY_CARD_ACCENTS = {
    "cyan": "#06b6d4",
    "emerald": "#10b981",
    "red": "#ef4444",
    "amber": "#f59e0b",
    "violet": "#8b5cf6",
    "sky": "#38bdf8",
    "blue": "#3b82f6",
}
SECURITY_CARD_SVG_ART = {
    "cyan": (
        '<circle cx="90" cy="50" r="36"/><circle cx="90" cy="50" r="24"/>'
        '<circle cx="90" cy="50" r="12"/><path d="M90 14v72M54 50h72M90 50l27-27"/>'
        '<circle cx="65" cy="31" r="3" fill="ACCENT"/><circle cx="111" cy="69" r="3" fill="ACCENT"/>'
    ),
    "emerald": (
        '<ellipse cx="68" cy="24" rx="33" ry="9"/><path d="M35 24v47c0 5 15 9 33 9s33-4 33-9V24"/>'
        '<path d="M35 40c0 5 15 9 33 9s33-4 33-9M35 56c0 5 15 9 33 9s33-4 33-9"/>'
        '<path d="M101 35h25l8-8M101 51h34M101 67h25l8 8"/>'
        '<circle cx="137" cy="27" r="3" fill="ACCENT"/><circle cx="138" cy="51" r="3" fill="ACCENT"/>'
        '<circle cx="137" cy="75" r="3" fill="ACCENT"/>'
    ),
    "red": (
        '<circle cx="90" cy="50" r="34"/><circle cx="90" cy="50" r="13"/>'
        '<path d="M90 7v24M90 69v24M47 50H23M157 50h-24"/>'
        '<path d="M78 44v-8h8M102 44v-8h-8M78 56v8h8M102 56v8h-8"/>'
        '<circle cx="90" cy="50" r="3" fill="ACCENT"/>'
    ),
    "amber": (
        '<circle cx="57" cy="47" r="22"/><circle cx="57" cy="47" r="8"/>'
        '<path d="M78 47h69v12h-14v-8h-13v8h-13v-8H94v8H78"/>'
    ),
    "violet": (
        '<path d="M48 40Q90 5 132 40M60 54Q90 29 120 54M73 68Q90 55 107 68"/>'
        '<circle cx="90" cy="79" r="5" fill="ACCENT"/>'
        '<path d="M117 75c7-13 13 13 20 0s13 13 20 0"/>'
    ),
    "sky": (
        '<rect x="22" y="18" width="42" height="25" rx="5"/><rect x="115" y="18" width="42" height="25" rx="5"/>'
        '<rect x="68" y="60" width="44" height="25" rx="5"/>'
        '<path d="M64 30h43l8 0M43 43v29h25M136 43v17"/>'
        '<path d="m105 25 8 5-8 5M63 67l5 5-5 5M130 53l6 7 6-7"/>'
    ),
    "blue": (
        '<rect x="38" y="18" width="44" height="28" rx="5"/><rect x="98" y="18" width="44" height="28" rx="5"/>'
        '<rect x="38" y="56" width="44" height="28" rx="5"/><rect x="98" y="56" width="44" height="28" rx="5"/>'
        '<path d="M49 28h22M109 28h22M49 66h22M109 66h22"/>'
    ),
}

SORT_OPTIONS: tuple[tuple[str, str], ...] = (
    ("name_asc", "Name (A–Z)"),
    ("name_desc", "Name (Z–A)"),
    ("recent", "Recently Opened"),
    ("category", "Category"),
)

EXTRA_ICON_DIRS = (
    Path.home() / ".local/share/icons",
    Path.home() / ".local/share/pixmaps",
    Path("/usr/share/pixmaps"),
)


def _environment_value(name: str, default: str = "") -> str:
    return os.environ.get(
        f"NEXVAR_{name}",
        os.environ.get(f"HAK5_{name}", default),
    )


def _pick_icon_name(theme: Gtk.IconTheme, meta: dict[str, str]) -> str:
    primary = meta.get("icon", "")
    if primary and theme.has_icon(primary):
        return primary
    fallback = meta.get("fallback_icon", "application-x-executable-symbolic")
    if theme.has_icon(fallback):
        return fallback
    return "application-x-executable-symbolic"


def _find_pixmap_file(icon_name: str) -> Path | None:
    if not icon_name:
        return None
    direct = Path(icon_name)
    if direct.is_file():
        return direct
    for base in EXTRA_ICON_DIRS:
        if not base.is_dir():
            continue
        for ext in ("", ".svg", ".png", ".xpm", ".webp"):
            candidate = base / f"{icon_name}{ext}"
            if candidate.is_file():
                return candidate
    return None


def _build_app_icon(
    app: DesktopApp,
    theme: Gtk.IconTheme,
    *,
    pixel_size: int = 34,
    box_size: int = 50,
    well_class: str = "icon-well",
    mono_class: str = "monogram-label",
) -> Gtk.Widget:
    """Create a crisp HiDPI app icon inside a fixed-size frosted squircle well."""
    well = Gtk.Box(
        halign=Gtk.Align.START,
        valign=Gtk.Align.CENTER,
        hexpand=False,
        vexpand=False,
    )
    well.set_size_request(box_size, box_size)
    well.add_css_class(well_class)

    icon_name = app.icon.strip()
    image: Gtk.Image | None = None

    if icon_name:
        if Path(icon_name).is_file():
            try:
                pixbuf = GdkPixbuf.Pixbuf.new_from_file_at_scale(
                    icon_name, pixel_size, pixel_size, True
                )
                image = Gtk.Image.new_from_paintable(Gdk.Texture.new_for_pixbuf(pixbuf))
            except GLib.Error:
                image = None
        elif theme.has_icon(icon_name):
            image = Gtk.Image.new_from_icon_name(icon_name)
        elif theme.has_icon(Path(icon_name).stem):
            image = Gtk.Image.new_from_icon_name(Path(icon_name).stem)
        else:
            pixmap = _find_pixmap_file(icon_name)
            if pixmap is not None:
                try:
                    pixbuf = GdkPixbuf.Pixbuf.new_from_file_at_scale(
                        str(pixmap), pixel_size, pixel_size, True
                    )
                    image = Gtk.Image.new_from_paintable(Gdk.Texture.new_for_pixbuf(pixbuf))
                except GLib.Error:
                    image = None

    if image is not None:
        image.set_pixel_size(pixel_size)
        image.set_hexpand(True)
        image.set_vexpand(True)
        image.set_halign(Gtk.Align.CENTER)
        image.set_valign(Gtk.Align.CENTER)
        well.append(image)
        return well

    well.add_css_class(f"{category_css_slug(app.category)}-squircle")
    label = Gtk.Label(
        label=app.initials,
        hexpand=True,
        vexpand=True,
        halign=Gtk.Align.CENTER,
        valign=Gtk.Align.CENTER,
    )
    label.add_css_class(mono_class)
    well.append(label)
    return well


class NexvarLauncherWindow(Adw.ApplicationWindow):
    def __init__(self, application: Adw.Application) -> None:
        super().__init__(application=application)
        self.set_title("Nexvar Launcher")
        self.set_default_size(1220, 820)
        self.set_size_request(860, 600)
        self.add_css_class("nexvar-window")

        self.style_manager = Adw.StyleManager.get_default()
        self.display = Gdk.Display.get_default()
        self.icon_theme = Gtk.IconTheme.get_for_display(self.display)

        self.prefs, pref_warning = load_preferences()
        env_theme = _environment_value("FORCE_THEME").strip().lower()
        if env_theme in ("light", "dark"):
            self.prefs.theme = env_theme
        env_view = _environment_value("FORCE_VIEW").strip().lower()
        if env_view in ("grid", "list"):
            self.prefs.view_mode = env_view
        env_scale = _environment_value("FORCE_SCALE").strip()
        if env_scale:
            self.prefs.ui_scale = clamp_ui_scale(env_scale)
        env_style = _environment_value("FORCE_STYLE").strip().lower()
        if env_style in ("minimal", "apple"):
            self.prefs.ui_style = env_style
        self.current_language = self.prefs.language
        self._pref_warning = pref_warning

        self.apps: list[DesktopApp] = []
        self.filtered_apps: list[DesktopApp] = []
        self.security_tools: list[SecurityTool] = []
        self.filtered_security_tools: list[SecurityTool] = []
        self.blackarch_db_available = False
        self._security_thumbnail_cache: dict[tuple[str, int, int], Gdk.Texture] = {}
        self.security_tools_page_limit = SECURITY_TOOLS_PAGE_SIZE
        self._last_security_query = ""
        self.security_section = "ALL"
        self.security_subtab = "ALL"
        self.active_category = _environment_value("INITIAL_CATEGORY", "ALL").upper()
        self.nav_buttons: dict[str, Gtk.Button] = {}
        self.nav_counts: dict[str, Gtk.Label] = {}
        self._toast_source_id: int | None = None
        self._scale_debounce_id: int | None = None
        self._css_provider = Gtk.CssProvider()
        self._css_provider.connect("parsing-error", self._on_css_error)

        Gtk.StyleContext.add_provider_for_display(
            self.display,
            self._css_provider,
            Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION,
        )
        self.style_manager.connect("notify::dark", lambda *_: self._apply_theme())

        self._build_layout()
        self._translate_widget_tree(self.get_content())
        self._setup_shortcuts()
        self._apply_theme()

        force_splash = _environment_value("HOLD_SPLASH") == "1"
        if self.prefs.show_splash or force_splash:
            self._start_splash_boot(hold=force_splash)
        else:
            self.splash_revealer.set_reveal_child(False)
            self.splash_revealer.set_visible(False)
            self.refresh_apps(silent=True)
            self.select_category(self.active_category)
            self._post_ready_feedback()

        if _environment_value("OPEN_SETTINGS") == "1":
            GLib.timeout_add(350, lambda: (self.show_settings(), False)[1])

    def _post_ready_feedback(self) -> None:
        if self._pref_warning:
            self.show_toast(self._t(self._pref_warning), kind="warn")
        else:
            self.show_toast(
                self._t("Ready · {count} apps indexed").format(count=len(self.apps)),
                kind="ok",
                timeout_ms=2200,
            )

    def _s(self, value: float) -> int:
        return max(1, round(value * self.prefs.ui_scale))

    def _t(self, text: str) -> str:
        return translate(text, self.current_language)

    def _translate_widget_tree(self, widget: Gtk.Widget | None) -> None:
        if widget is None:
            return
        if isinstance(widget, Gtk.Label):
            widget.set_text(self._t(widget.get_text()))
        if isinstance(widget, Gtk.Button) and widget.get_label() is not None:
            widget.set_label(self._t(widget.get_label() or ""))
        tooltip = widget.get_tooltip_text()
        if tooltip:
            widget.set_tooltip_text(self._t(tooltip))
        child = widget.get_first_child()
        while child is not None:
            self._translate_widget_tree(child)
            child = child.get_next_sibling()

    def _on_css_error(
        self, _provider: Gtk.CssProvider, section: Gtk.CssSection, error: GLib.Error
    ) -> None:
        loc = section.get_start_location()
        print(f"[CSS] line {loc.lines + 1}: {error.message}", flush=True)

    def _is_dark_active(self) -> bool:
        if self.prefs.theme == "dark":
            return True
        if self.prefs.theme == "light":
            return False
        return bool(self.style_manager.get_dark())

    def _apply_theme(self) -> None:
        dark = self._is_dark_active()
        style = self.prefs.ui_style if self.prefs.ui_style in ("minimal", "apple") else "minimal"
        self._css_provider.load_from_string(build_css(dark, self.prefs.ui_scale, style))
        self.theme_icon.set_from_icon_name(
            "weather-clear-symbolic" if dark else "weather-clear-night-symbolic"
        )
        self.theme_btn.set_tooltip_text(
            self._t("Switch to Light mode (Ctrl+D)")
            if dark
            else self._t("Switch to Dark mode (Ctrl+D)")
        )
        pct = int(round(self.prefs.ui_scale * 100))
        style_label = self._t("Minimal" if style == "minimal" else "Apple")
        mode_label = self._t("Dark" if dark else "Light")
        self.mode_footer_label.set_text(f"{style_label} {mode_label} · {pct}%")
        if hasattr(self, "brand_sub_label"):
            self.brand_sub_label.set_text(
                self._t("APP LAUNCHER" if style == "minimal" else "APPLE STYLE")
            )
        if hasattr(self, "splash_subtitle_label"):
            self.splash_subtitle_label.set_text(
                self._t("MINIMAL LAUNCHER" if style == "minimal" else "APPLE STYLE EXPERIENCE")
            )
        if hasattr(self, "sidebar_widget"):
            self.sidebar_widget.set_size_request(self._s(248), -1)
        if hasattr(self, "brand_badge_widget"):
            badge_sz = self._s(36 if style == "minimal" else 40)
            self.brand_badge_widget.set_size_request(badge_sz, badge_sz)

    def set_ui_style(self, style: str, *, announce: bool = True) -> None:
        if style not in ("minimal", "apple"):
            return
        self.prefs.ui_style = style
        save_preferences(self.prefs)
        self._apply_theme()
        self.render_apps()
        if announce:
            label = self._t("Minimal" if style == "minimal" else "Apple")
            self.show_toast(
                self._t("Style switched to {style}").format(style=label),
                kind="ok",
            )

    def set_language(self, language: str) -> None:
        if language not in {"en", "id"} or language == self.prefs.language:
            return
        previous_language = self.prefs.language
        self.prefs.language = language
        error = save_preferences(self.prefs)
        if error:
            self.prefs.language = previous_language
            self.show_toast(error, kind="err")
            return
        self.show_toast(
            self._t("Restart the launcher to apply the selected language."),
            kind="ok",
            timeout_ms=3600,
        )

    def set_ui_scale(self, value: float, *, announce: bool = True, immediate: bool = True) -> None:
        new_scale = clamp_ui_scale(value)
        self.prefs.ui_scale = new_scale
        save_preferences(self.prefs)

        def _commit() -> bool:
            self._scale_debounce_id = None
            self._apply_theme()
            self.render_apps()
            if announce:
                self.show_toast(
                    self._t("UI scale set to {percent}%").format(
                        percent=int(round(new_scale * 100))
                    ),
                    kind="ok",
                )
            return False

        if self._scale_debounce_id is not None:
            GLib.source_remove(self._scale_debounce_id)
            self._scale_debounce_id = None
        if immediate:
            _commit()
        else:
            self._scale_debounce_id = GLib.timeout_add(55, _commit)

    def nudge_ui_scale(self, delta: float) -> None:
        self.set_ui_scale(self.prefs.ui_scale + delta, announce=True, immediate=True)

    def _start_splash_boot(self, *, hold: bool = False) -> None:
        self.splash_revealer.set_visible(True)
        self.splash_revealer.set_reveal_child(True)
        self.splash_status.set_text("Scanning installed applications…")
        self.splash_progress.set_fraction(0.22)

        def _worker() -> None:
            started = time.monotonic()
            GLib.idle_add(self._set_splash_progress, 0.42, "Reading .desktop entries…")
            try:
                apps = discover_apps()
                security_tools, db_available = load_blackarch_tools()
                error_msg = None
            except OSError as error:
                apps = []
                security_tools, db_available = [], False
                error_msg = str(error)

            GLib.idle_add(
                self._set_splash_progress,
                0.78,
                f"Resolving icons for {len(apps)} apps…" if not error_msg else "Scan warning",
            )
            elapsed = time.monotonic() - started
            wait_remaining = max(0.0, 0.80 - elapsed)
            if wait_remaining > 0:
                time.sleep(wait_remaining)

            GLib.idle_add(
                self._finish_splash_boot, apps, security_tools, db_available, error_msg, hold
            )

        threading.Thread(target=_worker, daemon=True).start()

    def _set_splash_progress(self, fraction: float, status: str) -> bool:
        self.splash_progress.set_fraction(fraction)
        self.splash_status.set_text(status)
        return False

    def _finish_splash_boot(
        self,
        apps: list[DesktopApp],
        security_tools: list[SecurityTool],
        db_available: bool,
        error_msg: str | None,
        hold: bool,
    ) -> bool:
        self.apps = apps
        self.security_tools = security_tools
        self.blackarch_db_available = db_available
        self._rebuild_category_nav()
        self._update_nav_counts()
        self._sync_view_buttons()
        self.select_category(self.active_category)

        self.splash_progress.set_fraction(1.0)
        if error_msg:
            self.splash_status.set_text(self._t("Ready with scan warning"))
        else:
            self.splash_status.set_text(
                self._t("Ready · {count} apps indexed").format(count=len(self.apps))
            )

        if hold:
            return False

        def _dismiss() -> bool:
            self.splash_revealer.set_reveal_child(False)
            GLib.timeout_add(360, lambda: (self.splash_revealer.set_visible(False), False)[1])
            if error_msg:
                self.show_toast(
                    self._t("Scan error: {error}").format(error=error_msg),
                    kind="err",
                    timeout_ms=4000,
                )
            else:
                self._post_ready_feedback()
            return False

        GLib.timeout_add(240, _dismiss)
        return False

    def toggle_theme(self) -> None:
        next_mode = "light" if self._is_dark_active() else "dark"
        self.prefs.theme = next_mode
        self._apply_theme()
        save_preferences(self.prefs)
        self.show_toast(
            self._t("Switched to Dark Obsidian Glass")
            if next_mode == "dark"
            else self._t("Switched to Light Liquid Glass"),
            kind="ok",
        )

    def _build_layout(self) -> None:
        root_overlay = Gtk.Overlay()
        self.set_content(root_overlay)

        shell = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=16)
        shell.add_css_class("app-shell")
        root_overlay.set_child(shell)

        # Left floating frosted sidebar
        sidebar = self._build_sidebar()
        shell.append(sidebar)

        # Right main workspace
        main = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=14, hexpand=True)
        main.set_margin_top(18)
        main.set_margin_bottom(14)
        main.set_margin_end(22)
        main.set_margin_start(4)
        shell.append(main)

        main.append(self._build_header())
        main.append(self._build_search_bar())

        # Scrolled catalog area
        self.scroller = Gtk.ScrolledWindow(vexpand=True, hexpand=True)
        self.scroller.set_policy(Gtk.PolicyType.NEVER, Gtk.PolicyType.AUTOMATIC)
        self.scroller.set_propagate_natural_height(False)
        main.append(self.scroller)

        self.content_stack_box = Gtk.Box(
            orientation=Gtk.Orientation.VERTICAL,
            spacing=18,
            hexpand=True,
        )
        self.content_stack_box.set_margin_top(4)
        self.content_stack_box.set_margin_bottom(58)
        self.content_stack_box.set_margin_start(2)
        self.content_stack_box.set_margin_end(6)
        self.scroller.set_child(self.content_stack_box)

        # Dynamic Island Floating Toast Pill
        self.toast_revealer = Gtk.Revealer()
        self.toast_revealer.set_transition_type(Gtk.RevealerTransitionType.SLIDE_UP)
        self.toast_revealer.set_transition_duration(220)
        self.toast_revealer.set_halign(Gtk.Align.CENTER)
        self.toast_revealer.set_valign(Gtk.Align.END)
        self.toast_revealer.set_margin_bottom(22)
        self.toast_revealer.set_can_target(False)

        toast_pill = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=9)
        toast_pill.add_css_class("toast-pill")
        self.toast_dot = Gtk.Box(valign=Gtk.Align.CENTER)
        self.toast_dot.add_css_class("toast-dot-ok")
        self.toast_label = Gtk.Label(label="")
        self.toast_label.add_css_class("toast-text")
        toast_pill.append(self.toast_dot)
        toast_pill.append(self.toast_label)
        self.toast_revealer.set_child(toast_pill)
        root_overlay.add_overlay(self.toast_revealer)

        # Liquid Glass Loading Screen Overlay
        self.splash_revealer = Gtk.Revealer()
        self.splash_revealer.set_transition_type(Gtk.RevealerTransitionType.CROSSFADE)
        self.splash_revealer.set_transition_duration(320)
        self.splash_revealer.set_reveal_child(False)
        self.splash_revealer.set_visible(False)
        self.splash_revealer.set_child(self._build_splash_overlay())
        root_overlay.add_overlay(self.splash_revealer)

    def _build_splash_overlay(self) -> Gtk.Widget:
        backdrop = Gtk.Box(
            orientation=Gtk.Orientation.VERTICAL,
            halign=Gtk.Align.FILL,
            valign=Gtk.Align.FILL,
            hexpand=True,
            vexpand=True,
        )
        backdrop.add_css_class("splash-backdrop")

        center = Gtk.Box(
            orientation=Gtk.Orientation.VERTICAL,
            spacing=18,
            halign=Gtk.Align.CENTER,
            valign=Gtk.Align.CENTER,
            hexpand=True,
            vexpand=True,
        )
        center.add_css_class("splash-card")

        badge = Gtk.Label(label="H", halign=Gtk.Align.CENTER, valign=Gtk.Align.CENTER)
        badge.set_size_request(78, 78)
        badge.add_css_class("splash-badge")
        center.append(badge)

        titles = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=4, halign=Gtk.Align.CENTER)
        title = Gtk.Label(label="Nexvar Launcher", halign=Gtk.Align.CENTER)
        title.add_css_class("splash-title")
        subtitle = Gtk.Label(label="MINIMAL LAUNCHER", halign=Gtk.Align.CENTER)
        subtitle.add_css_class("splash-subtitle")
        self.splash_subtitle_label = subtitle
        titles.append(title)
        titles.append(subtitle)
        center.append(titles)

        progress_box = Gtk.Box(
            orientation=Gtk.Orientation.VERTICAL, spacing=10, halign=Gtk.Align.CENTER
        )
        progress_box.set_margin_top(6)
        self.splash_progress = Gtk.ProgressBar()
        self.splash_progress.add_css_class("splash-progress")
        self.splash_progress.set_fraction(0.18)
        self.splash_status = Gtk.Label(label="Initializing…", halign=Gtk.Align.CENTER)
        self.splash_status.add_css_class("splash-status")
        progress_box.append(self.splash_progress)
        progress_box.append(self.splash_status)
        center.append(progress_box)

        backdrop.append(center)
        return backdrop

    def _build_sidebar(self) -> Gtk.Widget:
        sidebar = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=0)
        sidebar.add_css_class("glass-sidebar")
        sidebar.set_size_request(self._s(248), -1)
        sidebar.set_hexpand(False)
        sidebar.set_margin_top(14)
        sidebar.set_margin_bottom(14)
        sidebar.set_margin_start(14)
        self.sidebar_widget = sidebar

        inner = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=9, vexpand=True)
        inner.set_margin_top(14)
        inner.set_margin_bottom(14)
        inner.set_margin_start(13)
        inner.set_margin_end(13)
        sidebar.append(inner)

        # Draggable header containing macOS traffic lights & brand lockup
        top_handle = Gtk.WindowHandle()
        top_area = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=14)
        top_handle.set_child(top_area)
        inner.append(top_handle)

        traffic = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
        traffic.add_css_class("traffic-row")
        close_btn = self._traffic_button("traffic-close", "×", "Close", lambda *_: self.close())
        min_btn = self._traffic_button("traffic-min", "−", "Minimize", lambda *_: self.minimize())
        max_btn = self._traffic_button(
            "traffic-max", "+", "Toggle Maximize", lambda *_: self._toggle_maximize()
        )
        traffic.append(close_btn)
        traffic.append(min_btn)
        traffic.append(max_btn)
        top_area.append(traffic)

        brand = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=11)
        badge = Gtk.Label(label="H", halign=Gtk.Align.CENTER, valign=Gtk.Align.CENTER)
        badge.set_size_request(self._s(40), self._s(40))
        badge.add_css_class("brand-badge")
        self.brand_badge_widget = badge
        brand.append(badge)
        brand_copy = Gtk.Box(
            orientation=Gtk.Orientation.VERTICAL, spacing=1, valign=Gtk.Align.CENTER
        )
        brand_title = Gtk.Label(label="Nexvar", xalign=0)
        brand_title.add_css_class("brand-title")
        brand_sub = Gtk.Label(label="APP LAUNCHER", xalign=0)
        brand_sub.add_css_class("brand-subtitle")
        self.brand_sub_label = brand_sub
        brand_copy.append(brand_title)
        brand_copy.append(brand_sub)
        brand.append(brand_copy)
        top_area.append(brand)

        # Library navigation
        lib_label = Gtk.Label(label=self._t("LIBRARY"), xalign=0)
        lib_label.add_css_class("sidebar-section-label")
        lib_label.set_margin_top(6)
        inner.append(lib_label)

        lib_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=3)
        for cat in ("ALL", "FAVORITES", "RECENT", "SECURITY_TOOLS"):
            btn = self._create_nav_button(cat)
            lib_box.append(btn)
        inner.append(lib_box)

        divider = Gtk.Box()
        divider.add_css_class("glass-divider")
        divider.set_margin_top(4)
        divider.set_margin_bottom(2)
        inner.append(divider)

        cat_label = Gtk.Label(label=self._t("CATEGORIES"), xalign=0)
        cat_label.add_css_class("sidebar-section-label")
        inner.append(cat_label)

        cat_scroller = Gtk.ScrolledWindow(vexpand=True)
        cat_scroller.set_policy(Gtk.PolicyType.NEVER, Gtk.PolicyType.AUTOMATIC)
        self.category_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=3)
        cat_scroller.set_child(self.category_box)
        inner.append(cat_scroller)

        # Sleek footer pill card
        footer = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=3)
        footer.add_css_class("sidebar-footer-card")
        row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)
        dot = Gtk.Box(valign=Gtk.Align.CENTER)
        dot.add_css_class("toast-dot-ok")
        self.mode_footer_label = Gtk.Label(label="Obsidian Glass", xalign=0, hexpand=True)
        self.mode_footer_label.add_css_class("sidebar-footer-title")
        row.append(dot)
        row.append(self.mode_footer_label)
        footer.append(row)

        hint = Gtk.Label(
            label=self._t("Ctrl+K Search  ·  Ctrl+, Settings"),
            xalign=0,
        )
        hint.add_css_class("sidebar-footer-sub")
        footer.append(hint)
        inner.append(footer)

        return sidebar

    def _traffic_button(
        self, css_class: str, glyph: str, tooltip: str, handler: Callable
    ) -> Gtk.Button:
        btn = Gtk.Button(label=glyph)
        btn.add_css_class("traffic-dot")
        btn.add_css_class(css_class)
        btn.set_tooltip_text(tooltip)
        btn.set_cursor_from_name("pointer")
        btn.connect("clicked", handler)
        return btn

    def _toggle_maximize(self) -> None:
        if self.is_maximized():
            self.unmaximize()
        else:
            self.maximize()

    def _create_nav_button(self, category: str) -> Gtk.Button:
        meta = CATEGORY_META.get(category, CATEGORY_META["OTHER"])
        button = Gtk.Button()
        button.add_css_class("nav-item")
        button.set_cursor_from_name("pointer")

        row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=10)
        icon = Gtk.Image.new_from_icon_name(_pick_icon_name(self.icon_theme, meta))
        icon.set_pixel_size(16)
        label = Gtk.Label(label=self._t(meta["label"]), xalign=0, hexpand=True)
        label.set_ellipsize(Pango.EllipsizeMode.END)
        count = Gtk.Label(label="0")
        count.add_css_class("nav-count")

        row.append(icon)
        row.append(label)
        row.append(count)
        button.set_child(row)
        button.connect("clicked", lambda _btn, cat=category: self.select_category(cat))

        self.nav_buttons[category] = button
        self.nav_counts[category] = count
        return button

    def _build_header(self) -> Gtk.Widget:
        handle = Gtk.WindowHandle()
        header = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=12)
        handle.set_child(header)

        titles = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=2, hexpand=True)
        self.hero_title = Gtk.Label(label=self._t("All Apps"), xalign=0)
        self.hero_title.add_css_class("hero-title")
        self.hero_subtitle = Gtk.Label(
            label=self._t("Loading your desktop library…"),
            xalign=0,
        )
        self.hero_subtitle.add_css_class("hero-subtitle")
        titles.append(self.hero_title)
        titles.append(self.hero_subtitle)
        header.append(titles)

        controls = Gtk.Box(
            orientation=Gtk.Orientation.HORIZONTAL, spacing=8, valign=Gtk.Align.CENTER
        )

        # Segmented Grid / List view switcher
        seg_group = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=2)
        seg_group.add_css_class("glass-pill-group")

        self.grid_btn = Gtk.Button()
        self.grid_btn.add_css_class("seg-btn")
        self.grid_btn.set_tooltip_text(self._t("Grid view (Ctrl+G)"))
        self.grid_btn.set_cursor_from_name("pointer")
        self.grid_btn.set_child(
            Gtk.Image.new_from_icon_name(
                _pick_icon_name(
                    self.icon_theme,
                    {"icon": "view-grid-symbolic", "fallback_icon": "view-app-grid-symbolic"},
                )
            )
        )
        self.grid_btn.connect("clicked", lambda *_: self.set_view_mode("grid"))

        self.list_btn = Gtk.Button()
        self.list_btn.add_css_class("seg-btn")
        self.list_btn.set_tooltip_text(self._t("List view (Ctrl+L)"))
        self.list_btn.set_cursor_from_name("pointer")
        self.list_btn.set_child(
            Gtk.Image.new_from_icon_name(
                _pick_icon_name(
                    self.icon_theme,
                    {"icon": "view-list-symbolic", "fallback_icon": "format-justify-left-symbolic"},
                )
            )
        )
        self.list_btn.connect("clicked", lambda *_: self.set_view_mode("list"))

        seg_group.append(self.grid_btn)
        seg_group.append(self.list_btn)
        controls.append(seg_group)

        # Sort dropdown popover
        self.sort_menu_btn = Gtk.MenuButton()
        self.sort_menu_btn.add_css_class("sort-btn")
        self.sort_menu_btn.set_tooltip_text(self._t("Sort applications"))
        self.sort_menu_btn.set_cursor_from_name("pointer")
        sort_row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)
        sort_row.append(
            Gtk.Image.new_from_icon_name(
                _pick_icon_name(
                    self.icon_theme,
                    {"icon": "view-sort-ascending-symbolic", "fallback_icon": "pan-down-symbolic"},
                )
            )
        )
        self.sort_label = Gtk.Label(label=self._current_sort_label())
        sort_row.append(self.sort_label)
        self.sort_menu_btn.set_child(sort_row)
        self.sort_popover = self._build_sort_popover()
        self._translate_widget_tree(self.sort_popover)
        self.sort_menu_btn.set_popover(self.sort_popover)
        controls.append(self.sort_menu_btn)

        # Appearance toggle
        self.theme_btn = Gtk.Button()
        self.theme_btn.add_css_class("glass-icon-btn")
        self.theme_btn.set_cursor_from_name("pointer")
        self.theme_icon = Gtk.Image.new_from_icon_name("weather-clear-symbolic")
        self.theme_icon.set_pixel_size(16)
        self.theme_btn.set_child(self.theme_icon)
        self.theme_btn.connect("clicked", lambda *_: self.toggle_theme())
        controls.append(self.theme_btn)

        # Refresh button
        refresh_btn = Gtk.Button()
        refresh_btn.add_css_class("glass-icon-btn")
        refresh_btn.set_tooltip_text(self._t("Refresh apps (Ctrl+R)"))
        refresh_btn.set_cursor_from_name("pointer")
        refresh_icon = Gtk.Image.new_from_icon_name("view-refresh-symbolic")
        refresh_icon.set_pixel_size(16)
        refresh_btn.set_child(refresh_icon)
        refresh_btn.connect("clicked", lambda *_: self.refresh_apps(silent=False))
        controls.append(refresh_btn)

        # Settings button (UI Scale, Theme, Splash)
        settings_btn = Gtk.Button()
        settings_btn.add_css_class("glass-icon-btn")
        settings_btn.set_tooltip_text(self._t("Settings & UI Scale (Ctrl+,)"))
        settings_btn.set_cursor_from_name("pointer")
        settings_icon = Gtk.Image.new_from_icon_name(
            _pick_icon_name(
                self.icon_theme,
                {"icon": "emblem-system-symbolic", "fallback_icon": "preferences-system-symbolic"},
            )
        )
        settings_icon.set_pixel_size(16)
        settings_btn.set_child(settings_icon)
        settings_btn.connect("clicked", lambda *_: self.show_settings())
        controls.append(settings_btn)

        header.append(controls)
        return handle

    def _build_sort_popover(self) -> Gtk.Popover:
        popover = Gtk.Popover()
        box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=2)
        for key, label in SORT_OPTIONS:
            btn = Gtk.Button()
            btn.add_css_class("menu-item-btn")
            btn.set_cursor_from_name("pointer")
            row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
            text = Gtk.Label(label=self._t(label), xalign=0, hexpand=True)
            check = Gtk.Image.new_from_icon_name("object-select-symbolic")
            check.set_pixel_size(14)
            check.set_visible(self.prefs.sort_mode == key)
            row.append(text)
            row.append(check)
            btn.set_child(row)
            btn.connect("clicked", lambda _b, mode=key: self._set_sort_mode(mode))
            box.append(btn)
        popover.set_child(box)
        return popover

    def _current_sort_label(self) -> str:
        for key, label in SORT_OPTIONS:
            if key == self.prefs.sort_mode:
                return self._t(label)
        return self._t("Name (A–Z)")

    def _set_sort_mode(self, mode: str) -> None:
        self.prefs.sort_mode = mode
        self.sort_label.set_text(self._current_sort_label())
        self.sort_popover.popdown()
        self.sort_popover = self._build_sort_popover()
        self._translate_widget_tree(self.sort_popover)
        self.sort_menu_btn.set_popover(self.sort_popover)
        save_preferences(self.prefs)
        self.render_apps()

    def _build_search_bar(self) -> Gtk.Widget:
        self.search_shell = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=10)
        self.search_shell.add_css_class("search-shell")

        search_icon = Gtk.Image.new_from_icon_name("system-search-symbolic")
        search_icon.set_pixel_size(18)
        search_icon.add_css_class("search-icon")
        self.search_shell.append(search_icon)

        self.search_entry = Gtk.Entry(hexpand=True)
        self.search_entry.add_css_class("spotlight-entry")
        self.search_entry.set_placeholder_text(
            self._t("Search apps, tools, or categories…")
        )
        self.search_entry.connect("changed", self._on_search_changed)
        self.search_entry.connect("activate", self._on_search_activate)

        focus_ctrl = Gtk.EventControllerFocus()
        focus_ctrl.connect("enter", lambda *_: self.search_shell.add_css_class("focused"))
        focus_ctrl.connect("leave", lambda *_: self.search_shell.remove_css_class("focused"))
        self.search_entry.add_controller(focus_ctrl)
        self.search_shell.append(self.search_entry)

        self.search_clear_btn = Gtk.Button()
        self.search_clear_btn.add_css_class("search-clear-btn")
        self.search_clear_btn.set_tooltip_text(self._t("Clear search (Esc)"))
        self.search_clear_btn.set_cursor_from_name("pointer")
        self.search_clear_btn.set_child(Gtk.Image.new_from_icon_name("window-close-symbolic"))
        self.search_clear_btn.set_visible(False)
        self.search_clear_btn.connect("clicked", lambda *_: self.clear_search())
        self.search_shell.append(self.search_clear_btn)

        self.search_hint = Gtk.Label(label="Ctrl K", valign=Gtk.Align.CENTER)
        self.search_hint.add_css_class("keycap")
        self.search_shell.append(self.search_hint)

        return self.search_shell

    def _setup_shortcuts(self) -> None:
        key_ctrl = Gtk.EventControllerKey()
        key_ctrl.set_propagation_phase(Gtk.PropagationPhase.CAPTURE)
        key_ctrl.connect("key-pressed", self._on_key_pressed)
        self.add_controller(key_ctrl)

    def _on_key_pressed(
        self,
        _controller: Gtk.EventControllerKey,
        keyval: int,
        _keycode: int,
        state: Gdk.ModifierType,
    ) -> bool:
        ctrl = bool(state & Gdk.ModifierType.CONTROL_MASK)
        if keyval == Gdk.KEY_Escape:
            if self.search_entry.get_text():
                self.clear_search()
                return True
            return False
        if keyval == Gdk.KEY_F5 or (ctrl and keyval in (Gdk.KEY_r, Gdk.KEY_R)):
            self.refresh_apps(silent=False)
            return True
        if ctrl and keyval in (Gdk.KEY_k, Gdk.KEY_K):
            self.search_entry.grab_focus()
            self.search_entry.select_region(0, -1)
            return True
        if ctrl and keyval in (Gdk.KEY_d, Gdk.KEY_D):
            self.toggle_theme()
            return True
        if ctrl and keyval in (Gdk.KEY_g, Gdk.KEY_G):
            self.set_view_mode("grid")
            return True
        if ctrl and keyval in (Gdk.KEY_l, Gdk.KEY_L):
            self.set_view_mode("list")
            return True
        if ctrl and keyval in (Gdk.KEY_q, Gdk.KEY_Q):
            self.close()
            return True
        if ctrl and keyval == Gdk.KEY_comma:
            self.show_settings()
            return True
        if ctrl and keyval in (Gdk.KEY_plus, Gdk.KEY_equal, Gdk.KEY_KP_Add):
            self.nudge_ui_scale(0.05)
            return True
        if ctrl and keyval in (Gdk.KEY_minus, Gdk.KEY_KP_Subtract):
            self.nudge_ui_scale(-0.05)
            return True
        if ctrl and keyval in (Gdk.KEY_0, Gdk.KEY_KP_0):
            self.set_ui_scale(1.0)
            return True
        if ctrl and keyval == Gdk.KEY_1:
            self.select_category("ALL")
            return True
        if ctrl and keyval == Gdk.KEY_2:
            self.select_category("FAVORITES")
            return True
        if ctrl and keyval == Gdk.KEY_3:
            self.select_category("RECENT")
            return True
        if not ctrl and keyval == Gdk.KEY_slash and not self.search_entry.has_focus():
            self.search_entry.grab_focus()
            return True
        return False

    def clear_search(self) -> None:
        self.search_entry.set_text("")
        self.search_entry.grab_focus()

    def _on_search_changed(self, _entry: Gtk.Entry) -> None:
        has_text = bool(self.search_entry.get_text())
        self.search_clear_btn.set_visible(has_text)
        self.search_hint.set_visible(not has_text)
        self.render_apps()

    def _on_search_activate(self, _entry: Gtk.Entry) -> None:
        if self.filtered_apps:
            self.launch_app(self.filtered_apps[0])

    def set_view_mode(self, mode: str) -> None:
        if mode not in ("grid", "list"):
            return
        self.prefs.view_mode = mode
        save_preferences(self.prefs)
        self._sync_view_buttons()
        self.render_apps()

    def _sync_view_buttons(self) -> None:
        if self.prefs.view_mode == "grid":
            self.grid_btn.add_css_class("active")
            self.list_btn.remove_css_class("active")
        else:
            self.list_btn.add_css_class("active")
            self.grid_btn.remove_css_class("active")

    def refresh_apps(self, *, silent: bool = False) -> None:
        try:
            self.apps = discover_apps()
            self.security_tools, self.blackarch_db_available = load_blackarch_tools()
        except OSError as error:
            self.show_toast(
                self._t("Scan error: {error}").format(error=error),
                kind="err",
                timeout_ms=4000,
            )
            return
        self._rebuild_category_nav()
        self._update_nav_counts()
        self._sync_view_buttons()
        self.render_apps()
        if not silent:
            self.show_toast(
                self._t("Library refreshed · {count} apps").format(count=len(self.apps)),
                kind="ok",
            )

    def _rebuild_category_nav(self) -> None:
        # Remove dynamic category buttons while keeping ALL / FAVORITES / RECENT
        for key in list(self.nav_buttons):
            if key not in ("ALL", "FAVORITES", "RECENT", "SECURITY_TOOLS"):
                del self.nav_buttons[key]
                del self.nav_counts[key]
        while (child := self.category_box.get_first_child()) is not None:
            self.category_box.remove(child)

        categories = sorted({app.category for app in self.apps})
        for cat in categories:
            btn = self._create_nav_button(cat)
            self.category_box.append(btn)

    def _update_nav_counts(self) -> None:
        app_ids = {app.desktop_id for app in self.apps}
        counts: dict[str, int] = {
            "ALL": len(self.apps),
            "FAVORITES": sum(1 for item in self.prefs.favorites if item in app_ids)
            + len(filter_favorite_security_tools(self.security_tools, self.prefs.favorites)),
            "RECENT": sum(1 for item in self.prefs.recent if item in app_ids),
            "SECURITY_TOOLS": len(self.security_tools),
        }
        for app in self.apps:
            counts[app.category] = counts.get(app.category, 0) + 1
        for key, label in self.nav_counts.items():
            label.set_text(str(counts.get(key, 0)))

    def select_category(self, category: str) -> None:
        if category not in self.nav_buttons:
            category = "ALL"
        self.active_category = category
        for key, btn in self.nav_buttons.items():
            if key == category:
                btn.add_css_class("active")
            else:
                btn.remove_css_class("active")
        self.render_apps()

    def render_apps(self) -> None:
        while (child := self.content_stack_box.get_first_child()) is not None:
            self.content_stack_box.remove(child)

        query = self.search_entry.get_text().strip()
        if self.active_category == "SECURITY_TOOLS" and query != self._last_security_query:
            self.security_tools_page_limit = SECURITY_TOOLS_PAGE_SIZE
            self._last_security_query = query
        self.filtered_apps = filter_and_sort_apps(
            self.apps,
            category=self.active_category,
            query=query,
            favorites=self.prefs.favorites,
            recent=self.prefs.recent,
            sort_mode=self.prefs.sort_mode,
        )
        if self.active_category == "SECURITY_TOOLS":
            self.filtered_security_tools = filter_security_tools(
                self.security_tools,
                groups=security_group_filter(self.security_section, self.security_subtab),
                query=query,
            )
        elif self.active_category == "FAVORITES":
            self.filtered_security_tools = filter_favorite_security_tools(
                self.security_tools,
                self.prefs.favorites,
                query=query,
            )
        else:
            self.filtered_security_tools = []

        meta = CATEGORY_META.get(self.active_category, CATEGORY_META["OTHER"])
        self.hero_title.set_text(self._t(meta["label"]))
        is_security_view = self.active_category == "SECURITY_TOOLS"
        is_favorites_view = self.active_category == "FAVORITES"
        if is_favorites_view:
            count = len(self.filtered_security_tools) + len(self.filtered_apps)
        elif is_security_view:
            count = len(self.filtered_security_tools)
        else:
            count = len(self.filtered_apps)
        if is_security_view:
            noun = "tool" if count == 1 else "tools"
        elif is_favorites_view:
            noun = "favorite" if count == 1 else "favorites"
        else:
            noun = "app" if count == 1 else "apps"
        if query:
            suffix = (
                ""
                if is_security_view or is_favorites_view
                else f"  ·  {self._t('Enter to launch')}"
            )
            self.hero_subtitle.set_text(
                self._t("{count} {noun} matching “{query}”{suffix}").format(
                    count=count,
                    noun=self._t(noun),
                    query=query,
                    suffix=suffix,
                )
            )
        elif is_security_view:
            source = (
                self._t("BlackArch catalog")
                if self.blackarch_db_available
                else self._t("local security catalog")
            )
            self.hero_subtitle.set_text(
                self._t("{count} {noun} · {source}").format(
                    count=count,
                    noun=self._t(noun),
                    source=source,
                )
            )
        elif self.active_category == "ALL":
            favorite_count = sum(
                1 for app in self.apps if app.desktop_id in self.prefs.favorites
            )
            self.hero_subtitle.set_text(
                self._t("{count} apps ready to launch · {favorites} pinned").format(
                    count=count,
                    favorites=favorite_count,
                )
                if favorite_count
                else self._t("{count} apps ready to launch").format(count=count)
            )
        else:
            self.hero_subtitle.set_text(
                self._t("{count} {noun} in {category}").format(
                    count=count,
                    noun=self._t(noun),
                    category=self._t(meta["label"]),
                )
            )

        if is_security_view:
            self.content_stack_box.append(self._build_security_filter_controls())
            if not self.filtered_security_tools:
                self.content_stack_box.append(self._build_empty_state(query))
                self._translate_widget_tree(self.content_stack_box)
                return
            section_header = Gtk.Label(
                label=self._t("PENETRATION & SECURITY TOOLS"),
                xalign=0,
            )
            section_header.add_css_class("shelf-title")
            section_header.set_margin_start(4)
            self.content_stack_box.append(section_header)
            self._render_security_tools()
            self._translate_widget_tree(self.content_stack_box)
            return

        if is_favorites_view:
            if not self.filtered_security_tools and not self.filtered_apps:
                self.content_stack_box.append(self._build_empty_state(query))
                self._translate_widget_tree(self.content_stack_box)
                return
            if self.filtered_security_tools:
                section_header = Gtk.Label(
                    label=self._t("PINNED SECURITY TOOLS"),
                    xalign=0,
                )
                section_header.add_css_class("shelf-title")
                section_header.set_margin_start(4)
                self.content_stack_box.append(section_header)
                self._render_security_tools()
            if self.filtered_apps:
                section_header = Gtk.Label(label=self._t("PINNED APPS"), xalign=0)
                section_header.add_css_class("shelf-title")
                section_header.set_margin_start(4)
                self.content_stack_box.append(section_header)
                if self.prefs.view_mode == "list":
                    self._render_list_view()
                else:
                    self._render_grid_view()
            self._translate_widget_tree(self.content_stack_box)
            return

        if not self.filtered_apps:
            self.content_stack_box.append(self._build_empty_state(query))
            self._translate_widget_tree(self.content_stack_box)
            return

        # Quick-launch shelf on All Apps when not searching
        if self.active_category == "ALL" and not query:
            shelf = self._build_quick_shelf()
            if shelf is not None:
                self.content_stack_box.append(shelf)

        section_header = Gtk.Label(
            label=self._t(
                "ALL APPLICATIONS"
                if self.active_category == "ALL" and not query
                else "RESULTS"
            ),
            xalign=0,
        )
        section_header.add_css_class("shelf-title")
        section_header.set_margin_start(4)
        self.content_stack_box.append(section_header)

        if self.prefs.view_mode == "list":
            self._render_list_view()
        else:
            self._render_grid_view()
        self._translate_widget_tree(self.content_stack_box)

    def _build_security_filter_controls(self) -> Gtk.Widget:
        controls = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=7)
        main_scroller = Gtk.ScrolledWindow()
        main_scroller.set_policy(Gtk.PolicyType.AUTOMATIC, Gtk.PolicyType.NEVER)
        main_row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)

        all_button = self._security_filter_button(
            "All Tools",
            self.security_section == "ALL",
            lambda: self._select_security_section("ALL"),
        )
        all_button.set_tooltip_text(
            self._t("All security tools ({count})").format(count=len(self.security_tools))
        )
        main_row.append(all_button)

        for section_id, label, _subtabs in SECURITY_TOOL_SECTIONS:
            selected_groups = security_group_filter(section_id)
            count = sum(
                bool(selected_groups and selected_groups.intersection(tool.groups))
                for tool in self.security_tools
            )
            button = self._security_filter_button(
                label,
                self.security_section == section_id,
                lambda current=section_id: self._select_security_section(current),
            )
            button.set_tooltip_text(
                self._t("{label} ({count})").format(label=self._t(label), count=count)
            )
            main_row.append(button)
        main_scroller.set_child(main_row)
        controls.append(main_scroller)

        if self.security_section != "ALL":
            section = next(
                item for item in SECURITY_TOOL_SECTIONS if item[0] == self.security_section
            )
            sub_scroller = Gtk.ScrolledWindow()
            sub_scroller.set_policy(Gtk.PolicyType.AUTOMATIC, Gtk.PolicyType.NEVER)
            sub_row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)
            all_subtabs = self._security_filter_button(
                "All in section",
                self.security_subtab == "ALL",
                lambda: self._select_security_subtab("ALL"),
            )
            sub_row.append(all_subtabs)
            for subtab_id, label, suffixes in section[2]:
                groups = {f"blackarch-{suffix}" for suffix in suffixes}
                count = sum(bool(groups.intersection(tool.groups)) for tool in self.security_tools)
                button = self._security_filter_button(
                    label,
                    self.security_subtab == subtab_id,
                    lambda current=subtab_id: self._select_security_subtab(current),
                )
                button.set_tooltip_text(
                    self._t("{label} ({count})").format(
                        label=self._t(label),
                        count=count,
                    )
                )
                sub_row.append(button)
            sub_scroller.set_child(sub_row)
            controls.append(sub_scroller)
        return controls

    def _security_filter_button(
        self,
        label: str,
        active: bool,
        callback: Callable[[], None],
    ) -> Gtk.Button:
        button = Gtk.Button(label=self._t(label))
        button.add_css_class("preset-pill")
        if active:
            button.add_css_class("active")
        button.set_cursor_from_name("pointer")
        button.connect("clicked", lambda *_: callback())
        return button

    def _select_security_section(self, section_id: str) -> None:
        self.security_section = section_id
        self.security_subtab = "ALL"
        self.security_tools_page_limit = SECURITY_TOOLS_PAGE_SIZE
        self.render_apps()

    def _select_security_subtab(self, subtab_id: str) -> None:
        self.security_subtab = subtab_id
        self.security_tools_page_limit = SECURITY_TOOLS_PAGE_SIZE
        self.render_apps()

    def _render_security_tools(self) -> None:
        visible_tools = self.filtered_security_tools[: self.security_tools_page_limit]
        if self.prefs.view_mode == "grid":
            flow = Gtk.FlowBox()
            flow.add_css_class("app-flowbox")
            flow.set_selection_mode(Gtk.SelectionMode.NONE)
            flow.set_homogeneous(True)
            flow.set_column_spacing(self._s(13))
            flow.set_row_spacing(self._s(13))
            flow.set_min_children_per_line(4 if self.prefs.ui_scale <= 1.0 else 2)
            flow.set_max_children_per_line(4)
            flow.set_valign(Gtk.Align.START)
            for tool in visible_tools:
                flow.append(self._build_security_tool_card(tool))
            self.content_stack_box.append(flow)
        else:
            container = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=8)
            for tool in visible_tools:
                container.append(self._build_security_tool_row(tool))
            self.content_stack_box.append(container)

        remaining = len(self.filtered_security_tools) - len(visible_tools)
        if remaining > 0:
            more_button = Gtk.Button(
                label=self._t("Show more tools ({count} remaining)").format(
                    count=remaining
                )
            )
            more_button.add_css_class("primary-pill")
            more_button.set_halign(Gtk.Align.CENTER)
            more_button.set_cursor_from_name("pointer")
            more_button.connect("clicked", self._show_more_security_tools)
            self.content_stack_box.append(more_button)

    def _build_security_tool_icon(self, tool: SecurityTool, box_size: int) -> Gtk.Widget:
        well = Gtk.Box(
            halign=Gtk.Align.START,
            valign=Gtk.Align.CENTER,
            hexpand=False,
            vexpand=False,
        )
        well.set_size_request(box_size, box_size)
        well.add_css_class("icon-well")
        well.add_css_class("cat-security_tools-squircle")

        candidates = [tool.icon, tool.name, tool.name.replace("-", "")]
        normalized_names = {tool.name.casefold().replace("_", "-")}
        for app in self.apps:
            app_id = Path(app.desktop_id).stem.casefold().replace("_", "-")
            app_name = app.name.casefold().replace("_", "-")
            if app_id in normalized_names or app_name in normalized_names:
                candidates.append(app.icon)

        image: Gtk.Image | None = None
        for candidate in candidates:
            if not candidate:
                continue
            if Path(candidate).is_file():
                try:
                    pixbuf = GdkPixbuf.Pixbuf.new_from_file_at_scale(
                        candidate, box_size - 12, box_size - 12, True
                    )
                    image = Gtk.Image.new_from_paintable(Gdk.Texture.new_for_pixbuf(pixbuf))
                    break
                except GLib.Error:
                    continue
            if self.icon_theme.has_icon(candidate):
                image = Gtk.Image.new_from_icon_name(candidate)
                break
            pixmap = _find_pixmap_file(candidate)
            if pixmap is not None:
                try:
                    pixbuf = GdkPixbuf.Pixbuf.new_from_file_at_scale(
                        str(pixmap), box_size - 12, box_size - 12, True
                    )
                    image = Gtk.Image.new_from_paintable(Gdk.Texture.new_for_pixbuf(pixbuf))
                    break
                except GLib.Error:
                    continue

        if image is not None:
            image.set_pixel_size(box_size - 12)
            image.set_halign(Gtk.Align.CENTER)
            image.set_valign(Gtk.Align.CENTER)
            image.set_hexpand(True)
            image.set_vexpand(True)
            well.append(image)
        else:
            initials = Gtk.Label(label=tool.initials, hexpand=True, vexpand=True)
            initials.add_css_class("monogram-label")
            initials.set_halign(Gtk.Align.CENTER)
            initials.set_valign(Gtk.Align.CENTER)
            well.append(initials)
        return well

    def _build_security_tool_card(self, tool: SecurityTool) -> Gtk.Widget:
        card = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=self._s(4))
        card.add_css_class("app-card")
        card.add_css_class("security-tool-card")
        card.add_css_class(self._security_tool_theme_class(tool))
        card.set_size_request(self._s(210), self._s(235))
        card.append(self._build_security_tool_preview(tool))
        card.append(self._build_security_tool_identity(tool, self._s(36)))

        description = Gtk.Label(
            label=tool.description or "No description provided by the package catalog.",
            xalign=0,
            yalign=0,
        )
        description.add_css_class("card-desc")
        description.set_wrap(True)
        description.set_lines(2)
        description.set_ellipsize(Pango.EllipsizeMode.END)
        description.set_wrap_mode(Pango.WrapMode.WORD_CHAR)
        card.append(description)

        card.append(self._security_tool_actions(tool))
        return card

    def _build_security_tool_row(self, tool: SecurityTool) -> Gtk.Widget:
        row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=13)
        row.add_css_class("app-card-row")
        row.add_css_class(self._security_tool_theme_class(tool))
        row.set_hexpand(True)
        row.append(self._build_security_tool_preview(tool, compact=True))
        copy = self._build_security_tool_identity(tool, self._s(40))
        copy.set_hexpand(True)
        row.append(copy)
        description = Gtk.Label(
            label=tool.description or "No description provided by the package catalog.",
            xalign=0,
            yalign=0.5,
            hexpand=True,
        )
        description.add_css_class("card-desc")
        description.set_wrap(True)
        description.set_lines(2)
        description.set_ellipsize(Pango.EllipsizeMode.END)
        description.set_wrap_mode(Pango.WrapMode.WORD_CHAR)
        row.append(description)
        row.append(self._security_tool_actions(tool))
        return row

    def _build_security_tool_preview(
        self,
        tool: SecurityTool,
        *,
        compact: bool = False,
    ) -> Gtk.Widget:
        preview = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=self._s(7))
        preview.add_css_class("security-tool-preview")
        preview.add_css_class(self._security_tool_theme_class(tool))
        preview.set_size_request(
            self._s(88) if compact else -1,
            self._s(62) if compact else self._s(72),
        )

        badges = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=self._s(6))
        kind = Gtk.Label(label="GUI" if tool.gui else "CLI")
        kind.add_css_class("security-tool-kind")
        badges.append(kind)
        badges.append(Gtk.Box(hexpand=True))
        status = self._security_tool_status(tool)
        if compact:
            status.set_label("●" if tool.installed else "↓")
            status.set_tooltip_text(
                self._t("Installed" if tool.installed else "Not installed")
            )
        badges.append(status)
        preview.append(badges)

        visual = Gtk.Box(
            orientation=Gtk.Orientation.HORIZONTAL,
            spacing=self._s(6),
            hexpand=True,
            vexpand=True,
            valign=Gtk.Align.CENTER,
        )
        visual.append(self._build_security_tool_thumbnail_art(tool, compact=compact))
        if not compact:
            details = Gtk.Box(
                orientation=Gtk.Orientation.VERTICAL,
                spacing=self._s(3),
                hexpand=True,
                valign=Gtk.Align.CENTER,
            )
            details.set_size_request(self._s(90), -1)
            category_label = Gtk.Label(
                label=self._t(group_label(tool.primary_group)).upper(),
                xalign=0,
            )
            category_label.add_css_class("security-preview-heading")
            category_label.set_ellipsize(Pango.EllipsizeMode.END)
            details.append(category_label)

            catalog_label = Gtk.Label(label=self._t("CATALOG ART"), xalign=0)
            catalog_label.add_css_class("card-desc")
            catalog_label.set_ellipsize(Pango.EllipsizeMode.END)
            details.append(catalog_label)
            visual.append(details)
        preview.append(visual)
        return preview

    def _build_security_tool_thumbnail_art(
        self,
        tool: SecurityTool,
        *,
        compact: bool,
    ) -> Gtk.Image:
        theme = self._security_tool_theme_name(tool)
        width = self._s(44 if compact else 62)
        height = self._s(25 if compact else 35)
        cache_key = (theme, width, height)
        texture = self._security_thumbnail_cache.get(cache_key)
        if texture is None:
            accent = SECURITY_CARD_ACCENTS[theme]
            artwork = SECURITY_CARD_SVG_ART[theme].replace("ACCENT", accent)
            svg = (
                '<svg xmlns="http://www.w3.org/2000/svg" width="180" height="100" '
                'viewBox="0 0 180 100">'
                f'<g fill="none" stroke="{accent}" stroke-width="2.4" '
                f'stroke-linecap="round" stroke-linejoin="round">{artwork}</g></svg>'
            )
            try:
                loader = GdkPixbuf.PixbufLoader.new_with_type("svg")
                loader.write(svg.encode("utf-8"))
                loader.close()
                pixbuf = loader.get_pixbuf()
                if pixbuf is None:
                    return self._security_thumbnail_fallback(width)
                scaled_pixbuf = pixbuf.scale_simple(
                    width,
                    height,
                    GdkPixbuf.InterpType.BILINEAR,
                )
                texture = Gdk.Texture.new_for_pixbuf(scaled_pixbuf or pixbuf)
            except GLib.Error:
                return self._security_thumbnail_fallback(width)
            self._security_thumbnail_cache[cache_key] = texture

        image = Gtk.Image.new_from_paintable(texture)
        image.set_tooltip_text(self._t(group_label(tool.primary_group)))
        return image

    def _security_thumbnail_fallback(self, size: int) -> Gtk.Image:
        icon_name = _pick_icon_name(
            self.icon_theme,
            {
                "icon": "applications-engineering-symbolic",
                "fallback_icon": "applications-system-symbolic",
            },
        )
        image = Gtk.Image.new_from_icon_name(icon_name)
        image.set_pixel_size(size)
        return image

    def _security_tool_theme_class(self, tool: SecurityTool) -> str:
        return f"security-theme-{self._security_tool_theme_name(tool)}"

    def _security_tool_theme_name(self, tool: SecurityTool) -> str:
        for section_id, _label, _subtabs in SECURITY_TOOL_SECTIONS:
            groups = security_group_filter(section_id)
            if groups and tool.primary_group in groups:
                return SECURITY_CARD_THEME_BY_SECTION.get(section_id, "blue")
        return "blue"

    def _build_security_tool_identity(self, tool: SecurityTool, icon_size: int) -> Gtk.Box:
        identity = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=self._s(9))
        identity.append(self._build_security_tool_icon(tool, icon_size))
        details = Gtk.Box(
            orientation=Gtk.Orientation.VERTICAL,
            spacing=self._s(2),
            hexpand=True,
            valign=Gtk.Align.CENTER,
        )
        name = Gtk.Label(label=tool.name, xalign=0)
        name.add_css_class("card-title")
        name.set_max_width_chars(18)
        name.set_ellipsize(Pango.EllipsizeMode.END)
        details.append(name)

        version = f"v{tool.version}" if tool.version else "version unavailable"
        metadata = Gtk.Label(
            label=f"{self._t(group_label(tool.primary_group))}  ·  {version}",
            xalign=0,
        )
        metadata.add_css_class("card-desc")
        metadata.set_max_width_chars(22)
        metadata.set_ellipsize(Pango.EllipsizeMode.END)
        details.append(metadata)
        identity.append(details)
        return identity

    def _security_tool_status(self, tool: SecurityTool) -> Gtk.Label:
        status = Gtk.Label(
            label=self._t("● Installed" if tool.installed else "↓ Install")
        )
        status.add_css_class("security-tool-status")
        status.add_css_class("security-installed" if tool.installed else "security-available")
        status.set_valign(Gtk.Align.CENTER)
        return status

    def _security_tool_actions(self, tool: SecurityTool) -> Gtk.Box:
        actions = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)
        actions.add_css_class("security-card-actions")
        favorite = Gtk.Button(label="★" if self._is_security_tool_favorite(tool) else "☆")
        favorite.add_css_class("card-tool-btn")
        if self._is_security_tool_favorite(tool):
            favorite.add_css_class("starred")
        favorite.set_tooltip_text(self._t(
            "Remove from pinned tools"
            if self._is_security_tool_favorite(tool)
            else "Pin tool"
        ))
        favorite.set_cursor_from_name("pointer")
        favorite.connect(
            "clicked",
            lambda *_: self._toggle_security_tool_favorite(tool),
        )
        actions.append(favorite)

        help_button = Gtk.Button(label=self._t("? Help"))
        help_button.add_css_class("open-pill")
        help_button.set_cursor_from_name("pointer")
        help_button.connect("clicked", lambda *_: self._show_security_tool_help(tool))
        actions.append(help_button)
        actions.append(Gtk.Box(hexpand=True))

        if tool.installed and tool.executable:
            primary_button = Gtk.Button(label=self._t("▶ Run"))
            primary_button.add_css_class("primary-pill")
            primary_button.set_tooltip_text(
                "Launches this tool without additional arguments; CLI output remains visible"
            )
            primary_button.connect(
                "clicked",
                lambda *_: self._launch_security_tool(tool),
            )
        elif tool.installed:
            primary_button = Gtk.Button(label=self._t("Unavailable"))
            primary_button.add_css_class("open-pill")
            primary_button.set_sensitive(False)
            primary_button.set_tooltip_text(
                self._t("No single launchable executable was found for this package")
            )
        else:
            primary_button = Gtk.Button(label=self._t("↓ Install"))
            primary_button.add_css_class("primary-pill")
            pacman_available = shutil.which("pacman") is not None
            primary_button.set_sensitive(pacman_available)
            if pacman_available:
                primary_button.connect(
                    "clicked",
                    lambda *_: self._confirm_security_tool_install(tool),
                )
            else:
                primary_button.set_tooltip_text(
                    self._t("The pacman package manager is not available")
                )
        primary_button.set_cursor_from_name("pointer")
        actions.append(primary_button)
        actions.append(self._build_security_tool_menu(tool))
        return actions

    def _build_security_tool_menu(self, tool: SecurityTool) -> Gtk.MenuButton:
        menu_button = Gtk.MenuButton()
        menu_button.add_css_class("open-pill")
        menu_button.set_tooltip_text(
            self._t("More actions for {name}").format(name=tool.name)
        )
        menu_button.set_child(Gtk.Label(label="⋮"))

        popover = Gtk.Popover()
        items = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=2)
        actions = (
            ("Copy Install Command", lambda: self._copy_security_tool_install_command(tool)),
            ("Open Documentation", lambda: self._open_security_tool_docs(tool)),
            (
                "Unpin Tool" if self._is_security_tool_favorite(tool) else "Pin to Top",
                lambda: self._toggle_security_tool_favorite(tool),
            ),
            ("Settings", self.show_settings),
        )
        for label, callback in actions:
            button = Gtk.Button(label=self._t(label))
            button.add_css_class("menu-item-btn")
            button.set_halign(Gtk.Align.FILL)
            button.set_cursor_from_name("pointer")

            def activate(_button: Gtk.Button, action=callback) -> None:
                popover.popdown()
                action()

            button.connect("clicked", activate)
            items.append(button)
        popover.set_child(items)
        menu_button.set_popover(popover)
        return menu_button

    def _is_security_tool_favorite(self, tool: SecurityTool) -> bool:
        return security_tool_favorite_key(tool) in self.prefs.favorites

    def _toggle_security_tool_favorite(self, tool: SecurityTool) -> None:
        key = security_tool_favorite_key(tool)
        if key in self.prefs.favorites:
            self.prefs.favorites.remove(key)
        else:
            self.prefs.favorites.add(key)
        error = save_preferences(self.prefs)
        self._update_nav_counts()
        self.render_apps()
        self.show_toast(
            error
            or self._t(
                "Removed {name} from pinned tools"
                if key not in self.prefs.favorites
                else "Pinned {name}"
            ).format(name=tool.name),
            kind="err" if error else "ok",
        )

    def _copy_security_tool_install_command(self, tool: SecurityTool) -> None:
        self.display.get_clipboard().set(install_command_for_tool(tool))
        self.show_toast(
            self._t("Copied install command for {name}").format(name=tool.name),
            kind="ok",
        )

    def _show_security_tool_help(self, tool: SecurityTool) -> None:
        details = [
            tool.description or "No description provided by the package catalog.",
            "",
            self._t("Category: {category}").format(
                category=self._t(group_label(tool.primary_group))
            ),
            self._t("Version: {version}").format(
                version=tool.version or self._t("Not listed")
            ),
            self._t("Status: {status}").format(
                status=self._t("Installed" if tool.installed else "Not installed")
            ),
            "",
            self._t(
                "Run is available when an installed tool has a resolved executable. CLI tools "
                "open in an external terminal without additional arguments, and the window stays "
                "open after the tool exits so its output remains visible. Use them only in "
                "environments you are authorized to test."
            ),
        ]
        dialog = Adw.AlertDialog.new(
            self._t("{name} · Help").format(name=tool.name),
            "\n".join(details),
        )
        dialog.add_response("close", self._t("Close"))
        parsed_url = urlparse(tool.url)
        has_web_docs = parsed_url.scheme in ("http", "https") and bool(parsed_url.netloc)
        if has_web_docs:
            dialog.add_response("docs", self._t("Open Documentation"))
            dialog.connect(
                "response",
                lambda _dialog, response: (
                    self._open_security_tool_docs(tool) if response == "docs" else None
                ),
            )
        dialog.set_default_response("close")
        dialog.present(self)

    def _launch_security_tool(self, tool: SecurityTool) -> None:
        try:
            subprocess.Popen(launch_command_for_tool(tool), start_new_session=True)
        except (OSError, ValueError) as error:
            self.show_toast(
                self._t("Unable to launch {name}: {error}").format(
                    name=tool.name,
                    error=error,
                ),
                kind="err",
            )
            return
        self.show_toast(self._t("Launched {name}").format(name=tool.name), kind="ok")

    def _open_security_tool_docs(self, tool: SecurityTool) -> None:
        parsed_url = urlparse(tool.url)
        if parsed_url.scheme not in ("http", "https") or not parsed_url.netloc:
            self.show_toast(
                self._t("No valid web documentation URL is available"),
                kind="err",
            )
            return
        try:
            if not Gio.AppInfo.launch_default_for_uri(tool.url, None):
                self.show_toast(self._t("Unable to open documentation"), kind="err")
        except GLib.Error as error:
            self.show_toast(
                self._t("Unable to open documentation: {error}").format(
                    error=error.message
                ),
                kind="err",
            )

    def _confirm_security_tool_install(self, tool: SecurityTool) -> None:
        if not shutil.which("pacman"):
            self.show_toast(
                self._t("The pacman package manager is not available"),
                kind="err",
            )
            return
        dialog = Adw.AlertDialog.new(
            self._t("Install {name}?").format(name=tool.name),
            self._t(
                "This opens a terminal and runs this package command. Review it before "
                "entering your administrator password.\n\n{command}"
            ).format(command=install_command_for_tool(tool)),
        )
        dialog.add_response("cancel", self._t("Cancel"))
        dialog.add_response("install", self._t("Continue in Terminal"))
        dialog.set_default_response("cancel")
        dialog.connect(
            "response",
            lambda _dialog, response: (
                self._start_security_tool_install(tool) if response == "install" else None
            ),
        )
        dialog.present(self)

    def _start_security_tool_install(self, tool: SecurityTool) -> None:
        terminal = (
            shutil.which("kitty")
            or shutil.which("alacritty")
            or shutil.which("ghostty")
            or shutil.which("wezterm")
            or shutil.which("foot")
            or shutil.which("x-terminal-emulator")
            or shutil.which("gnome-terminal")
            or shutil.which("xterm")
        )
        if not terminal:
            self.show_toast(self._t("No terminal emulator found"), kind="err")
            return

        shell_bin = os.environ.get("SHELL") or shutil.which("bash") or "/bin/sh"
        package_command = install_command_for_tool(tool)
        script = f"{package_command}; echo; exec {shlex.quote(shell_bin)}"
        try:
            subprocess.Popen(
                [terminal, "-e", "sh", "-c", script],
                start_new_session=True,
            )
        except OSError as error:
            self.show_toast(
                self._t("Unable to start installer: {error}").format(error=error),
                kind="err",
                timeout_ms=3600,
            )

    def _show_more_security_tools(self, _button: Gtk.Button) -> None:
        self.security_tools_page_limit += SECURITY_TOOLS_PAGE_SIZE
        self.render_apps()

    def _build_quick_shelf(self) -> Gtk.Widget | None:
        by_id = {app.desktop_id: app for app in self.apps}
        items: list[tuple[DesktopApp, str]] = []
        seen: set[str] = set()
        for fav_id in sorted(self.prefs.favorites):
            if fav_id in by_id and fav_id not in seen:
                items.append((by_id[fav_id], "Pinned"))
                seen.add(fav_id)
        for rec_id in self.prefs.recent:
            if rec_id in by_id and rec_id not in seen:
                items.append((by_id[rec_id], "Recent"))
                seen.add(rec_id)
            if len(items) >= 4:
                break
        if not items:
            return None

        wrapper = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=9)
        title = Gtk.Label(label=self._t("QUICK LAUNCH"), xalign=0)
        title.add_css_class("shelf-title")
        title.set_margin_start(4)
        wrapper.append(title)

        row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=12, homogeneous=True)
        for app, tag in items[:4]:
            tile = Gtk.Button()
            tile.add_css_class("quick-tile")
            tile.set_cursor_from_name("pointer")
            inner = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=11)
            inner.append(
                _build_app_icon(
                    app,
                    self.icon_theme,
                    pixel_size=self._s(24),
                    box_size=self._s(38),
                    well_class="icon-well-sm",
                    mono_class="monogram-label-sm",
                )
            )
            copy = Gtk.Box(
                orientation=Gtk.Orientation.VERTICAL, spacing=1, valign=Gtk.Align.CENTER
            )
            name = Gtk.Label(label=app.name, xalign=0)
            name.add_css_class("quick-tile-name")
            name.set_ellipsize(Pango.EllipsizeMode.END)
            meta = Gtk.Label(label=tag, xalign=0)
            meta.add_css_class("quick-tile-meta")
            copy.append(name)
            copy.append(meta)
            inner.append(copy)
            tile.set_child(inner)
            tile.connect("clicked", lambda _b, current=app: self.launch_app(current))
            row.append(tile)
        wrapper.append(row)
        return wrapper

    def _render_grid_view(self) -> None:
        flow = Gtk.FlowBox()
        flow.add_css_class("app-flowbox")
        flow.set_selection_mode(Gtk.SelectionMode.NONE)
        flow.set_homogeneous(True)
        flow.set_column_spacing(self._s(13))
        flow.set_row_spacing(self._s(13))
        flow.set_min_children_per_line(2 if self.prefs.ui_scale >= 1.25 else 3)
        flow.set_max_children_per_line(5 if self.prefs.ui_scale <= 0.85 else 4)
        flow.set_valign(Gtk.Align.START)

        for app in self.filtered_apps:
            flow.append(self._build_grid_card(app))
        self.content_stack_box.append(flow)

    def _build_grid_card(self, app: DesktopApp) -> Gtk.Widget:
        card = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=self._s(10))
        card.add_css_class("app-card")
        card.set_size_request(self._s(192), self._s(162))
        card.set_cursor_from_name("pointer")

        # Click anywhere on card surface to launch
        click = Gtk.GestureClick(button=1)
        click.connect("released", lambda g, n, x, y, current=app: self._on_card_click(g, current))
        card.add_controller(click)

        # Right-click context menu
        rclick = Gtk.GestureClick(button=3)
        rclick.connect(
            "pressed",
            lambda _g, _n, x, y, widget=card, current=app: self._show_context_menu(
                widget, current, x, y
            ),
        )
        card.add_controller(rclick)

        # Top row: squircle icon + action buttons
        top = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
        top.append(
            _build_app_icon(app, self.icon_theme, pixel_size=self._s(32), box_size=self._s(48))
        )
        spacer = Gtk.Box(hexpand=True)
        top.append(spacer)

        actions = Gtk.Box(
            orientation=Gtk.Orientation.HORIZONTAL, spacing=2, valign=Gtk.Align.START
        )
        star_btn = self._build_star_button(app)
        more_btn = self._build_more_button(app, card)
        actions.append(star_btn)
        actions.append(more_btn)
        top.append(actions)
        card.append(top)

        # Middle copy
        body = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=4, vexpand=True)
        title = Gtk.Label(label=app.name, xalign=0)
        title.add_css_class("card-title")
        title.set_ellipsize(Pango.EllipsizeMode.END)
        body.append(title)

        category_name = self._t(CATEGORY_META.get(app.category, {}).get("label", "App"))
        desc_text = app.comment or self._t("{category} application").format(
            category=category_name
        )
        desc = Gtk.Label(label=desc_text, xalign=0, yalign=0)
        desc.add_css_class("card-desc")
        desc.set_wrap(True)
        desc.set_lines(2)
        desc.set_ellipsize(Pango.EllipsizeMode.END)
        desc.set_wrap_mode(Pango.WrapMode.WORD_CHAR)
        body.append(desc)
        card.append(body)

        # Bottom row: category pill (+ terminal pill) + Open button
        footer = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6, valign=Gtk.Align.END)
        footer.append(self._category_pill(app.category))
        if app.terminal:
            term = Gtk.Label(label=">_")
            term.add_css_class("terminal-pill")
            term.set_tooltip_text(self._t("Runs in terminal"))
            footer.append(term)
        footer.append(Gtk.Box(hexpand=True))

        open_btn = Gtk.Button(label=self._t("Open"))
        open_btn.add_css_class("open-pill")
        open_btn.set_cursor_from_name("pointer")
        open_btn.connect("clicked", lambda _b, current=app: self.launch_app(current))
        footer.append(open_btn)
        card.append(footer)

        return card

    def _on_card_click(self, gesture: Gtk.GestureClick, app: DesktopApp) -> None:
        widget = gesture.get_widget()
        # Only trigger when click lands on card background/labels, not nested buttons
        ok, point = gesture.get_point(None)
        if ok and widget is not None:
            picked = widget.pick(point.x, point.y, Gtk.PickFlags.DEFAULT)
            while picked is not None and picked is not widget:
                if isinstance(picked, Gtk.Button):
                    return
                picked = picked.get_parent()
        self.launch_app(app)

    def _render_list_view(self) -> None:
        container = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=8)
        for app in self.filtered_apps:
            row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=13)
            row.add_css_class("app-card-row")
            row.set_cursor_from_name("pointer")

            click = Gtk.GestureClick(button=1)
            click.connect("released", lambda g, n, x, y, current=app: self._on_card_click(g, current))
            row.add_controller(click)

            rclick = Gtk.GestureClick(button=3)
            rclick.connect(
                "pressed",
                lambda _g, _n, x, y, widget=row, current=app: self._show_context_menu(
                    widget, current, x, y
                ),
            )
            row.add_controller(rclick)

            row.append(
                _build_app_icon(
                    app,
                    self.icon_theme,
                    pixel_size=self._s(24),
                    box_size=self._s(40),
                    well_class="icon-well-sm",
                    mono_class="monogram-label-sm",
                )
            )

            copy = Gtk.Box(
                orientation=Gtk.Orientation.VERTICAL, spacing=2, hexpand=True, valign=Gtk.Align.CENTER
            )
            title = Gtk.Label(label=app.name, xalign=0)
            title.add_css_class("card-title")
            title.set_ellipsize(Pango.EllipsizeMode.END)
            copy.append(title)
            if app.comment:
                desc = Gtk.Label(label=app.comment, xalign=0)
                desc.add_css_class("card-desc")
                desc.set_ellipsize(Pango.EllipsizeMode.END)
                copy.append(desc)
            row.append(copy)

            if app.terminal:
                term = Gtk.Label(label=">_", valign=Gtk.Align.CENTER)
                term.add_css_class("terminal-pill")
                row.append(term)

            pill = self._category_pill(app.category)
            pill.set_valign(Gtk.Align.CENTER)
            row.append(pill)

            row.append(self._build_star_button(app))
            row.append(self._build_more_button(app, row))

            open_btn = Gtk.Button(label=self._t("Open"), valign=Gtk.Align.CENTER)
            open_btn.add_css_class("open-pill")
            open_btn.set_cursor_from_name("pointer")
            open_btn.connect("clicked", lambda _b, current=app: self.launch_app(current))
            row.append(open_btn)

            container.append(row)
        self.content_stack_box.append(container)

    def _category_pill(self, category: str) -> Gtk.Label:
        meta = CATEGORY_META.get(category, CATEGORY_META["OTHER"])
        pill = Gtk.Label(label=self._t(meta["label"]).upper(), valign=Gtk.Align.CENTER)
        pill.add_css_class("category-pill")
        pill.add_css_class(f"{category_css_slug(category)}-pill")
        return pill

    def _build_star_button(self, app: DesktopApp) -> Gtk.Button:
        is_fav = app.desktop_id in self.prefs.favorites
        btn = Gtk.Button()
        btn.add_css_class("card-tool-btn")
        if is_fav:
            btn.add_css_class("starred")
        btn.set_valign(Gtk.Align.CENTER)
        btn.set_cursor_from_name("pointer")
        btn.set_tooltip_text(
            self._t("Remove from Favorites" if is_fav else "Add to Favorites")
        )
        icon = Gtk.Image.new_from_icon_name(
            "starred-symbolic" if is_fav else "non-starred-symbolic"
        )
        icon.set_pixel_size(15)
        btn.set_child(icon)
        btn.connect("clicked", lambda _b, current=app: self.toggle_favorite(current))
        return btn

    def _build_more_button(self, app: DesktopApp, anchor: Gtk.Widget) -> Gtk.Button:
        btn = Gtk.Button()
        btn.add_css_class("card-tool-btn")
        btn.set_valign(Gtk.Align.CENTER)
        btn.set_cursor_from_name("pointer")
        btn.set_tooltip_text(self._t("More actions & info"))
        icon = Gtk.Image.new_from_icon_name(
            _pick_icon_name(
                self.icon_theme,
                {"icon": "view-more-horizontal-symbolic", "fallback_icon": "view-more-symbolic"},
            )
        )
        icon.set_pixel_size(15)
        btn.set_child(icon)
        btn.connect("clicked", lambda b, current=app: self._show_context_menu(b, current))
        return btn

    def _show_context_menu(
        self,
        widget: Gtk.Widget,
        app: DesktopApp,
        x: float | None = None,
        y: float | None = None,
    ) -> None:
        popover = Gtk.Popover()
        popover.set_parent(widget)
        if x is not None and y is not None:
            rect = Gdk.Rectangle()
            rect.x = int(x)
            rect.y = int(y)
            rect.width = 1
            rect.height = 1
            popover.set_pointing_to(rect)

        box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=2)

        def add_item(label: str, icon_name: str, callback: Callable[[], None]) -> None:
            btn = Gtk.Button()
            btn.add_css_class("menu-item-btn")
            btn.set_cursor_from_name("pointer")
            row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=9)
            ic = Gtk.Image.new_from_icon_name(icon_name)
            ic.set_pixel_size(15)
            lbl = Gtk.Label(label=label, xalign=0, hexpand=True)
            row.append(ic)
            row.append(lbl)
            btn.set_child(row)

            def _clicked(_b: Gtk.Button) -> None:
                popover.popdown()
                callback()

            btn.connect("clicked", _clicked)
            box.append(btn)

        is_fav = app.desktop_id in self.prefs.favorites
        add_item(
            self._t("Open App"),
            "media-playback-start-symbolic",
            lambda: self.launch_app(app),
        )
        add_item(
            self._t("Remove Favorite" if is_fav else "Pin to Favorites"),
            "starred-symbolic" if is_fav else "non-starred-symbolic",
            lambda: self.toggle_favorite(app),
        )
        add_item(
            self._t("Copy Command"),
            "edit-copy-symbolic",
            lambda: self.copy_command(app),
        )
        add_item(
            self._t("Get Info…"),
            "dialog-information-symbolic",
            lambda: self.show_app_info(app),
        )

        popover.set_child(box)
        popover.connect("closed", lambda p: p.unparent())
        self._translate_widget_tree(popover)
        popover.popup()

    def _build_empty_state(self, query: str) -> Gtk.Widget:
        card = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=12, halign=Gtk.Align.FILL)
        card.add_css_class("empty-card")

        icon_name = "system-search-symbolic"
        heading = "No matching apps"
        sub = self._t(
            "Nothing found for “{query}”. Try a broader keyword or clear your search."
        ).format(query=query)
        btn_label = "Clear Search"
        action: Callable[[], None] = self.clear_search

        if self.active_category == "SECURITY_TOOLS":
            heading = self._t("No security tools found")
            sub = (
                self._t(
                    "Nothing found for “{query}”. Try a broader keyword or clear your search."
                ).format(query=query)
                if query
                else self._t(
                    "No BlackArch security tools are available in the local catalog."
                )
            )
        elif not query and self.active_category == "FAVORITES":
            icon_name = "non-starred-symbolic"
            heading = self._t("No favorites pinned yet")
            sub = self._t(
                "Click the star on an app or security tool to pin it here for instant access."
            )
            btn_label = "Browse All Apps"
            action = lambda: self.select_category("ALL")
        elif not query and self.active_category == "RECENT":
            icon_name = "document-open-recent-symbolic"
            heading = self._t("Nothing opened yet")
            sub = self._t(
                "Apps you launch from Nexvar Launcher will appear here automatically."
            )
            btn_label = "Browse All Apps"
            action = lambda: self.select_category("ALL")

        ic = Gtk.Image.new_from_icon_name(icon_name)
        ic.set_pixel_size(42)
        ic.add_css_class("search-icon")
        card.append(ic)

        title = Gtk.Label(label=self._t(heading))
        title.add_css_class("empty-title")
        card.append(title)

        desc = Gtk.Label(label=sub)
        desc.add_css_class("empty-sub")
        desc.set_wrap(True)
        desc.set_justify(Gtk.Justification.CENTER)
        card.append(desc)

        btn = Gtk.Button(label=self._t(btn_label), halign=Gtk.Align.CENTER)
        btn.add_css_class("primary-pill")
        btn.set_cursor_from_name("pointer")
        btn.set_margin_top(6)
        btn.connect("clicked", lambda *_: action())
        card.append(btn)

        return card

    def show_settings(self) -> None:
        dialog = Adw.Dialog()
        dialog.set_title(self._t("Settings"))
        dialog.set_content_width(480)

        root = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=0)
        root.add_css_class("inspector-surface")

        bar = Adw.HeaderBar()
        bar.set_show_end_title_buttons(True)
        bar.set_title_widget(Gtk.Label(label=self._t("Settings")))
        root.append(bar)

        body = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=14)
        body.set_margin_top(10)
        body.set_margin_bottom(22)
        body.set_margin_start(22)
        body.set_margin_end(22)

        language_card = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=12)
        language_card.add_css_class("settings-card")
        language_copy = Gtk.Box(
            orientation=Gtk.Orientation.VERTICAL,
            spacing=2,
            hexpand=True,
        )
        language_title = Gtk.Label(label=self._t("Language"), xalign=0)
        language_title.add_css_class("settings-row-title")
        language_subtitle = Gtk.Label(
            label=self._t(
                "Choose the launcher interface language. Changes take effect after restart."
            ),
            xalign=0,
        )
        language_subtitle.add_css_class("settings-row-sub")
        language_subtitle.set_wrap(True)
        language_copy.append(language_title)
        language_copy.append(language_subtitle)
        language_card.append(language_copy)
        language_selector = Gtk.DropDown.new_from_strings(
            [label for _code, label in LANGUAGE_OPTIONS]
        )
        language_selector.set_selected(
            next(
                index
                for index, (code, _label) in enumerate(LANGUAGE_OPTIONS)
                if code == self.prefs.language
            )
        )
        language_selector.connect(
            "notify::selected",
            lambda dropdown, _param: self.set_language(
                LANGUAGE_OPTIONS[dropdown.get_selected()][0]
            ),
        )
        language_card.append(language_selector)
        body.append(language_card)

        # --- Visual Style card (Minimal / Apple) ---
        style_card = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=12)
        style_card.add_css_class("settings-card")
        style_copy = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=2, hexpand=True)
        st_title = Gtk.Label(label=self._t("Interface Style"), xalign=0)
        st_title.add_css_class("settings-row-title")
        st_sub = Gtk.Label(
            label=self._t("Minimalist flat or Apple-inspired look"),
            xalign=0,
        )
        st_sub.add_css_class("settings-row-sub")
        style_copy.append(st_title)
        style_copy.append(st_sub)
        style_card.append(style_copy)

        style_btns: dict[str, Gtk.Button] = {}
        style_group = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6, valign=Gtk.Align.CENTER)

        def _set_style_pref(mode: str) -> None:
            self.set_ui_style(mode, announce=False)
            for k, b in style_btns.items():
                (b.add_css_class if k == mode else b.remove_css_class)("active")

        for mode, label in (("minimal", "Minimal"), ("apple", "Apple")):
            b = Gtk.Button(label=self._t(label))
            b.add_css_class("preset-pill")
            b.set_cursor_from_name("pointer")
            if self.prefs.ui_style == mode:
                b.add_css_class("active")
            b.connect("clicked", lambda _btn, m=mode: _set_style_pref(m))
            style_btns[mode] = b
            style_group.append(b)
        style_card.append(style_group)
        body.append(style_card)

        # --- UI Scale card ---
        scale_card = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=12)
        scale_card.add_css_class("settings-card")

        scale_top = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=10)
        scale_copy = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=2, hexpand=True)
        scale_title = Gtk.Label(label=self._t("UI Scale"), xalign=0)
        scale_title.add_css_class("settings-row-title")
        scale_sub = Gtk.Label(
            label=self._t("Typography, cards & icons  ·  Ctrl+ / Ctrl− / Ctrl+0"),
            xalign=0,
        )
        scale_sub.add_css_class("settings-row-sub")
        scale_sub.set_wrap(True)
        scale_copy.append(scale_title)
        scale_copy.append(scale_sub)

        pct_badge = Gtk.Label(label=f"{int(round(self.prefs.ui_scale * 100))}%", valign=Gtk.Align.CENTER)
        pct_badge.add_css_class("scale-badge")
        scale_top.append(scale_copy)
        scale_top.append(pct_badge)
        scale_card.append(scale_top)

        slider = Gtk.Scale.new_with_range(
            Gtk.Orientation.HORIZONTAL,
            int(round(MIN_UI_SCALE * 100)),
            int(round(MAX_UI_SCALE * 100)),
            5,
        )
        slider.add_css_class("ios-slider")
        slider.set_draw_value(False)
        slider.set_hexpand(True)
        slider.set_value(int(round(self.prefs.ui_scale * 100)))
        scale_card.append(slider)

        preset_row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8, homogeneous=True)
        preset_buttons: dict[int, Gtk.Button] = {}

        def _sync_scale_controls(current_pct: int) -> None:
            pct_badge.set_text(f"{current_pct}%")
            for p_val, p_btn in preset_buttons.items():
                if p_val == current_pct:
                    p_btn.add_css_class("active")
                else:
                    p_btn.remove_css_class("active")

        updating_slider = {"flag": False}

        def _apply_preset(preset_scale: float) -> None:
            pct = int(round(preset_scale * 100))
            updating_slider["flag"] = True
            slider.set_value(pct)
            updating_slider["flag"] = False
            _sync_scale_controls(pct)
            self.set_ui_scale(preset_scale, announce=False, immediate=True)

        for preset in SCALE_PRESETS:
            pct = int(round(preset * 100))
            btn = Gtk.Button(label=f"{pct}%")
            btn.add_css_class("preset-pill")
            btn.set_cursor_from_name("pointer")
            btn.connect("clicked", lambda _b, val=preset: _apply_preset(val))
            preset_buttons[pct] = btn
            preset_row.append(btn)

        _sync_scale_controls(int(round(self.prefs.ui_scale * 100)))
        scale_card.append(preset_row)

        def _on_slider_changed(s: Gtk.Scale) -> None:
            pct = int(round(s.get_value() / 5) * 5)
            _sync_scale_controls(pct)
            if updating_slider["flag"]:
                return
            self.set_ui_scale(pct / 100.0, announce=False, immediate=False)

        slider.connect("value-changed", _on_slider_changed)
        body.append(scale_card)

        # --- Appearance card ---
        theme_card = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=12)
        theme_card.add_css_class("settings-card")
        theme_copy = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=2, hexpand=True)
        t_title = Gtk.Label(label=self._t("Appearance"), xalign=0)
        t_title.add_css_class("settings-row-title")
        t_sub = Gtk.Label(
            label=self._t("Choose light, dark, or match system"),
            xalign=0,
        )
        t_sub.add_css_class("settings-row-sub")
        theme_copy.append(t_title)
        theme_copy.append(t_sub)
        theme_card.append(theme_copy)

        theme_btns: dict[str, Gtk.Button] = {}
        theme_group = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6, valign=Gtk.Align.CENTER)

        def _set_theme_pref(mode: str) -> None:
            self.prefs.theme = mode
            save_preferences(self.prefs)
            self._apply_theme()
            for k, b in theme_btns.items():
                (b.add_css_class if k == mode else b.remove_css_class)("active")

        for mode, label in (("system", "Auto"), ("light", "Light"), ("dark", "Dark")):
            b = Gtk.Button(label=self._t(label))
            b.add_css_class("preset-pill")
            b.set_cursor_from_name("pointer")
            if self.prefs.theme == mode:
                b.add_css_class("active")
            b.connect("clicked", lambda _btn, m=mode: _set_theme_pref(m))
            theme_btns[mode] = b
            theme_group.append(b)
        theme_card.append(theme_group)
        body.append(theme_card)

        # --- Default View card ---
        view_card = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=12)
        view_card.add_css_class("settings-card")
        view_copy = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=2, hexpand=True)
        v_title = Gtk.Label(label=self._t("Layout View"), xalign=0)
        v_title.add_css_class("settings-row-title")
        v_sub = Gtk.Label(
            label=self._t("Switch between cards and compact rows"),
            xalign=0,
        )
        v_sub.add_css_class("settings-row-sub")
        view_copy.append(v_title)
        view_copy.append(v_sub)
        view_card.append(view_copy)

        view_btns: dict[str, Gtk.Button] = {}
        view_group = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6, valign=Gtk.Align.CENTER)

        def _set_view_pref(mode: str) -> None:
            self.set_view_mode(mode)
            for k, b in view_btns.items():
                (b.add_css_class if k == mode else b.remove_css_class)("active")

        for mode, label in (("grid", "Grid"), ("list", "List")):
            b = Gtk.Button(label=self._t(label))
            b.add_css_class("preset-pill")
            b.set_cursor_from_name("pointer")
            if self.prefs.view_mode == mode:
                b.add_css_class("active")
            b.connect("clicked", lambda _btn, m=mode: _set_view_pref(m))
            view_btns[mode] = b
            view_group.append(b)
        view_card.append(view_group)
        body.append(view_card)

        # --- Loading Screen toggle card ---
        splash_card = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=12)
        splash_card.add_css_class("settings-card")
        splash_copy = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=2, hexpand=True)
        s_title = Gtk.Label(label=self._t("Loading Screen"), xalign=0)
        s_title.add_css_class("settings-row-title")
        s_sub = Gtk.Label(
            label=self._t("Show animated splash screen on launch"),
            xalign=0,
        )
        s_sub.add_css_class("settings-row-sub")
        splash_copy.append(s_title)
        splash_copy.append(s_sub)
        splash_card.append(splash_copy)

        splash_switch = Gtk.Switch(valign=Gtk.Align.CENTER)
        splash_switch.add_css_class("ios-switch")
        splash_switch.set_active(self.prefs.show_splash)
        splash_switch.set_cursor_from_name("pointer")

        def _on_splash_toggled(sw: Gtk.Switch, _param: object) -> None:
            self.prefs.show_splash = bool(sw.get_active())
            save_preferences(self.prefs)

        splash_switch.connect("notify::active", _on_splash_toggled)
        splash_card.append(splash_switch)
        body.append(splash_card)

        # Footer action row
        footer = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=10)
        footer.set_margin_top(4)
        reset_btn = Gtk.Button(label=self._t("Reset Scale (100%)"))
        reset_btn.add_css_class("open-pill")
        reset_btn.set_cursor_from_name("pointer")
        reset_btn.connect("clicked", lambda *_: _apply_preset(1.0))
        footer.append(reset_btn)
        footer.append(Gtk.Box(hexpand=True))
        done_btn = Gtk.Button(label=self._t("Done"))
        done_btn.add_css_class("primary-pill")
        done_btn.set_cursor_from_name("pointer")
        done_btn.connect("clicked", lambda *_: dialog.close())
        footer.append(done_btn)
        body.append(footer)

        root.append(body)
        self._translate_widget_tree(root)
        dialog.set_child(root)
        dialog.present(self)

    def show_app_info(self, app: DesktopApp) -> None:
        dialog = Adw.Dialog()
        dialog.set_title(app.name)
        dialog.set_content_width(470)

        root = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=0)
        root.add_css_class("inspector-surface")

        bar = Adw.HeaderBar()
        bar.set_show_end_title_buttons(True)
        bar.set_title_widget(Gtk.Label(label=self._t("App Info")))
        root.append(bar)

        body = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=14)
        body.set_margin_top(12)
        body.set_margin_bottom(22)
        body.set_margin_start(22)
        body.set_margin_end(22)

        top = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=16)
        top.append(
            _build_app_icon(
                app,
                self.icon_theme,
                pixel_size=48,
                box_size=72,
                well_class="icon-well-lg",
                mono_class="monogram-label-lg",
            )
        )
        copy = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=6, valign=Gtk.Align.CENTER)
        title = Gtk.Label(label=app.name, xalign=0)
        title.add_css_class("hero-title")
        title.set_wrap(True)
        copy.append(title)
        badges = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)
        badges.append(self._category_pill(app.category))
        if app.terminal:
            t_lbl = Gtk.Label(label=self._t(">_ TERMINAL"))
            t_lbl.add_css_class("terminal-pill")
            badges.append(t_lbl)
        copy.append(badges)
        top.append(copy)
        body.append(top)

        if app.comment:
            desc = Gtk.Label(label=app.comment, xalign=0)
            desc.add_css_class("card-desc")
            desc.set_wrap(True)
            body.append(desc)

        for label_text, value_text in (
            ("COMMAND", app.command),
            ("DESKTOP ID", app.desktop_id),
            ("LOCATION", app.desktop_file or "—"),
        ):
            field_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=4)
            field_box.add_css_class("inspector-field")
            lbl = Gtk.Label(label=self._t(label_text), xalign=0)
            lbl.add_css_class("inspector-label")
            val = Gtk.Label(label=value_text, xalign=0)
            val.add_css_class("inspector-value")
            val.set_wrap(True)
            val.set_wrap_mode(Pango.WrapMode.CHAR)
            val.set_selectable(True)
            field_box.append(lbl)
            field_box.append(val)
            body.append(field_box)

        actions = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=10)
        actions.set_margin_top(6)

        copy_btn = Gtk.Button(label=self._t("Copy Command"))
        copy_btn.add_css_class("open-pill")
        copy_btn.set_cursor_from_name("pointer")
        copy_btn.connect("clicked", lambda *_: self.copy_command(app))
        actions.append(copy_btn)

        actions.append(Gtk.Box(hexpand=True))

        launch_btn = Gtk.Button(label=self._t("Open App"))
        launch_btn.add_css_class("primary-pill")
        launch_btn.set_cursor_from_name("pointer")

        def _launch_and_close(_b: Gtk.Button) -> None:
            dialog.close()
            self.launch_app(app)

        launch_btn.connect("clicked", _launch_and_close)
        actions.append(launch_btn)
        body.append(actions)

        root.append(body)
        self._translate_widget_tree(root)
        dialog.set_child(root)
        dialog.present(self)

    def copy_command(self, app: DesktopApp) -> None:
        clipboard = self.display.get_clipboard()
        clipboard.set(app.command)
        self.show_toast(
            self._t("Copied command for {name}").format(name=app.name),
            kind="ok",
        )

    def toggle_favorite(self, app: DesktopApp) -> None:
        if app.desktop_id in self.prefs.favorites:
            self.prefs.favorites.remove(app.desktop_id)
            message = self._t("Removed {name} from Favorites").format(name=app.name)
        else:
            self.prefs.favorites.add(app.desktop_id)
            message = self._t("Pinned {name} to Favorites").format(name=app.name)
        err = save_preferences(self.prefs)
        self._update_nav_counts()
        self.render_apps()
        self.show_toast(err or message, kind="err" if err else "ok")

    def launch_app(self, app: DesktopApp) -> None:
        try:
            argv = command_for_app(app)
            subprocess.Popen(argv, start_new_session=True)
        except (OSError, ValueError) as error:
            self.show_toast(
                self._t("Failed to launch {name}").format(name=app.name),
                kind="err",
                timeout_ms=3600,
            )
            alert = Adw.AlertDialog.new(
                self._t("Unable to open app"),
                f"{app.name}\n\n{error}",
            )
            alert.add_response("close", self._t("OK"))
            alert.set_default_response("close")
            alert.present(self)
            return

        self.prefs.recent = [
            app.desktop_id,
            *(item for item in self.prefs.recent if item != app.desktop_id),
        ][:20]
        err = save_preferences(self.prefs)
        self._update_nav_counts()
        self.show_toast(
            err or self._t("Launching {name}…").format(name=app.name),
            kind="err" if err else "ok",
        )

    def show_toast(self, message: str, *, kind: str = "ok", timeout_ms: int = 2600) -> None:
        if self._toast_source_id is not None:
            GLib.source_remove(self._toast_source_id)
            self._toast_source_id = None

        for cls in ("toast-dot-ok", "toast-dot-warn", "toast-dot-err"):
            self.toast_dot.remove_css_class(cls)
        dot_cls = {"ok": "toast-dot-ok", "warn": "toast-dot-warn", "err": "toast-dot-err"}.get(
            kind, "toast-dot-ok"
        )
        self.toast_dot.add_css_class(dot_cls)
        self.toast_label.set_text(message)
        self.toast_revealer.set_reveal_child(True)

        def _hide() -> bool:
            self.toast_revealer.set_reveal_child(False)
            self._toast_source_id = None
            return False

        self._toast_source_id = GLib.timeout_add(timeout_ms, _hide)


class NexvarApplication(Adw.Application):
    def __init__(self) -> None:
        super().__init__(
            application_id="dev.nexvar.Launcher",
            flags=Gio.ApplicationFlags.FLAGS_NONE,
        )

    def do_activate(self) -> None:
        window = self.props.active_window
        if window is None:
            window = NexvarLauncherWindow(self)
        window.present()


def run_launcher() -> int:
    return NexvarApplication().run(None)
