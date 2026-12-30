"""Apple-inspired iOS 26 / macOS Liquid Glass design tokens and GTK4 CSS."""

from __future__ import annotations

CATEGORY_META: dict[str, dict[str, str]] = {
    "ALL": {
        "label": "All Apps",
        "icon": "view-app-grid-symbolic",
        "fallback_icon": "view-grid-symbolic",
        "light_fg": "#3f51e8",
        "light_bg": "rgba(89, 107, 245, 0.14)",
        "dark_fg": "#93a3ff",
        "dark_bg": "rgba(99, 118, 255, 0.22)",
        "grad_a": "#5e6cf8",
        "grad_b": "#8f5cf6",
    },
    "FAVORITES": {
        "label": "Favorites",
        "icon": "starred-symbolic",
        "fallback_icon": "emblem-favorite-symbolic",
        "light_fg": "#b86e00",
        "light_bg": "rgba(255, 179, 38, 0.18)",
        "dark_fg": "#ffd066",
        "dark_bg": "rgba(255, 193, 61, 0.20)",
        "grad_a": "#ffb020",
        "grad_b": "#ff7a45",
    },
    "RECENT": {
        "label": "Recents",
        "icon": "document-open-recent-symbolic",
        "fallback_icon": "appointment-soon-symbolic",
        "light_fg": "#0277a8",
        "light_bg": "rgba(14, 165, 233, 0.14)",
        "dark_fg": "#7dd3fc",
        "dark_bg": "rgba(56, 189, 248, 0.20)",
        "grad_a": "#0ea5e9",
        "grad_b": "#3b82f6",
    },
    "SECURITY_TOOLS": {
        "label": "Security Tools",
        "icon": "security-high-symbolic",
        "fallback_icon": "security-symbolic",
        "light_fg": "#b45309",
        "light_bg": "rgba(245, 158, 11, 0.14)",
        "dark_fg": "#fcd34d",
        "dark_bg": "rgba(245, 158, 11, 0.20)",
        "grad_a": "#d97706",
        "grad_b": "#dc2626",
    },
    "DEV": {
        "label": "Developer",
        "icon": "utilities-terminal-symbolic",
        "fallback_icon": "applications-development-symbolic",
        "light_fg": "#0f766e",
        "light_bg": "rgba(20, 184, 166, 0.14)",
        "dark_fg": "#5eead4",
        "dark_bg": "rgba(45, 212, 191, 0.18)",
        "grad_a": "#0d9488",
        "grad_b": "#2563eb",
    },
    "MEDIA": {
        "label": "Media",
        "icon": "multimedia-player-symbolic",
        "fallback_icon": "applications-multimedia-symbolic",
        "light_fg": "#be185d",
        "light_bg": "rgba(236, 72, 153, 0.13)",
        "dark_fg": "#f9a8d4",
        "dark_bg": "rgba(244, 114, 182, 0.18)",
        "grad_a": "#ec4899",
        "grad_b": "#f43f5e",
    },
    "INTERNET": {
        "label": "Internet",
        "icon": "network-wireless-symbolic",
        "fallback_icon": "applications-internet-symbolic",
        "light_fg": "#1d4ed8",
        "light_bg": "rgba(59, 130, 246, 0.14)",
        "dark_fg": "#93c5fd",
        "dark_bg": "rgba(96, 165, 250, 0.19)",
        "grad_a": "#3b82f6",
        "grad_b": "#06b6d4",
    },
    "GRAPHICS": {
        "label": "Graphics",
        "icon": "applications-graphics-symbolic",
        "fallback_icon": "image-x-generic-symbolic",
        "light_fg": "#7e22ce",
        "light_bg": "rgba(168, 85, 247, 0.14)",
        "dark_fg": "#d8b4fe",
        "dark_bg": "rgba(192, 132, 252, 0.19)",
        "grad_a": "#a855f7",
        "grad_b": "#ec4899",
    },
    "GAMES": {
        "label": "Games",
        "icon": "input-gaming-symbolic",
        "fallback_icon": "applications-games-symbolic",
        "light_fg": "#c2410c",
        "light_bg": "rgba(249, 115, 22, 0.14)",
        "dark_fg": "#fdba74",
        "dark_bg": "rgba(251, 146, 60, 0.20)",
        "grad_a": "#f97316",
        "grad_b": "#ef4444",
    },
    "OFFICE": {
        "label": "Office",
        "icon": "x-office-document-symbolic",
        "fallback_icon": "applications-office-symbolic",
        "light_fg": "#4338ca",
        "light_bg": "rgba(99, 102, 241, 0.14)",
        "dark_fg": "#a5b4fc",
        "dark_bg": "rgba(129, 140, 248, 0.20)",
        "grad_a": "#6366f1",
        "grad_b": "#3b82f6",
    },
    "EDUCATION": {
        "label": "Education",
        "icon": "accessories-dictionary-symbolic",
        "fallback_icon": "applications-science-symbolic",
        "light_fg": "#15803d",
        "light_bg": "rgba(34, 197, 94, 0.14)",
        "dark_fg": "#86efac",
        "dark_bg": "rgba(74, 222, 128, 0.18)",
        "grad_a": "#16a34a",
        "grad_b": "#14b8a6",
    },
    "SYSTEM": {
        "label": "System",
        "icon": "emblem-system-symbolic",
        "fallback_icon": "preferences-system-symbolic",
        "light_fg": "#475569",
        "light_bg": "rgba(100, 116, 139, 0.14)",
        "dark_fg": "#cbd5e1",
        "dark_bg": "rgba(148, 163, 184, 0.18)",
        "grad_a": "#64748b",
        "grad_b": "#334155",
    },
    "UTILITY": {
        "label": "Utilities",
        "icon": "applications-utilities-symbolic",
        "fallback_icon": "applications-accessories-symbolic",
        "light_fg": "#0369a1",
        "light_bg": "rgba(14, 165, 233, 0.13)",
        "dark_fg": "#7dd3fc",
        "dark_bg": "rgba(56, 189, 248, 0.18)",
        "grad_a": "#0284c7",
        "grad_b": "#6366f1",
    },
    "OTHER": {
        "label": "Other",
        "icon": "application-x-executable-symbolic",
        "fallback_icon": "folder-symbolic",
        "light_fg": "#4f46e5",
        "light_bg": "rgba(99, 102, 241, 0.12)",
        "dark_fg": "#c7d2fe",
        "dark_bg": "rgba(129, 140, 248, 0.16)",
        "grad_a": "#6366f1",
        "grad_b": "#8b5cf6",
    },
}


def category_css_slug(category: str) -> str:
    return f"cat-{category.lower()}"


def _category_pill_rules(is_dark: bool) -> str:
    fg_key = "dark_fg" if is_dark else "light_fg"
    bg_key = "dark_bg" if is_dark else "light_bg"
    chunks: list[str] = []
    for key, meta in CATEGORY_META.items():
        slug = category_css_slug(key)
        chunks.append(
            f"""
.{slug}-pill {{
  background-color: {meta[bg_key]};
  color: {meta[fg_key]};
}}
.{slug}-squircle {{
  background-image: linear-gradient(145deg, {meta["grad_a"]}, {meta["grad_b"]});
}}
"""
        )
    return "\n".join(chunks)


def _px(value: float, scale: float, *, minimum: float = 1.0) -> str:
    scaled = max(minimum, value * scale)
    rounded = round(scaled, 1)
    if rounded.is_integer():
        return f"{int(rounded)}px"
    return f"{rounded}px"


def build_css(is_dark: bool, scale: float = 1.0, ui_style: str = "minimal") -> str:
    scale = max(0.75, min(1.50, float(scale)))
    px = lambda v, minimum=1.0: _px(v, scale, minimum=minimum)  # noqa: E731
    if ui_style == "minimal":
        return _build_minimal_css(is_dark, scale)
    return _build_apple_css(is_dark, scale)


def _minimal_category_pill_rules(is_dark: bool) -> str:
    bg = "#1f222a" if is_dark else "#f0f2f6"
    fg = "#a3aab8" if is_dark else "#525a6a"
    border = "#2d313d" if is_dark else "#dfe3ec"
    chunks: list[str] = []
    for key, meta in CATEGORY_META.items():
        slug = category_css_slug(key)
        mono_bg = "#252933" if is_dark else "#181a20"
        chunks.append(
            f"""
.{slug}-pill {{
  background-color: {bg};
  color: {fg};
  border: 1px solid {border};
}}
.{slug}-squircle {{
  background-color: {mono_bg};
  background-image: none;
}}
"""
        )
    return "\n".join(chunks)


def _build_minimal_css(is_dark: bool, scale: float) -> str:
    px = lambda v, minimum=1.0: _px(v, scale, minimum=minimum)  # noqa: E731
    if is_dark:
        t = {
            "bg": "#0e0f12",
            "sidebar_bg": "#121418",
            "surface": "#15171c",
            "surface_hover": "#1b1e25",
            "control": "#17191f",
            "control_hover": "#21242c",
            "border": "#242730",
            "border_strong": "#3a3f4e",
            "text": "#f2f3f5",
            "text_soft": "#b8bec9",
            "muted": "#7d8494",
            "section": "#636a78",
            "accent_bg": "#f2f3f5",
            "accent_fg": "#0e0f12",
            "nav_active_bg": "#1e2129",
            "nav_active_border": "#303542",
            "nav_active_fg": "#ffffff",
            "count_bg": "#1f222a",
            "count_fg": "#8b92a1",
            "count_active_bg": "#2c303b",
            "count_active_fg": "#f2f3f5",
            "badge_bg": "#f2f3f5",
            "badge_fg": "#0e0f12",
            "dot_bg": "#23262f",
            "dot_border": "#343947",
            "dot_fg": "#9aa1b0",
            "dot_close_hover": "#3f2428",
            "dot_close_fg": "#ff7a85",
            "star_idle": "#5a6170",
            "star_active": "#eab308",
            "ok": "#34d399",
            "warn": "#f59e0b",
            "err": "#fb7185",
            "scroll": "#2b2f3a",
            "scroll_hover": "#3e4454",
            "term_bg": "#1b2422",
            "term_fg": "#6ee7b7",
        }
    else:
        t = {
            "bg": "#f7f8fa",
            "sidebar_bg": "#f1f2f5",
            "surface": "#ffffff",
            "surface_hover": "#fafbfc",
            "control": "#ffffff",
            "control_hover": "#f1f3f6",
            "border": "#e4e6ec",
            "border_strong": "#c5cad6",
            "text": "#12141a",
            "text_soft": "#3c4252",
            "muted": "#6c7385",
            "section": "#8b92a2",
            "accent_bg": "#12141a",
            "accent_fg": "#ffffff",
            "nav_active_bg": "#e4e7ee",
            "nav_active_border": "#d2d6e0",
            "nav_active_fg": "#12141a",
            "count_bg": "#e6e8ef",
            "count_fg": "#5c6375",
            "count_active_bg": "#d5d9e3",
            "count_active_fg": "#12141a",
            "badge_bg": "#12141a",
            "badge_fg": "#ffffff",
            "dot_bg": "#e8eaef",
            "dot_border": "#d5d9e2",
            "dot_fg": "#5c6375",
            "dot_close_hover": "#fde4e7",
            "dot_close_fg": "#c81e3a",
            "star_idle": "#9aa1b0",
            "star_active": "#d97706",
            "ok": "#059669",
            "warn": "#d97706",
            "err": "#e11d48",
            "scroll": "#cfd4df",
            "scroll_hover": "#aeb5c4",
            "term_bg": "#ebf7f3",
            "term_fg": "#0f766e",
        }

    return f"""
window.nexvar-window {{
  background-color: {t["bg"]};
  font-family: "Adwaita Sans", "Red Hat Text", "Noto Sans", sans-serif;
  color: {t["text"]};
}}

.app-shell {{
  background-color: {t["bg"]};
  background-image: none;
  border: none;
  border-radius: 0px;
  color: {t["text"]};
}}

.glass-sidebar {{
  background-color: {t["sidebar_bg"]};
  background-image: none;
  border: 1px solid {t["border"]};
  border-radius: {px(12)};
  box-shadow: none;
}}

/* Minimal Monochrome Window Controls */
.traffic-row {{
  padding: 2px 0 4px 0;
}}

button.traffic-dot {{
  min-width: 18px;
  min-height: 18px;
  padding: 0;
  border-radius: 6px;
  background-color: {t["dot_bg"]};
  border: 1px solid {t["dot_border"]};
  box-shadow: none;
  color: {t["dot_fg"]};
  font-size: 11px;
  font-weight: 600;
  transition: background-color 120ms ease, color 120ms ease;
}}

button.traffic-close:hover {{
  background-color: {t["dot_close_hover"]};
  color: {t["dot_close_fg"]};
  border-color: transparent;
}}

button.traffic-min:hover,
button.traffic-max:hover {{
  background-color: {t["control_hover"]};
  color: {t["text"]};
}}

/* Monochrome Brand Mark */
.brand-badge {{
  min-width: {px(36)};
  min-height: {px(36)};
  border-radius: {px(9)};
  background-color: {t["badge_bg"]};
  background-image: none;
  border: none;
  box-shadow: none;
  color: {t["badge_fg"]};
  font-family: "Red Hat Display", "Adwaita Sans", sans-serif;
  font-size: {px(16)};
  font-weight: 800;
}}

.brand-title {{
  font-family: "Red Hat Display", "Adwaita Sans", sans-serif;
  font-size: {px(16)};
  font-weight: 700;
  letter-spacing: -0.02em;
  color: {t["text"]};
}}

.brand-subtitle {{
  font-size: {px(9.5)};
  font-weight: 600;
  letter-spacing: 0.14em;
  color: {t["muted"]};
}}

.sidebar-section-label {{
  font-size: {px(9.5)};
  font-weight: 700;
  letter-spacing: 0.12em;
  color: {t["section"]};
  padding: {px(2)} {px(8)} {px(4)} {px(8)};
}}

.glass-divider {{
  background-color: {t["border"]};
  min-height: 1px;
}}

button.nav-item {{
  background: transparent;
  border: 1px solid transparent;
  border-radius: {px(8)};
  padding: {px(5.5)} {px(9)};
  color: {t["text_soft"]};
  font-size: {px(13)};
  font-weight: 500;
  box-shadow: none;
  transition: background-color 120ms ease, color 120ms ease;
}}

button.nav-item:hover {{
  background-color: {t["control_hover"]};
  color: {t["text"]};
}}

button.nav-item.active {{
  background-color: {t["nav_active_bg"]};
  background-image: none;
  border: 1px solid {t["nav_active_border"]};
  box-shadow: none;
  color: {t["nav_active_fg"]};
  font-weight: 600;
}}

.nav-count {{
  background-color: {t["count_bg"]};
  color: {t["count_fg"]};
  border-radius: {px(6)};
  padding: {px(1)} {px(6)};
  font-size: {px(10.5)};
  font-weight: 600;
  font-feature-settings: "tnum";
}}

button.nav-item.active .nav-count {{
  background-color: {t["count_active_bg"]};
  color: {t["count_active_fg"]};
}}

.sidebar-footer-card {{
  background-color: {t["bg"]};
  border: 1px solid {t["border"]};
  border-radius: {px(9)};
  padding: {px(9)} {px(11)};
  box-shadow: none;
}}

.sidebar-footer-title {{
  font-size: {px(11.5)};
  font-weight: 600;
  color: {t["text"]};
}}

.sidebar-footer-sub {{
  font-size: {px(10.5)};
  color: {t["muted"]};
}}

.hero-title {{
  font-family: "Red Hat Display", "Adwaita Sans", sans-serif;
  font-size: {px(25)};
  font-weight: 700;
  letter-spacing: -0.025em;
  color: {t["text"]};
}}

.hero-subtitle {{
  font-size: {px(12.5)};
  font-weight: 400;
  color: {t["muted"]};
}}

.shelf-title {{
  font-size: {px(10.5)};
  font-weight: 700;
  letter-spacing: 0.1em;
  color: {t["section"]};
}}

.glass-pill-group {{
  background-color: {t["control"]};
  border: 1px solid {t["border"]};
  border-radius: {px(9)};
  padding: 2px;
  box-shadow: none;
}}

button.glass-icon-btn {{
  background-color: {t["control"]};
  border: 1px solid {t["border"]};
  border-radius: {px(9)};
  padding: {px(5)} {px(9)};
  min-height: {px(34)};
  min-width: {px(34)};
  color: {t["text_soft"]};
  box-shadow: none;
  transition: background-color 120ms ease, border-color 120ms ease;
}}

button.glass-icon-btn:hover {{
  background-color: {t["control_hover"]};
  border-color: {t["border_strong"]};
  color: {t["text"]};
}}

button.seg-btn {{
  background: transparent;
  border: 1px solid transparent;
  border-radius: {px(7)};
  padding: {px(4)} {px(9)};
  min-height: {px(26)};
  color: {t["muted"]};
  box-shadow: none;
}}

button.seg-btn:hover {{
  color: {t["text"]};
}}

button.seg-btn.active {{
  background-color: {t["accent_bg"]};
  border-color: transparent;
  color: {t["accent_fg"]};
  box-shadow: none;
}}

button.seg-btn.active image {{
  color: {t["accent_fg"]};
}}

menubutton.sort-btn > button {{
  background-color: {t["control"]};
  border: 1px solid {t["border"]};
  border-radius: {px(9)};
  padding: {px(5)} {px(11)};
  min-height: {px(34)};
  color: {t["text_soft"]};
  font-size: {px(12)};
  font-weight: 500;
  box-shadow: none;
}}

menubutton.sort-btn > button:hover {{
  background-color: {t["control_hover"]};
  border-color: {t["border_strong"]};
  color: {t["text"]};
}}

.search-shell {{
  background-color: {t["surface"]};
  border: 1px solid {t["border"]};
  border-radius: {px(10)};
  padding: {px(3)} {px(10)} {px(3)} {px(14)};
  min-height: {px(42)};
  box-shadow: none;
  transition: border-color 120ms ease;
}}

.search-shell.focused {{
  background-color: {t["surface"]};
  border-color: {t["border_strong"]};
  box-shadow: none;
}}

.search-icon {{
  color: {t["muted"]};
}}

entry.spotlight-entry {{
  background: transparent;
  border: none;
  box-shadow: none;
  outline: none;
  color: {t["text"]};
  font-size: {px(13.5)};
  font-weight: 400;
  padding: {px(5)} 2px;
  caret-color: {t["text"]};
}}

entry.spotlight-entry placeholder {{
  color: {t["muted"]};
}}

.keycap {{
  background-color: {t["control_hover"]};
  border: 1px solid {t["border"]};
  border-radius: {px(5)};
  padding: {px(2)} {px(6)};
  font-family: "JetBrainsMono Nerd Font", "Adwaita Mono", monospace;
  font-size: {px(10)};
  font-weight: 600;
  color: {t["muted"]};
}}

button.search-clear-btn {{
  background-color: {t["control_hover"]};
  border: none;
  border-radius: {px(6)};
  min-width: {px(22)};
  min-height: {px(22)};
  padding: 0;
  color: {t["muted"]};
  box-shadow: none;
}}

button.search-clear-btn:hover {{
  color: {t["text"]};
}}

button.quick-tile {{
  background-color: {t["surface"]};
  background-image: none;
  border: 1px solid {t["border"]};
  border-radius: {px(11)};
  padding: {px(10)} {px(12)};
  box-shadow: none;
  transition: background-color 120ms ease, border-color 120ms ease;
}}

button.quick-tile:hover {{
  background-color: {t["surface_hover"]};
  border-color: {t["border_strong"]};
}}

.quick-tile-name {{
  font-size: {px(12.5)};
  font-weight: 600;
  color: {t["text"]};
}}

.quick-tile-meta {{
  font-size: {px(11)};
  color: {t["muted"]};
}}

flowbox.app-flowbox,
flowbox.app-flowbox flowboxchild {{
  background: transparent;
  border: none;
  padding: 0;
  outline: none;
}}

flowbox.app-flowbox flowboxchild:selected {{
  background: transparent;
}}

.app-card {{
  background-color: {t["surface"]};
  background-image: none;
  border: 1px solid {t["border"]};
  border-radius: {px(12)};
  padding: {px(14)};
  box-shadow: none;
  transition: background-color 120ms ease, border-color 120ms ease;
}}

.app-card:hover {{
  background-color: {t["surface_hover"]};
  background-image: none;
  border-color: {t["border_strong"]};
}}

.app-card.security-tool-card {{
  padding: {px(8)};
}}

.security-tool-preview {{
  background-color: #0c1421;
  border: 1px solid #25344d;
  border-radius: {px(9)};
  padding: {px(8)};
}}

.security-tool-kind,
.security-tool-status {{
  border-radius: 9999px;
  padding: {px(2)} {px(7)};
  font-size: {px(9)};
  font-weight: 700;
}}

.security-tool-kind {{
  background-color: #1b2b42;
  color: #a9d8ff;
}}

.security-tool-status.security-installed {{
  background-color: #12392e;
  color: #6ee7b7;
}}

.security-tool-status.security-available {{
  background-color: #263448;
  color: #c4d2e3;
}}

.security-preview-heading {{
  color: #7d9bb8;
  font-family: "Adwaita Mono", monospace;
  font-size: {px(9)};
  font-weight: 700;
  letter-spacing: 0.06em;
}}

.security-preview-name {{
  color: #dce8f8;
  font-family: "Adwaita Mono", monospace;
  font-size: {px(12)};
  font-weight: 700;
}}

.security-preview-line {{
  background-color: #2b7896;
  border-radius: 9999px;
}}

.security-card-actions button.open-pill {{
  padding: {px(1)} {px(5)};
  min-height: {px(24)};
  font-size: {px(9.5)};
}}

.security-card-actions button.primary-pill {{
  padding: {px(2)} {px(6)};
  min-height: {px(24)};
  font-size: {px(10)};
}}

.security-card-actions button.card-tool-btn {{
  min-width: {px(24)};
  min-height: {px(24)};
}}

.security-card-actions menubutton.open-pill {{
  padding: {px(1)} {px(4)};
  min-width: {px(24)};
  min-height: {px(24)};
}}

.app-card.security-theme-cyan,
.app-card-row.security-theme-cyan {{ border-color: rgba(6, 182, 212, 0.42); }}
.security-theme-cyan .security-tool-kind {{ background-color: rgba(6, 182, 212, 0.14); color: #67e8f9; border: 1px solid rgba(6, 182, 212, 0.35); }}
.security-theme-cyan .security-preview-line {{ background-color: #06b6d4; }}
.security-theme-cyan button.primary-pill {{ background-image: none; background-color: #06b6d4; border-color: #06b6d4; color: #07151b; }}
.security-theme-cyan button.primary-pill label {{ color: #07151b; }}
.app-card.security-theme-cyan:hover,
.app-card-row.security-theme-cyan:hover {{ border-color: #22d3ee; box-shadow: 0 0 25px rgba(6, 182, 212, 0.22); }}

.app-card.security-theme-emerald,
.app-card-row.security-theme-emerald {{ border-color: rgba(16, 185, 129, 0.42); }}
.security-theme-emerald .security-tool-kind {{ background-color: rgba(16, 185, 129, 0.14); color: #6ee7b7; border: 1px solid rgba(16, 185, 129, 0.35); }}
.security-theme-emerald .security-preview-line {{ background-color: #10b981; }}
.security-theme-emerald button.primary-pill {{ background-image: none; background-color: #10b981; border-color: #10b981; color: #052117; }}
.security-theme-emerald button.primary-pill label {{ color: #052117; }}
.app-card.security-theme-emerald:hover,
.app-card-row.security-theme-emerald:hover {{ border-color: #34d399; box-shadow: 0 0 25px rgba(16, 185, 129, 0.22); }}

.app-card.security-theme-red,
.app-card-row.security-theme-red {{ border-color: rgba(239, 68, 68, 0.45); }}
.security-theme-red .security-tool-kind {{ background-color: rgba(239, 68, 68, 0.14); color: #fca5a5; border: 1px solid rgba(239, 68, 68, 0.38); }}
.security-theme-red .security-preview-line {{ background-color: #ef4444; }}
.security-theme-red button.primary-pill {{ background-image: none; background-color: #dc2626; border-color: #ef4444; color: #ffffff; }}
.security-theme-red button.primary-pill label {{ color: #ffffff; }}
.app-card.security-theme-red:hover,
.app-card-row.security-theme-red:hover {{ border-color: #f87171; box-shadow: 0 0 25px rgba(239, 68, 68, 0.22); }}

.app-card.security-theme-amber,
.app-card-row.security-theme-amber {{ border-color: rgba(245, 158, 11, 0.42); }}
.security-theme-amber .security-tool-kind {{ background-color: rgba(245, 158, 11, 0.14); color: #fcd34d; border: 1px solid rgba(245, 158, 11, 0.35); }}
.security-theme-amber .security-preview-line {{ background-color: #f59e0b; }}
.security-theme-amber button.primary-pill {{ background-image: none; background-color: #f59e0b; border-color: #f59e0b; color: #211504; }}
.security-theme-amber button.primary-pill label {{ color: #211504; }}
.app-card.security-theme-amber:hover,
.app-card-row.security-theme-amber:hover {{ border-color: #fbbf24; box-shadow: 0 0 25px rgba(245, 158, 11, 0.22); }}

.app-card.security-theme-violet,
.app-card-row.security-theme-violet {{ border-color: rgba(139, 92, 246, 0.42); }}
.security-theme-violet .security-tool-kind {{ background-color: rgba(139, 92, 246, 0.14); color: #c4b5fd; border: 1px solid rgba(139, 92, 246, 0.35); }}
.security-theme-violet .security-preview-line {{ background-color: #8b5cf6; }}
.security-theme-violet button.primary-pill {{ background-image: none; background-color: #7c3aed; border-color: #8b5cf6; color: #ffffff; }}
.security-theme-violet button.primary-pill label {{ color: #ffffff; }}
.app-card.security-theme-violet:hover,
.app-card-row.security-theme-violet:hover {{ border-color: #a78bfa; box-shadow: 0 0 25px rgba(139, 92, 246, 0.22); }}

.app-card.security-theme-sky,
.app-card-row.security-theme-sky {{ border-color: rgba(56, 189, 248, 0.42); }}
.security-theme-sky .security-tool-kind {{ background-color: rgba(56, 189, 248, 0.14); color: #7dd3fc; border: 1px solid rgba(56, 189, 248, 0.35); }}
.security-theme-sky .security-preview-line {{ background-color: #38bdf8; }}
.security-theme-sky button.primary-pill {{ background-image: none; background-color: #38bdf8; border-color: #38bdf8; color: #061827; }}
.security-theme-sky button.primary-pill label {{ color: #061827; }}
.app-card.security-theme-sky:hover,
.app-card-row.security-theme-sky:hover {{ border-color: #7dd3fc; box-shadow: 0 0 25px rgba(56, 189, 248, 0.22); }}

.app-card.security-theme-blue,
.app-card-row.security-theme-blue {{ border-color: rgba(59, 130, 246, 0.42); }}
.security-theme-blue .security-tool-kind {{ background-color: rgba(59, 130, 246, 0.14); color: #93c5fd; border: 1px solid rgba(59, 130, 246, 0.35); }}
.security-theme-blue .security-preview-line {{ background-color: #3b82f6; }}
.security-theme-blue button.primary-pill {{ background-image: none; background-color: #3b82f6; border-color: #3b82f6; color: #07152b; }}
.security-theme-blue button.primary-pill label {{ color: #07152b; }}
.app-card.security-theme-blue:hover,
.app-card-row.security-theme-blue:hover {{ border-color: #60a5fa; box-shadow: 0 0 25px rgba(59, 130, 246, 0.22); }}

.app-card-row {{
  background-color: {t["surface"]};
  background-image: none;
  border: 1px solid {t["border"]};
  border-radius: {px(10)};
  padding: {px(9)} {px(13)};
  box-shadow: none;
  transition: background-color 120ms ease, border-color 120ms ease;
}}

.app-card-row:hover {{
  background-color: {t["surface_hover"]};
  background-image: none;
  border-color: {t["border_strong"]};
}}

.icon-well,
.icon-well-sm,
.icon-well-lg {{
  background-color: {t["control_hover"]};
  border: 1px solid {t["border"]};
  box-shadow: none;
}}

.icon-well {{
  border-radius: {px(10)};
  min-width: {px(46)};
  min-height: {px(46)};
}}

.icon-well-sm {{
  border-radius: {px(8)};
  min-width: {px(36)};
  min-height: {px(36)};
}}

.icon-well-lg {{
  border-radius: {px(14)};
  min-width: {px(68)};
  min-height: {px(68)};
}}

.monogram-label,
.monogram-label-sm,
.monogram-label-lg {{
  color: #ffffff;
  font-family: "Red Hat Display", "Adwaita Sans", sans-serif;
  font-weight: 700;
}}

.monogram-label {{ font-size: {px(15)}; }}
.monogram-label-sm {{ font-size: {px(12)}; }}
.monogram-label-lg {{ font-size: {px(22)}; }}

.card-title {{
  font-family: "Red Hat Display", "Adwaita Sans", sans-serif;
  font-size: {px(14.5)};
  font-weight: 600;
  letter-spacing: -0.01em;
  color: {t["text"]};
}}

.card-desc {{
  font-size: {px(12)};
  color: {t["muted"]};
  line-height: 1.35;
}}

.category-pill {{
  border-radius: {px(6)};
  padding: {px(2)} {px(7)};
  font-size: {px(9.5)};
  font-weight: 700;
  letter-spacing: 0.05em;
}}

.terminal-pill {{
  background-color: {t["term_bg"]};
  color: {t["term_fg"]};
  border-radius: {px(5)};
  padding: {px(2)} {px(6)};
  font-family: "JetBrainsMono Nerd Font", "Adwaita Mono", monospace;
  font-size: {px(9.5)};
  font-weight: 600;
}}

button.card-tool-btn {{
  background: transparent;
  border: 1px solid transparent;
  border-radius: {px(7)};
  min-width: {px(26)};
  min-height: {px(26)};
  padding: 0;
  color: {t["star_idle"]};
  box-shadow: none;
}}

button.card-tool-btn:hover {{
  background-color: {t["control_hover"]};
  color: {t["text"]};
}}

button.card-tool-btn.starred {{
  color: {t["star_active"]};
}}

button.open-pill {{
  background-color: transparent;
  border: 1px solid {t["border_strong"]};
  border-radius: {px(7)};
  padding: {px(4)} {px(12)};
  min-height: {px(26)};
  color: {t["text"]};
  font-size: {px(11.5)};
  font-weight: 600;
  box-shadow: none;
  transition: background-color 120ms ease, color 120ms ease;
}}

button.open-pill:hover,
.app-card:hover button.open-pill,
.app-card-row:hover button.open-pill {{
  background-color: {t["accent_bg"]};
  background-image: none;
  border-color: {t["accent_bg"]};
  color: {t["accent_fg"]};
  box-shadow: none;
}}

button.open-pill:hover label,
.app-card:hover button.open-pill label,
.app-card-row:hover button.open-pill label {{
  color: {t["accent_fg"]};
}}

button.primary-pill {{
  background-color: {t["accent_bg"]};
  background-image: none;
  border: 1px solid {t["accent_bg"]};
  border-radius: {px(8)};
  padding: {px(7)} {px(16)};
  color: {t["accent_fg"]};
  font-size: {px(12.5)};
  font-weight: 600;
  box-shadow: none;
}}

button.primary-pill label {{
  color: {t["accent_fg"]};
}}

.empty-card {{
  background-color: {t["surface"]};
  background-image: none;
  border: 1px solid {t["border"]};
  border-radius: {px(14)};
  padding: {px(36)} {px(28)};
  box-shadow: none;
}}

.empty-title {{
  font-family: "Red Hat Display", "Adwaita Sans", sans-serif;
  font-size: {px(17)};
  font-weight: 700;
  color: {t["text"]};
}}

.empty-sub {{
  font-size: {px(12.5)};
  color: {t["muted"]};
}}

.toast-pill {{
  background-color: {t["surface"]};
  border: 1px solid {t["border_strong"]};
  border-radius: {px(9)};
  padding: {px(7)} {px(14)};
  box-shadow: 0 8px 20px rgba(0, 0, 0, 0.16);
}}

.toast-dot-ok {{
  background-color: {t["ok"]};
  min-width: 7px;
  min-height: 7px;
  border-radius: 9999px;
}}

.toast-dot-warn {{
  background-color: {t["warn"]};
  min-width: 7px;
  min-height: 7px;
  border-radius: 9999px;
}}

.toast-dot-err {{
  background-color: {t["err"]};
  min-width: 7px;
  min-height: 7px;
  border-radius: 9999px;
}}

.toast-text {{
  font-size: {px(12)};
  font-weight: 500;
  color: {t["text"]};
}}

/* Minimal Loading Screen */
@keyframes nexvar-breathe {{
  0% {{ opacity: 1.0; transform: scale(1.0); }}
  50% {{ opacity: 0.72; transform: scale(0.96); }}
  100% {{ opacity: 1.0; transform: scale(1.0); }}
}}

.splash-backdrop {{
  background-color: {t["bg"]};
  background-image: none;
  border: none;
  border-radius: 0px;
}}

.splash-card {{
  background-color: {t["surface"]};
  background-image: none;
  border: 1px solid {t["border"]};
  border-radius: 16px;
  padding: 36px 44px 32px 44px;
  box-shadow: none;
}}

.splash-badge {{
  min-width: 64px;
  min-height: 64px;
  border-radius: 14px;
  background-color: {t["badge_bg"]};
  background-image: none;
  border: none;
  color: {t["badge_fg"]};
  font-family: "Red Hat Display", "Adwaita Sans", sans-serif;
  font-size: 30px;
  font-weight: 800;
  animation: nexvar-breathe 1.8s ease-in-out infinite;
}}

.splash-title {{
  font-family: "Red Hat Display", "Adwaita Sans", sans-serif;
  font-size: 22px;
  font-weight: 700;
  letter-spacing: -0.02em;
  color: {t["text"]};
}}

.splash-subtitle {{
  font-size: 10px;
  font-weight: 700;
  letter-spacing: 0.16em;
  color: {t["muted"]};
}}

.splash-status {{
  font-size: 12px;
  font-weight: 500;
  color: {t["muted"]};
}}

progressbar.splash-progress trough {{
  background-color: {t["count_bg"]};
  border-radius: 9999px;
  min-height: 3px;
  min-width: 220px;
  border: none;
}}

progressbar.splash-progress progress {{
  background-color: {t["accent_bg"]};
  background-image: none;
  border-radius: 9999px;
  min-height: 3px;
  border: none;
  box-shadow: none;
}}

/* Settings & Popovers */
popover > contents {{
  background-color: {t["surface"]};
  border: 1px solid {t["border_strong"]};
  border-radius: 10px;
  padding: 5px;
  box-shadow: 0 10px 26px rgba(0, 0, 0, 0.18);
  color: {t["text"]};
}}

button.menu-item-btn {{
  background: transparent;
  border: none;
  border-radius: 7px;
  padding: 6px 11px;
  color: {t["text_soft"]};
  font-size: 12.5px;
  font-weight: 500;
  box-shadow: none;
}}

button.menu-item-btn:hover {{
  background-color: {t["control_hover"]};
  color: {t["text"]};
}}

.inspector-surface {{
  background-color: {t["bg"]};
  background-image: none;
  color: {t["text"]};
  border-radius: 14px;
}}

.inspector-field {{
  background-color: {t["surface"]};
  border: 1px solid {t["border"]};
  border-radius: 10px;
  padding: 9px 13px;
}}

.inspector-label {{
  font-size: 9.5px;
  font-weight: 700;
  letter-spacing: 0.11em;
  color: {t["section"]};
}}

.inspector-value {{
  font-family: "JetBrainsMono Nerd Font", "Adwaita Mono", monospace;
  font-size: 11.5px;
  color: {t["text_soft"]};
}}

.settings-card {{
  background-color: {t["surface"]};
  border: 1px solid {t["border"]};
  border-radius: 11px;
  padding: 13px 15px;
  box-shadow: none;
}}

.settings-row-title {{
  font-family: "Red Hat Display", "Adwaita Sans", sans-serif;
  font-size: 13.5px;
  font-weight: 600;
  color: {t["text"]};
}}

.settings-row-sub {{
  font-size: 11.5px;
  color: {t["muted"]};
}}

.scale-badge {{
  background-color: {t["control_hover"]};
  color: {t["text"]};
  border: 1px solid {t["border_strong"]};
  border-radius: 6px;
  padding: 2px 9px;
  font-family: "JetBrainsMono Nerd Font", "Adwaita Mono", monospace;
  font-size: 11.5px;
  font-weight: 700;
}}

scale.ios-slider trough {{
  background-color: {t["count_bg"]};
  min-height: 4px;
  border-radius: 9999px;
  border: none;
}}

scale.ios-slider highlight {{
  background-color: {t["accent_bg"]};
  background-image: none;
  border-radius: 9999px;
  min-height: 4px;
  border: none;
}}

scale.ios-slider slider {{
  background-color: {t["accent_bg"]};
  border: 2px solid {t["surface"]};
  border-radius: 9999px;
  min-width: 16px;
  min-height: 16px;
  margin: -6px 0;
  box-shadow: none;
}}

button.preset-pill {{
  background-color: {t["control_hover"]};
  border: 1px solid {t["border"]};
  border-radius: 7px;
  padding: 4px 10px;
  color: {t["text_soft"]};
  font-size: 11.5px;
  font-weight: 600;
  box-shadow: none;
}}

button.preset-pill:hover {{
  border-color: {t["border_strong"]};
  color: {t["text"]};
}}

button.preset-pill.active {{
  background-color: {t["accent_bg"]};
  background-image: none;
  border-color: {t["accent_bg"]};
  color: {t["accent_fg"]};
  box-shadow: none;
}}

button.preset-pill.active label {{
  color: {t["accent_fg"]};
}}

switch.ios-switch {{
  background-color: {t["count_bg"]};
  border: 1px solid {t["border_strong"]};
  border-radius: 9999px;
  min-width: 42px;
  min-height: 24px;
}}

switch.ios-switch:checked {{
  background-color: {t["accent_bg"]};
  background-image: none;
  border-color: {t["accent_bg"]};
}}

switch.ios-switch slider {{
  background-color: {t["surface"] if not is_dark else "#ffffff"};
  border-radius: 9999px;
  min-width: 18px;
  min-height: 18px;
  margin: 2px;
  box-shadow: none;
}}

scrolledwindow scrollbar slider {{
  background-color: {t["scroll"]};
  border-radius: 9999px;
  min-width: 5px;
  min-height: 28px;
  margin: 3px 2px;
  border: none;
}}

scrolledwindow scrollbar slider:hover {{
  background-color: {t["scroll_hover"]};
}}

scrolledwindow scrollbar trough {{
  background: transparent;
  border: none;
}}

{_minimal_category_pill_rules(is_dark)}
"""


def _build_apple_css(is_dark: bool, scale: float) -> str:
    px = lambda v, minimum=1.0: _px(v, scale, minimum=minimum)  # noqa: E731
    if is_dark:
        tokens = {
            "window_bg": "#0b0f1a",
            "shell_bg": """
              radial-gradient(circle at 10% 10%, rgba(92, 107, 255, 0.24) 0%, rgba(92, 107, 255, 0.0) 42%),
              radial-gradient(circle at 90% 8%, rgba(168, 85, 247, 0.20) 0%, rgba(168, 85, 247, 0.0) 40%),
              radial-gradient(circle at 80% 90%, rgba(14, 165, 233, 0.16) 0%, rgba(14, 165, 233, 0.0) 44%),
              radial-gradient(circle at 18% 88%, rgba(236, 72, 153, 0.11) 0%, rgba(236, 72, 153, 0.0) 38%),
              linear-gradient(145deg, #0b0f1a 0%, #101627 52%, #0c1220 100%)
            """,
            "window_border": "rgba(255, 255, 255, 0.10)",
            "sidebar_bg": "linear-gradient(165deg, #1b2238 0%, #14192b 100%)",
            "sidebar_border": "#2a3352",
            "sidebar_highlight": "rgba(255, 255, 255, 0.10)",
            "sidebar_shadow": "0 12px 30px rgba(0, 0, 0, 0.36)",
            "text": "#f3f5fc",
            "text_soft": "#cbd3e6",
            "muted": "#8e99b5",
            "section_fg": "#73809e",
            "divider": "#262f4b",
            "accent": "#7082ff",
            "accent_hover": "#8191ff",
            "accent_soft": "rgba(112, 130, 255, 0.22)",
            "accent_ring": "#7d8eff",
            "nav_hover": "#232c47",
            "nav_active_bg": "linear-gradient(135deg, #2d3869 0%, #312c62 100%)",
            "nav_active_border": "#5260a8",
            "nav_active_fg": "#f0f3ff",
            "count_bg": "#252e4a",
            "count_fg": "#a3afc9",
            "count_active_bg": "#404d8a",
            "count_active_fg": "#ffffff",
            "surface_bg": "linear-gradient(155deg, #1c243a 0%, #161c2f 100%)",
            "surface_hover": "linear-gradient(155deg, #242e4a 0%, #1c243b 100%)",
            "surface_border": "#2a3452",
            "surface_border_hover": "#5b6ac0",
            "surface_inset": "rgba(255, 255, 255, 0.08)",
            "surface_shadow": "0 8px 20px rgba(0, 0, 0, 0.26)",
            "surface_shadow_hover": "0 14px 30px rgba(0, 0, 0, 0.42)",
            "control_bg": "#1a2136",
            "control_hover": "#252e4a",
            "control_active": "#2e395c",
            "control_border": "#2b3554",
            "search_bg": "#161d31",
            "search_focus_bg": "#1b233b",
            "search_border": "#2c3656",
            "keycap_bg": "#232b45",
            "keycap_border": "#333e63",
            "keycap_fg": "#9aa6c4",
            "icon_well_bg": "#222a44",
            "icon_well_border": "#313c5e",
            "star_idle": "#6f7b99",
            "star_active": "#ffc84a",
            "open_bg": "#252e4a",
            "open_fg": "#eef1ff",
            "open_hover_bg": "linear-gradient(135deg, #6374ff 0%, #8b5cf6 100%)",
            "open_hover_fg": "#ffffff",
            "open_border": "#343f66",
            "toast_bg": "#1d243b",
            "toast_border": "#344066",
            "toast_shadow": "0 14px 36px rgba(0, 0, 0, 0.48)",
            "scroll_thumb": "#313b5c",
            "scroll_thumb_hover": "#465480",
            "popover_bg": "#1b2238",
            "popover_border": "#323d63",
            "dialog_bg": "linear-gradient(160deg, #171e33 0%, #111626 100%)",
            "splash_bg": "#0b0f1a",
            "splash_card_bg": "linear-gradient(165deg, #1b2238 0%, #14192b 100%)",
            "badge_ok": "#34d399",
            "badge_warn": "#fbbf24",
            "badge_err": "#fb7185",
            "terminal_bg": "#143536",
            "terminal_fg": "#5eead4",
        }
    else:
        tokens = {
            "window_bg": "#eef2fa",
            "shell_bg": """
              radial-gradient(circle at 10% 10%, rgba(129, 140, 248, 0.20) 0%, rgba(129, 140, 248, 0.0) 42%),
              radial-gradient(circle at 90% 8%, rgba(192, 132, 252, 0.17) 0%, rgba(192, 132, 252, 0.0) 40%),
              radial-gradient(circle at 78% 90%, rgba(56, 189, 248, 0.15) 0%, rgba(56, 189, 248, 0.0) 44%),
              radial-gradient(circle at 18% 86%, rgba(251, 146, 190, 0.12) 0%, rgba(251, 146, 190, 0.0) 40%),
              linear-gradient(145deg, #edf1fb 0%, #f3f1fa 50%, #ebf3fc 100%)
            """,
            "window_border": "#dbe2f2",
            "sidebar_bg": "linear-gradient(165deg, #ffffff 0%, #f5f7fd 100%)",
            "sidebar_border": "#dde3f2",
            "sidebar_highlight": "#ffffff",
            "sidebar_shadow": "0 10px 28px rgba(45, 58, 110, 0.08)",
            "text": "#171c2c",
            "text_soft": "#3a4259",
            "muted": "#66708a",
            "section_fg": "#848ea8",
            "divider": "#e3e8f4",
            "accent": "#4f60f0",
            "accent_hover": "#4051df",
            "accent_soft": "rgba(79, 96, 240, 0.13)",
            "accent_ring": "#6d7cf6",
            "nav_hover": "#edf1fa",
            "nav_active_bg": "linear-gradient(135deg, #e5e9ff 0%, #ece7ff 100%)",
            "nav_active_border": "#c3cbff",
            "nav_active_fg": "#3443c9",
            "count_bg": "#e8ecf6",
            "count_fg": "#5d6782",
            "count_active_bg": "#cfd6ff",
            "count_active_fg": "#2f3dc0",
            "surface_bg": "linear-gradient(155deg, #ffffff 0%, #f8fafe 100%)",
            "surface_hover": "linear-gradient(155deg, #ffffff 0%, #f2f5fd 100%)",
            "surface_border": "#e1e7f4",
            "surface_border_hover": "#a5b2fa",
            "surface_inset": "#ffffff",
            "surface_shadow": "0 6px 18px rgba(45, 58, 110, 0.07)",
            "surface_shadow_hover": "0 12px 26px rgba(55, 70, 145, 0.13)",
            "control_bg": "#f7f9fe",
            "control_hover": "#eef2fc",
            "control_active": "#ffffff",
            "control_border": "#dce2f1",
            "search_bg": "#ffffff",
            "search_focus_bg": "#ffffff",
            "search_border": "#dce2f2",
            "keycap_bg": "#edf1fa",
            "keycap_border": "#d6ddee",
            "keycap_fg": "#5d6782",
            "icon_well_bg": "#f1f4fc",
            "icon_well_border": "#e1e7f4",
            "star_idle": "#939db5",
            "star_active": "#f59e0b",
            "open_bg": "#eef1fa",
            "open_fg": "#26304a",
            "open_hover_bg": "linear-gradient(135deg, #4f60f0 0%, #7c56f5 100%)",
            "open_hover_fg": "#ffffff",
            "open_border": "#dce2f2",
            "toast_bg": "#ffffff",
            "toast_border": "#d7deef",
            "toast_shadow": "0 12px 32px rgba(35, 48, 96, 0.16)",
            "scroll_thumb": "#c9d2e6",
            "scroll_thumb_hover": "#adb8d4",
            "popover_bg": "#ffffff",
            "popover_border": "#d9e0f0",
            "dialog_bg": "linear-gradient(160deg, #f9faff 0%, #eef2fb 100%)",
            "splash_bg": "#eef2fa",
            "splash_card_bg": "linear-gradient(165deg, #ffffff 0%, #f5f7fd 100%)",
            "badge_ok": "#10b981",
            "badge_warn": "#d97706",
            "badge_err": "#e11d48",
            "terminal_bg": "#dff6f2",
            "terminal_fg": "#0f766e",
        }

    return f"""
window.nexvar-window {{
  background-color: {tokens["window_bg"]};
  font-family: "Adwaita Sans", "Red Hat Text", "Noto Sans", sans-serif;
  color: {tokens["text"]};
}}

.app-shell {{
  background-color: {tokens["window_bg"]};
  background-image: {tokens["shell_bg"]};
  border: none;
  border-radius: 0px;
  color: {tokens["text"]};
}}

/* Floating Liquid Glass Sidebar */
.glass-sidebar {{
  background-image: {tokens["sidebar_bg"]};
  border: 1px solid {tokens["sidebar_border"]};
  border-radius: 20px;
  box-shadow: {tokens["sidebar_shadow"]}, inset 0 1px 0 {tokens["sidebar_highlight"]};
}}

/* macOS Window Traffic Lights */
.traffic-row {{
  padding: 2px 0 4px 0;
}}

button.traffic-dot {{
  min-width: 13px;
  min-height: 13px;
  padding: 0;
  border-radius: 9999px;
  border: 1px solid rgba(0, 0, 0, 0.14);
  box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.42);
  color: transparent;
  font-size: 9px;
  font-weight: 800;
  transition: all 140ms ease;
}}

button.traffic-close {{
  background-color: #ff5f57;
}}

button.traffic-min {{
  background-color: #febc2e;
}}

button.traffic-max {{
  background-color: #28c840;
}}

.traffic-row:hover button.traffic-dot {{
  color: rgba(40, 20, 10, 0.72);
}}

button.traffic-dot:hover {{
  transform: scale(1.12);
}}

/* Brand lockup */
.brand-badge {{
  min-width: {px(40)};
  min-height: {px(40)};
  border-radius: {px(13)};
  background-image: linear-gradient(145deg, #5a6bff 0%, #8b5cf6 58%, #38bdf8 100%);
  border: 1px solid rgba(255, 255, 255, 0.45);
  box-shadow: 0 6px 16px rgba(89, 107, 245, 0.36), inset 0 1px 0 rgba(255, 255, 255, 0.55);
  color: #ffffff;
  font-family: "Red Hat Display", "Adwaita Sans", sans-serif;
  font-size: {px(18)};
  font-weight: 800;
}}

.brand-title {{
  font-family: "Red Hat Display", "Adwaita Sans", sans-serif;
  font-size: {px(17)};
  font-weight: 800;
  letter-spacing: -0.02em;
  color: {tokens["text"]};
}}

.brand-subtitle {{
  font-size: {px(10)};
  font-weight: 700;
  letter-spacing: 0.12em;
  color: {tokens["muted"]};
}}

.sidebar-section-label {{
  font-size: {px(10)};
  font-weight: 800;
  letter-spacing: 0.11em;
  color: {tokens["section_fg"]};
  padding: {px(2)} {px(10)} {px(4)} {px(10)};
}}

.glass-divider {{
  background-color: {tokens["divider"]};
  min-height: 1px;
}}

/* Navigation Pills */
button.nav-item {{
  background: transparent;
  border: 1px solid transparent;
  border-radius: {px(12)};
  padding: {px(5.5)} {px(10)};
  color: {tokens["text_soft"]};
  font-size: {px(13)};
  font-weight: 600;
  transition: all 150ms cubic-bezier(0.22, 1, 0.36, 1);
  box-shadow: none;
}}

button.nav-item:hover {{
  background-color: {tokens["nav_hover"]};
  color: {tokens["text"]};
}}

button.nav-item.active {{
  background-image: {tokens["nav_active_bg"]};
  border: 1px solid {tokens["nav_active_border"]};
  box-shadow: inset 0 1px 0 {tokens["surface_inset"]}, 0 3px 10px rgba(79, 96, 240, 0.10);
  color: {tokens["nav_active_fg"]};
  font-weight: 700;
}}

.nav-count {{
  background-color: {tokens["count_bg"]};
  color: {tokens["count_fg"]};
  border-radius: 9999px;
  padding: {px(1)} {px(8)};
  font-size: {px(11)};
  font-weight: 700;
  font-feature-settings: "tnum";
}}

button.nav-item.active .nav-count {{
  background-color: {tokens["count_active_bg"]};
  color: {tokens["count_active_fg"]};
}}

.sidebar-footer-card {{
  background-color: {tokens["control_bg"]};
  border: 1px solid {tokens["control_border"]};
  border-radius: {px(14)};
  padding: {px(10)} {px(12)};
  box-shadow: inset 0 1px 0 {tokens["surface_inset"]};
}}

.sidebar-footer-title {{
  font-size: {px(11.5)};
  font-weight: 700;
  color: {tokens["text"]};
}}

.sidebar-footer-sub {{
  font-size: {px(10.5)};
  color: {tokens["muted"]};
}}

/* Hero Header */
.hero-title {{
  font-family: "Red Hat Display", "Adwaita Sans", sans-serif;
  font-size: {px(28)};
  font-weight: 800;
  letter-spacing: -0.025em;
  color: {tokens["text"]};
}}

.hero-subtitle {{
  font-size: {px(13)};
  font-weight: 500;
  color: {tokens["muted"]};
}}

.shelf-title {{
  font-family: "Red Hat Display", "Adwaita Sans", sans-serif;
  font-size: {px(12.5)};
  font-weight: 800;
  letter-spacing: 0.01em;
  color: {tokens["text_soft"]};
}}

/* Glass Control Pills */
.glass-pill-group {{
  background-color: {tokens["control_bg"]};
  border: 1px solid {tokens["control_border"]};
  border-radius: {px(14)};
  padding: 3px;
  box-shadow: inset 0 1px 0 {tokens["surface_inset"]};
}}

button.glass-icon-btn {{
  background-color: {tokens["control_bg"]};
  border: 1px solid {tokens["control_border"]};
  border-radius: {px(13)};
  padding: {px(6)} {px(10)};
  min-height: {px(36)};
  min-width: {px(36)};
  color: {tokens["text_soft"]};
  box-shadow: inset 0 1px 0 {tokens["surface_inset"]};
  transition: all 160ms cubic-bezier(0.22, 1, 0.36, 1);
}}

button.glass-icon-btn:hover {{
  background-color: {tokens["control_hover"]};
  color: {tokens["text"]};
  border-color: {tokens["surface_border_hover"]};
}}

button.seg-btn {{
  background: transparent;
  border: 1px solid transparent;
  border-radius: {px(10)};
  padding: {px(5)} {px(10)};
  min-height: {px(28)};
  color: {tokens["muted"]};
  box-shadow: none;
  transition: all 150ms ease;
}}

button.seg-btn:hover {{
  color: {tokens["text"]};
}}

button.seg-btn.active {{
  background-color: {tokens["control_active"]};
  border: 1px solid {tokens["surface_border"]};
  box-shadow: 0 2px 6px rgba(0, 0, 0, 0.12), inset 0 1px 0 {tokens["surface_inset"]};
  color: {tokens["accent"]};
}}

button.seg-btn.active image {{
  color: {tokens["nav_active_fg"]};
}}

menubutton.sort-btn > button {{
  background-color: {tokens["control_bg"]};
  border: 1px solid {tokens["control_border"]};
  border-radius: {px(13)};
  padding: {px(6)} {px(12)};
  min-height: {px(36)};
  color: {tokens["text_soft"]};
  font-size: {px(12.5)};
  font-weight: 600;
  box-shadow: inset 0 1px 0 {tokens["surface_inset"]};
  transition: all 160ms ease;
}}

menubutton.sort-btn > button:hover {{
  background-color: {tokens["control_hover"]};
  color: {tokens["text"]};
  border-color: {tokens["surface_border_hover"]};
}}

/* Spotlight Search Bar */
.search-shell {{
  background-color: {tokens["search_bg"]};
  border: 1px solid {tokens["search_border"]};
  border-radius: {px(18)};
  padding: {px(4)} {px(12)} {px(4)} {px(16)};
  min-height: {px(46)};
  box-shadow: {tokens["surface_shadow"]}, inset 0 1px 0 {tokens["surface_inset"]};
  transition: all 180ms cubic-bezier(0.22, 1, 0.36, 1);
}}

.search-shell.focused {{
  background-color: {tokens["search_focus_bg"]};
  border-color: {tokens["accent_ring"]};
  box-shadow: 0 0 0 3px {tokens["accent_soft"]}, {tokens["surface_shadow_hover"]}, inset 0 1px 0 {tokens["surface_inset"]};
}}

.search-icon {{
  color: {tokens["muted"]};
}}

entry.spotlight-entry {{
  background: transparent;
  border: none;
  box-shadow: none;
  outline: none;
  color: {tokens["text"]};
  font-size: {px(14.5)};
  font-weight: 500;
  padding: {px(6)} 2px;
  caret-color: {tokens["accent"]};
}}

entry.spotlight-entry placeholder {{
  color: {tokens["muted"]};
}}

.keycap {{
  background-color: {tokens["keycap_bg"]};
  border: 1px solid {tokens["keycap_border"]};
  border-radius: {px(7)};
  padding: {px(2)} {px(7)};
  font-family: "JetBrainsMono Nerd Font", "Adwaita Mono", monospace;
  font-size: {px(10.5)};
  font-weight: 700;
  color: {tokens["keycap_fg"]};
}}

button.search-clear-btn {{
  background-color: {tokens["keycap_bg"]};
  border: none;
  border-radius: 9999px;
  min-width: {px(24)};
  min-height: {px(24)};
  padding: 0;
  color: {tokens["muted"]};
  box-shadow: none;
}}

button.search-clear-btn:hover {{
  background-color: {tokens["control_hover"]};
  color: {tokens["text"]};
}}

/* Quick Launch Shelf Tiles */
button.quick-tile {{
  background-image: {tokens["surface_bg"]};
  border: 1px solid {tokens["surface_border"]};
  border-radius: {px(18)};
  padding: {px(12)} {px(14)};
  box-shadow: {tokens["surface_shadow"]}, inset 0 1px 0 {tokens["surface_inset"]};
  transition: all 180ms cubic-bezier(0.22, 1, 0.36, 1);
}}

button.quick-tile:hover {{
  background-image: {tokens["surface_hover"]};
  border-color: {tokens["surface_border_hover"]};
  box-shadow: {tokens["surface_shadow_hover"]}, inset 0 1px 0 {tokens["surface_inset"]};
  transform: translateY(-2px);
}}

.quick-tile-name {{
  font-size: {px(12.5)};
  font-weight: 700;
  color: {tokens["text"]};
}}

.quick-tile-meta {{
  font-size: {px(11)};
  color: {tokens["muted"]};
}}

/* App Cards (Grid View) */
flowbox.app-flowbox,
flowbox.app-flowbox flowboxchild {{
  background: transparent;
  border: none;
  padding: 0;
  outline: none;
}}

flowbox.app-flowbox flowboxchild:selected {{
  background: transparent;
}}

.app-card {{
  background-image: {tokens["surface_bg"]};
  border: 1px solid {tokens["surface_border"]};
  border-radius: {px(20)};
  padding: {px(15)};
  box-shadow: {tokens["surface_shadow"]}, inset 0 1px 0 {tokens["surface_inset"]};
  transition: background-image 150ms ease, border-color 150ms ease, box-shadow 170ms ease, transform 170ms cubic-bezier(0.22, 1, 0.36, 1);
}}

.app-card:hover {{
  background-image: {tokens["surface_hover"]};
  border-color: {tokens["surface_border_hover"]};
  box-shadow: {tokens["surface_shadow_hover"]}, inset 0 1px 0 {tokens["surface_inset"]};
  transform: translateY(-3px);
}}

.app-card.security-tool-card {{
  padding: {px(8)};
}}

.security-tool-preview {{
  background-color: #0c1421;
  border: 1px solid #25344d;
  border-radius: {px(13)};
  padding: {px(8)};
  box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.04);
}}

.security-tool-kind,
.security-tool-status {{
  border-radius: 9999px;
  padding: {px(2)} {px(7)};
  font-size: {px(9)};
  font-weight: 800;
}}

.security-tool-kind {{
  background-color: #1b2b42;
  color: #a9d8ff;
}}

.security-tool-status.security-installed {{
  background-color: #12392e;
  color: #6ee7b7;
}}

.security-tool-status.security-available {{
  background-color: #263448;
  color: #c4d2e3;
}}

.security-preview-heading {{
  color: #7d9bb8;
  font-family: "Adwaita Mono", monospace;
  font-size: {px(9)};
  font-weight: 800;
  letter-spacing: 0.06em;
}}

.security-preview-name {{
  color: #dce8f8;
  font-family: "Adwaita Mono", monospace;
  font-size: {px(12)};
  font-weight: 800;
}}

.security-preview-line {{
  background-color: #2b7896;
  border-radius: 9999px;
}}

.security-card-actions button.open-pill {{
  padding: {px(1)} {px(5)};
  min-height: {px(24)};
  font-size: {px(9.5)};
}}

.security-card-actions button.primary-pill {{
  padding: {px(2)} {px(6)};
  min-height: {px(24)};
  font-size: {px(10)};
}}

.security-card-actions button.card-tool-btn {{
  min-width: {px(24)};
  min-height: {px(24)};
}}

.security-card-actions menubutton.open-pill {{
  padding: {px(1)} {px(4)};
  min-width: {px(24)};
  min-height: {px(24)};
}}

.app-card.security-theme-cyan,
.app-card-row.security-theme-cyan {{ border-color: rgba(6, 182, 212, 0.42); }}
.security-theme-cyan .security-tool-kind {{ background-color: rgba(6, 182, 212, 0.14); color: #67e8f9; border: 1px solid rgba(6, 182, 212, 0.35); }}
.security-theme-cyan .security-preview-line {{ background-color: #06b6d4; }}
.security-theme-cyan button.primary-pill {{ background-image: none; background-color: #06b6d4; border-color: #06b6d4; color: #07151b; }}
.security-theme-cyan button.primary-pill label {{ color: #07151b; }}
.app-card.security-theme-cyan:hover,
.app-card-row.security-theme-cyan:hover {{ border-color: #22d3ee; box-shadow: 0 0 25px rgba(6, 182, 212, 0.22); }}

.app-card.security-theme-emerald,
.app-card-row.security-theme-emerald {{ border-color: rgba(16, 185, 129, 0.42); }}
.security-theme-emerald .security-tool-kind {{ background-color: rgba(16, 185, 129, 0.14); color: #6ee7b7; border: 1px solid rgba(16, 185, 129, 0.35); }}
.security-theme-emerald .security-preview-line {{ background-color: #10b981; }}
.security-theme-emerald button.primary-pill {{ background-image: none; background-color: #10b981; border-color: #10b981; color: #052117; }}
.security-theme-emerald button.primary-pill label {{ color: #052117; }}
.app-card.security-theme-emerald:hover,
.app-card-row.security-theme-emerald:hover {{ border-color: #34d399; box-shadow: 0 0 25px rgba(16, 185, 129, 0.22); }}

.app-card.security-theme-red,
.app-card-row.security-theme-red {{ border-color: rgba(239, 68, 68, 0.45); }}
.security-theme-red .security-tool-kind {{ background-color: rgba(239, 68, 68, 0.14); color: #fca5a5; border: 1px solid rgba(239, 68, 68, 0.38); }}
.security-theme-red .security-preview-line {{ background-color: #ef4444; }}
.security-theme-red button.primary-pill {{ background-image: none; background-color: #dc2626; border-color: #ef4444; color: #ffffff; }}
.security-theme-red button.primary-pill label {{ color: #ffffff; }}
.app-card.security-theme-red:hover,
.app-card-row.security-theme-red:hover {{ border-color: #f87171; box-shadow: 0 0 25px rgba(239, 68, 68, 0.22); }}

.app-card.security-theme-amber,
.app-card-row.security-theme-amber {{ border-color: rgba(245, 158, 11, 0.42); }}
.security-theme-amber .security-tool-kind {{ background-color: rgba(245, 158, 11, 0.14); color: #fcd34d; border: 1px solid rgba(245, 158, 11, 0.35); }}
.security-theme-amber .security-preview-line {{ background-color: #f59e0b; }}
.security-theme-amber button.primary-pill {{ background-image: none; background-color: #f59e0b; border-color: #f59e0b; color: #211504; }}
.security-theme-amber button.primary-pill label {{ color: #211504; }}
.app-card.security-theme-amber:hover,
.app-card-row.security-theme-amber:hover {{ border-color: #fbbf24; box-shadow: 0 0 25px rgba(245, 158, 11, 0.22); }}

.app-card.security-theme-violet,
.app-card-row.security-theme-violet {{ border-color: rgba(139, 92, 246, 0.42); }}
.security-theme-violet .security-tool-kind {{ background-color: rgba(139, 92, 246, 0.14); color: #c4b5fd; border: 1px solid rgba(139, 92, 246, 0.35); }}
.security-theme-violet .security-preview-line {{ background-color: #8b5cf6; }}
.security-theme-violet button.primary-pill {{ background-image: none; background-color: #7c3aed; border-color: #8b5cf6; color: #ffffff; }}
.security-theme-violet button.primary-pill label {{ color: #ffffff; }}
.app-card.security-theme-violet:hover,
.app-card-row.security-theme-violet:hover {{ border-color: #a78bfa; box-shadow: 0 0 25px rgba(139, 92, 246, 0.22); }}

.app-card.security-theme-sky,
.app-card-row.security-theme-sky {{ border-color: rgba(56, 189, 248, 0.42); }}
.security-theme-sky .security-tool-kind {{ background-color: rgba(56, 189, 248, 0.14); color: #7dd3fc; border: 1px solid rgba(56, 189, 248, 0.35); }}
.security-theme-sky .security-preview-line {{ background-color: #38bdf8; }}
.security-theme-sky button.primary-pill {{ background-image: none; background-color: #38bdf8; border-color: #38bdf8; color: #061827; }}
.security-theme-sky button.primary-pill label {{ color: #061827; }}
.app-card.security-theme-sky:hover,
.app-card-row.security-theme-sky:hover {{ border-color: #7dd3fc; box-shadow: 0 0 25px rgba(56, 189, 248, 0.22); }}

.app-card.security-theme-blue,
.app-card-row.security-theme-blue {{ border-color: rgba(59, 130, 246, 0.42); }}
.security-theme-blue .security-tool-kind {{ background-color: rgba(59, 130, 246, 0.14); color: #93c5fd; border: 1px solid rgba(59, 130, 246, 0.35); }}
.security-theme-blue .security-preview-line {{ background-color: #3b82f6; }}
.security-theme-blue button.primary-pill {{ background-image: none; background-color: #3b82f6; border-color: #3b82f6; color: #07152b; }}
.security-theme-blue button.primary-pill label {{ color: #07152b; }}
.app-card.security-theme-blue:hover,
.app-card-row.security-theme-blue:hover {{ border-color: #60a5fa; box-shadow: 0 0 25px rgba(59, 130, 246, 0.22); }}

.app-card-row {{
  background-image: {tokens["surface_bg"]};
  border: 1px solid {tokens["surface_border"]};
  border-radius: {px(17)};
  padding: {px(10)} {px(14)};
  box-shadow: {tokens["surface_shadow"]}, inset 0 1px 0 {tokens["surface_inset"]};
  transition: all 170ms cubic-bezier(0.22, 1, 0.36, 1);
}}

.app-card-row:hover {{
  background-image: {tokens["surface_hover"]};
  border-color: {tokens["surface_border_hover"]};
  box-shadow: {tokens["surface_shadow_hover"]}, inset 0 1px 0 {tokens["surface_inset"]};
  transform: translateX(2px);
}}

.icon-well {{
  background-color: {tokens["icon_well_bg"]};
  border: 1px solid {tokens["icon_well_border"]};
  border-radius: {px(15)};
  min-width: {px(48)};
  min-height: {px(48)};
  box-shadow: inset 0 1px 0 {tokens["surface_inset"]};
}}

.icon-well-sm {{
  background-color: {tokens["icon_well_bg"]};
  border: 1px solid {tokens["icon_well_border"]};
  border-radius: {px(12)};
  min-width: {px(38)};
  min-height: {px(38)};
  box-shadow: inset 0 1px 0 {tokens["surface_inset"]};
}}

.icon-well-lg {{
  background-color: {tokens["icon_well_bg"]};
  border: 1px solid {tokens["icon_well_border"]};
  border-radius: {px(20)};
  min-width: {px(72)};
  min-height: {px(72)};
  box-shadow: 0 8px 20px rgba(0, 0, 0, 0.14), inset 0 1px 0 {tokens["surface_inset"]};
}}

.monogram-label {{
  color: #ffffff;
  font-family: "Red Hat Display", "Adwaita Sans", sans-serif;
  font-size: {px(16)};
  font-weight: 800;
  letter-spacing: -0.02em;
}}

.monogram-label-sm {{
  color: #ffffff;
  font-family: "Red Hat Display", "Adwaita Sans", sans-serif;
  font-size: {px(13)};
  font-weight: 800;
}}

.monogram-label-lg {{
  color: #ffffff;
  font-family: "Red Hat Display", "Adwaita Sans", sans-serif;
  font-size: {px(24)};
  font-weight: 800;
}}

.card-title {{
  font-family: "Red Hat Display", "Adwaita Sans", sans-serif;
  font-size: {px(15)};
  font-weight: 700;
  letter-spacing: -0.01em;
  color: {tokens["text"]};
}}

.card-desc {{
  font-size: {px(12)};
  color: {tokens["muted"]};
  line-height: 1.35;
}}

.category-pill {{
  border-radius: 9999px;
  padding: {px(3)} {px(9)};
  font-size: {px(10)};
  font-weight: 800;
  letter-spacing: 0.04em;
}}

.terminal-pill {{
  background-color: {tokens["terminal_bg"]};
  color: {tokens["terminal_fg"]};
  border-radius: 9999px;
  padding: {px(2)} {px(7)};
  font-family: "JetBrainsMono Nerd Font", "Adwaita Mono", monospace;
  font-size: {px(9.5)};
  font-weight: 700;
}}

button.card-tool-btn {{
  background: transparent;
  border: 1px solid transparent;
  border-radius: 9999px;
  min-width: {px(28)};
  min-height: {px(28)};
  padding: 0;
  color: {tokens["star_idle"]};
  box-shadow: none;
  transition: all 150ms ease;
}}

button.card-tool-btn:hover {{
  background-color: {tokens["nav_hover"]};
  color: {tokens["text"]};
}}

button.card-tool-btn.starred {{
  color: {tokens["star_active"]};
}}

button.open-pill {{
  background-color: {tokens["open_bg"]};
  border: 1px solid {tokens["open_border"]};
  border-radius: 9999px;
  padding: {px(5)} {px(14)};
  min-height: {px(28)};
  color: {tokens["open_fg"]};
  font-size: {px(12)};
  font-weight: 700;
  box-shadow: inset 0 1px 0 {tokens["surface_inset"]};
  transition: background-color 140ms ease, box-shadow 140ms ease, border-color 140ms ease;
}}

button.open-pill:hover,
.app-card:hover button.open-pill,
.app-card-row:hover button.open-pill {{
  background-image: {tokens["open_hover_bg"]};
  color: {tokens["open_hover_fg"]};
  border-color: transparent;
  box-shadow: 0 5px 14px rgba(89, 107, 245, 0.34), inset 0 1px 0 rgba(255, 255, 255, 0.35);
}}

button.open-pill:hover label,
.app-card:hover button.open-pill label,
.app-card-row:hover button.open-pill label {{
  color: #ffffff;
}}

button.primary-pill {{
  background-image: linear-gradient(135deg, #5566f6 0%, #8b5cf6 100%);
  border: 1px solid rgba(255, 255, 255, 0.25);
  border-radius: 9999px;
  padding: {px(8)} {px(18)};
  color: #ffffff;
  font-size: {px(13)};
  font-weight: 700;
  box-shadow: 0 6px 16px rgba(89, 107, 245, 0.32), inset 0 1px 0 rgba(255, 255, 255, 0.38);
  transition: all 160ms ease;
}}

button.primary-pill:hover {{
  filter: brightness(1.06);
  transform: translateY(-1px);
}}

/* Empty State Card */
.empty-card {{
  background-image: {tokens["surface_bg"]};
  border: 1px solid {tokens["surface_border"]};
  border-radius: {px(24)};
  padding: {px(40)} {px(32)};
  box-shadow: {tokens["surface_shadow"]}, inset 0 1px 0 {tokens["surface_inset"]};
}}

.empty-title {{
  font-family: "Red Hat Display", "Adwaita Sans", sans-serif;
  font-size: {px(19)};
  font-weight: 800;
  color: {tokens["text"]};
}}

.empty-sub {{
  font-size: {px(13)};
  color: {tokens["muted"]};
}}

/* Dynamic Island Toast Pill */
.toast-pill {{
  background-color: {tokens["toast_bg"]};
  border: 1px solid {tokens["toast_border"]};
  border-radius: 9999px;
  padding: {px(8)} {px(16)};
  box-shadow: {tokens["toast_shadow"]}, inset 0 1px 0 {tokens["surface_inset"]};
}}

.toast-dot-ok {{
  background-color: {tokens["badge_ok"]};
  min-width: 8px;
  min-height: 8px;
  border-radius: 9999px;
  box-shadow: 0 0 8px {tokens["badge_ok"]};
}}

.toast-dot-warn {{
  background-color: {tokens["badge_warn"]};
  min-width: 8px;
  min-height: 8px;
  border-radius: 9999px;
  box-shadow: 0 0 8px {tokens["badge_warn"]};
}}

.toast-dot-err {{
  background-color: {tokens["badge_err"]};
  min-width: 8px;
  min-height: 8px;
  border-radius: 9999px;
  box-shadow: 0 0 8px {tokens["badge_err"]};
}}

.toast-text {{
  font-size: {px(12.5)};
  font-weight: 600;
  color: {tokens["text"]};
}}

/* Liquid Glass Loading Screen */
@keyframes nexvar-pulse {{
  0% {{
    box-shadow: 0 10px 28px rgba(89, 107, 245, 0.42), 0 0 0 0 rgba(112, 130, 255, 0.48), inset 0 1px 0 rgba(255, 255, 255, 0.65);
    transform: scale(1.0);
  }}
  50% {{
    box-shadow: 0 14px 36px rgba(139, 92, 246, 0.50), 0 0 0 22px rgba(112, 130, 255, 0.0), inset 0 1px 0 rgba(255, 255, 255, 0.65);
    transform: scale(1.06);
  }}
  100% {{
    box-shadow: 0 10px 28px rgba(89, 107, 245, 0.42), 0 0 0 0 rgba(112, 130, 255, 0.0), inset 0 1px 0 rgba(255, 255, 255, 0.65);
    transform: scale(1.0);
  }}
}}

.splash-backdrop {{
  background-color: {tokens["splash_bg"]};
  background-image: {tokens["shell_bg"]};
  border: none;
  border-radius: 0px;
}}

.splash-card {{
  background-image: {tokens["splash_card_bg"]};
  border: 1px solid {tokens["sidebar_border"]};
  border-radius: 28px;
  padding: 40px 48px 34px 48px;
  box-shadow: 0 24px 60px rgba(0, 0, 0, 0.28), inset 0 1px 0 {tokens["sidebar_highlight"]};
}}

.splash-badge {{
  min-width: 78px;
  min-height: 78px;
  border-radius: 24px;
  background-image: linear-gradient(145deg, #5a6bff 0%, #8b5cf6 54%, #38bdf8 100%);
  border: 1px solid rgba(255, 255, 255, 0.52);
  color: #ffffff;
  font-family: "Red Hat Display", "Adwaita Sans", sans-serif;
  font-size: 36px;
  font-weight: 800;
  animation: nexvar-pulse 1.9s ease-in-out infinite;
}}

.splash-title {{
  font-family: "Red Hat Display", "Adwaita Sans", sans-serif;
  font-size: 26px;
  font-weight: 800;
  letter-spacing: -0.025em;
  color: {tokens["text"]};
}}

.splash-subtitle {{
  font-size: 11px;
  font-weight: 800;
  letter-spacing: 0.16em;
  color: {tokens["muted"]};
}}

.splash-status {{
  font-size: 12.5px;
  font-weight: 600;
  color: {tokens["text_soft"]};
}}

progressbar.splash-progress trough {{
  background-color: {tokens["count_bg"]};
  border-radius: 9999px;
  min-height: 6px;
  min-width: 240px;
  border: none;
}}

progressbar.splash-progress progress {{
  background-image: linear-gradient(90deg, #5a6bff 0%, #8b5cf6 55%, #38bdf8 100%);
  border-radius: 9999px;
  min-height: 6px;
  border: none;
  box-shadow: 0 0 10px rgba(99, 102, 241, 0.45);
}}

/* Settings Sheet & UI Scale Slider */
.settings-card {{
  background-color: {tokens["control_bg"]};
  border: 1px solid {tokens["control_border"]};
  border-radius: 18px;
  padding: 14px 16px;
  box-shadow: inset 0 1px 0 {tokens["surface_inset"]};
}}

.settings-row-title {{
  font-family: "Red Hat Display", "Adwaita Sans", sans-serif;
  font-size: 14px;
  font-weight: 700;
  color: {tokens["text"]};
}}

.settings-row-sub {{
  font-size: 12px;
  color: {tokens["muted"]};
}}

.scale-badge {{
  background-color: {tokens["accent_soft"]};
  color: {tokens["nav_active_fg"]};
  border: 1px solid {tokens["nav_active_border"]};
  border-radius: 9999px;
  padding: 3px 11px;
  font-family: "JetBrainsMono Nerd Font", "Adwaita Mono", monospace;
  font-size: 12px;
  font-weight: 800;
}}

scale.ios-slider trough {{
  background-color: {tokens["count_bg"]};
  min-height: 7px;
  border-radius: 9999px;
  border: 1px solid {tokens["control_border"]};
}}

scale.ios-slider highlight {{
  background-image: linear-gradient(90deg, #5a6bff 0%, #8b5cf6 100%);
  border-radius: 9999px;
  min-height: 7px;
  border: none;
}}

scale.ios-slider slider {{
  background-color: #ffffff;
  border: 1px solid rgba(79, 96, 240, 0.35);
  border-radius: 9999px;
  min-width: 20px;
  min-height: 20px;
  margin: -7px 0;
  box-shadow: 0 3px 10px rgba(0, 0, 0, 0.24);
  transition: transform 130ms ease;
}}

scale.ios-slider slider:hover {{
  transform: scale(1.12);
}}

button.preset-pill {{
  background-color: {tokens["count_bg"]};
  border: 1px solid {tokens["control_border"]};
  border-radius: 11px;
  padding: 5px 10px;
  color: {tokens["text_soft"]};
  font-size: 12px;
  font-weight: 700;
  box-shadow: none;
  transition: all 140ms ease;
}}

button.preset-pill:hover {{
  background-color: {tokens["control_hover"]};
  color: {tokens["text"]};
}}

button.preset-pill.active {{
  background-image: linear-gradient(135deg, #5566f6 0%, #8b5cf6 100%);
  border-color: transparent;
  color: #ffffff;
  box-shadow: 0 4px 12px rgba(89, 107, 245, 0.32), inset 0 1px 0 rgba(255, 255, 255, 0.35);
}}

button.preset-pill.active label {{
  color: #ffffff;
}}

switch.ios-switch {{
  background-color: {tokens["count_bg"]};
  border: 1px solid {tokens["control_border"]};
  border-radius: 9999px;
  min-width: 44px;
  min-height: 26px;
}}

switch.ios-switch:checked {{
  background-image: linear-gradient(135deg, #5566f6 0%, #8b5cf6 100%);
  border-color: transparent;
}}

switch.ios-switch slider {{
  background-color: #ffffff;
  border-radius: 9999px;
  min-width: 20px;
  min-height: 20px;
  margin: 2px;
  box-shadow: 0 2px 6px rgba(0, 0, 0, 0.22);
}}

/* Inspector Dialog / Popover */
popover > contents {{
  background-color: {tokens["popover_bg"]};
  border: 1px solid {tokens["popover_border"]};
  border-radius: 16px;
  padding: 6px;
  box-shadow: {tokens["toast_shadow"]};
  color: {tokens["text"]};
}}

button.menu-item-btn {{
  background: transparent;
  border: none;
  border-radius: 10px;
  padding: 7px 12px;
  color: {tokens["text_soft"]};
  font-size: 13px;
  font-weight: 600;
  box-shadow: none;
}}

button.menu-item-btn:hover {{
  background-color: {tokens["nav_hover"]};
  color: {tokens["text"]};
}}

.inspector-surface {{
  background-image: {tokens["dialog_bg"]};
  color: {tokens["text"]};
  border-radius: 20px;
}}

.inspector-field {{
  background-color: {tokens["control_bg"]};
  border: 1px solid {tokens["control_border"]};
  border-radius: 14px;
  padding: 10px 14px;
}}

.inspector-label {{
  font-size: 10px;
  font-weight: 800;
  letter-spacing: 0.1em;
  color: {tokens["section_fg"]};
}}

.inspector-value {{
  font-family: "JetBrainsMono Nerd Font", "Adwaita Mono", monospace;
  font-size: 11.5px;
  color: {tokens["text_soft"]};
}}

/* Ultra-slim macOS Scrollbar */
scrolledwindow scrollbar slider {{
  background-color: {tokens["scroll_thumb"]};
  border-radius: 9999px;
  min-width: 6px;
  min-height: 28px;
  margin: 4px 2px;
  border: none;
}}

scrolledwindow scrollbar slider:hover {{
  background-color: {tokens["scroll_thumb_hover"]};
}}

scrolledwindow scrollbar trough {{
  background: transparent;
  border: none;
}}

{_category_pill_rules(is_dark)}
"""
