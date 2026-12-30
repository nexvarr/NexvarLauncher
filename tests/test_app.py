import tempfile
import unittest
import io
import tarfile
from pathlib import Path
from unittest.mock import patch

from app import (
    DesktopApp,
    Preferences,
    clamp_ui_scale,
    command_for_app,
    discover_apps,
    filter_and_sort_apps,
    load_preferences,
    preferences_path,
    save_preferences,
)
from blackarch import (
    SECURITY_CATALOG,
    SECURITY_TOOL_SECTIONS,
    SecurityTool,
    _resolve_executable,
    filter_favorite_security_tools,
    filter_security_tools,
    install_command_for_tool,
    launch_command_for_tool,
    load_blackarch_tools,
    load_security_catalog,
    security_tool_favorite_key,
    security_group_filter,
)
from ui_i18n import translate


class DiscoverAppsTests(unittest.TestCase):
    def test_discovers_launchers_and_user_hidden_entry_masks_system_entry(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            base = Path(temporary_directory)
            user_root = base / "user"
            system_root = base / "system"
            (user_root / "utilities").mkdir(parents=True)
            (system_root / "utilities").mkdir(parents=True)
            (user_root / "utilities" / "hidden.desktop").write_text(
                "[Desktop Entry]\nType=Application\nHidden=true\n",
                encoding="utf-8",
            )
            (system_root / "utilities" / "hidden.desktop").write_text(
                "[Desktop Entry]\nType=Application\nName=Masked App\nExec=masked-app\n",
                encoding="utf-8",
            )
            (system_root / "editor.desktop").write_text(
                "[Desktop Entry]\n"
                "Type=Application\n"
                "Name=Code Editor\n"
                "Exec=editor %U\n"
                "Categories=Development;Utility;\n"
                "Comment=Edit files\n",
                encoding="utf-8",
            )
            (system_root / "private.desktop").write_text(
                "[Desktop Entry]\nType=Application\nName=Private\nExec=private\nNoDisplay=true\n",
                encoding="utf-8",
            )

            apps = discover_apps([user_root, system_root])

        self.assertEqual([app.name for app in apps], ["Code Editor"])
        self.assertEqual(apps[0].desktop_id, "editor.desktop")
        self.assertEqual(apps[0].category, "DEV")


class CommandForAppTests(unittest.TestCase):
    def test_expands_desktop_entry_fields_without_a_shell(self):
        app = DesktopApp(
            desktop_id="viewer.desktop",
            name="Image Viewer",
            command='viewer --title "%c" %U %i --desktop-file "%k"',
            icon="viewer-icon",
            categories=(),
            comment="",
            terminal=False,
            desktop_file="/usr/share/applications/viewer.desktop",
        )

        self.assertEqual(
            command_for_app(app),
            [
                "viewer",
                "--title",
                "Image Viewer",
                "--icon",
                "viewer-icon",
                "--desktop-file",
                "/usr/share/applications/viewer.desktop",
            ],
        )

    def test_rejects_an_empty_launch_command(self):
        app = DesktopApp("empty.desktop", "Empty", "%U", "", (), "", False)

        with self.assertRaises(ValueError):
            command_for_app(app)


class FilterAndPreferencesTests(unittest.TestCase):
    def test_filters_and_sorts_by_recent_and_favorites(self):
        apps = [
            DesktopApp("a.desktop", "Alpha", "alpha", "", ("Utility",), "First", False),
            DesktopApp("b.desktop", "Beta", "beta", "", ("Network",), "Browser", False),
            DesktopApp("c.desktop", "Gamma", "gamma", "", ("Development",), "IDE", False),
        ]

        favs = filter_and_sort_apps(apps, category="FAVORITES", favorites={"b.desktop"})
        self.assertEqual([app.name for app in favs], ["Beta"])

        recents = filter_and_sort_apps(apps, category="RECENT", recent=["c.desktop", "a.desktop"])
        self.assertEqual([app.name for app in recents], ["Gamma", "Alpha"])

        searched = filter_and_sort_apps(apps, query="browser")
        self.assertEqual([app.name for app in searched], ["Beta"])

        desc = filter_and_sort_apps(apps, sort_mode="name_desc")
        self.assertEqual([app.name for app in desc], ["Gamma", "Beta", "Alpha"])

    def test_round_trips_preferences_json(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            path = Path(temporary_directory) / "prefs.json"
            original = Preferences(
                favorites={"b.desktop", "security:nmap", "a.desktop"},
                recent=["b.desktop"],
                theme="dark",
                ui_style="apple",
                view_mode="list",
                sort_mode="recent",
                ui_scale=1.15,
                show_splash=False,
                language="id",
            )
            self.assertIsNone(save_preferences(original, path))
            loaded, warning = load_preferences(path)

        self.assertIsNone(warning)
        self.assertEqual(loaded.favorites, {"a.desktop", "b.desktop", "security:nmap"})
        self.assertEqual(loaded.recent, ["b.desktop"])
        self.assertEqual(loaded.theme, "dark")
        self.assertEqual(loaded.ui_style, "apple")
        self.assertEqual(loaded.view_mode, "list")
        self.assertEqual(loaded.sort_mode, "recent")
        self.assertAlmostEqual(loaded.ui_scale, 1.15)
        self.assertFalse(loaded.show_splash)
        self.assertEqual(loaded.language, "id")

    def test_defaults_ui_style_to_minimal(self):
        self.assertEqual(Preferences().ui_style, "minimal")

    def test_reads_legacy_hak5_preferences_after_brand_rename(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            config_home = Path(temporary_directory)
            legacy_path = config_home / "hak5-launcher" / "preferences.json"
            legacy_path.parent.mkdir(parents=True)
            legacy_path.write_text('{"theme": "dark", "language": "id"}', encoding="utf-8")

            with patch.dict("os.environ", {"XDG_CONFIG_HOME": str(config_home)}):
                loaded, warning = load_preferences()
                new_path = preferences_path()
                self.assertEqual(
                    new_path,
                    config_home / "nexvar-launcher" / "preferences.json",
                )
                self.assertIsNone(save_preferences(loaded))
                self.assertTrue(new_path.is_file())

        self.assertIsNone(warning)
        self.assertEqual(loaded.theme, "dark")
        self.assertEqual(loaded.language, "id")

    def test_defaults_language_to_english_and_rejects_unknown_languages(self):
        self.assertEqual(Preferences().language, "en")
        self.assertEqual(Preferences(language="fr").to_dict()["language"], "en")

        with tempfile.TemporaryDirectory() as temporary_directory:
            path = Path(temporary_directory) / "prefs.json"
            path.write_text('{"language": "fr"}', encoding="utf-8")
            loaded, warning = load_preferences(path)

        self.assertIsNone(warning)
        self.assertEqual(loaded.language, "en")

    def test_translates_indonesian_and_falls_back_to_english(self):
        self.assertEqual(translate("Settings", "id"), "Pengaturan")
        self.assertEqual(translate("Settings", "en"), "Settings")

    def test_clamps_and_rounds_ui_scale(self):
        self.assertAlmostEqual(clamp_ui_scale(0.5), 0.75)
        self.assertAlmostEqual(clamp_ui_scale(2.2), 1.50)
        self.assertAlmostEqual(clamp_ui_scale(1.13), 1.15)
        self.assertAlmostEqual(clamp_ui_scale("invalid"), 1.0)
        self.assertAlmostEqual(clamp_ui_scale(float("nan")), 1.0)

    def test_app_initials_handles_single_and_multi_word_names(self):
        self.assertEqual(DesktopApp("1", "Firefox", "ff", "", (), "", False).initials, "FI")
        self.assertEqual(DesktopApp("2", "Code Editor", "ce", "", (), "", False).initials, "CE")


class BlackArchCatalogTests(unittest.TestCase):
    def test_loads_text_catalog_metadata_and_uses_install_command(self):
        self.assertTrue(SECURITY_CATALOG.arch_tools)
        self.assertTrue(
            all(tool.install_command[0] == "sudo" for tool in SECURITY_CATALOG.arch_tools)
        )
        with patch("blackarch.shutil.which", return_value=None):
            tools, _database_available = load_blackarch_tools(
                Path("/missing/blackarch.db"),
                installed_map={},
            )

        nmap = next(tool for tool in tools if tool.name == "nmap")
        self.assertEqual(
            install_command_for_tool(nmap),
            "sudo pacman -S --needed nmap",
        )
        self.assertIn("github.com", nmap.url)

    def test_rejects_non_pacman_commands_in_text_catalog(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            path = Path(temporary_directory) / "security_tools.json"
            path.write_text(
                '{"schema_version": 1, "arch_tools": [{"name": "sample",'
                '"groups": [], "description": "", "url": "https://example.org",'
                '"install_command": ["sh", "-c", "echo unsafe"]}],'
                '"known_gui_tools": {}, "known_binaries": {}, "non_tool_packages": []}',
                encoding="utf-8",
            )

            with self.assertRaises(ValueError):
                load_security_catalog(path)

    def test_loads_blackarch_database_and_marks_installed_tools(self):
        desc = (
            "%NAME%\nblackarch-example\n\n"
            "%VERSION%\n1.2-1\n\n"
            "%DESC%\nExample security catalog entry\n\n"
            "%URL%\nhttps://example.org/tool\n\n"
            "%GROUPS%\nblackarch-scanner\nblackarch-recon\n\n"
        ).encode()

        with tempfile.TemporaryDirectory() as temporary_directory:
            db_path = Path(temporary_directory) / "blackarch.db"
            with tarfile.open(db_path, "w") as archive:
                member = tarfile.TarInfo("blackarch-example-1.2-1/desc")
                member.size = len(desc)
                archive.addfile(member, io.BytesIO(desc))

            tools, db_available = load_blackarch_tools(
                db_path,
                installed_map={"blackarch-example": "1.2-1"},
            )

        tool = next(item for item in tools if item.name == "blackarch-example")
        self.assertTrue(db_available)
        self.assertTrue(tool.installed)
        self.assertEqual(tool.groups, ("blackarch-recon", "blackarch-scanner"))
        self.assertEqual(tool.description, "Example security catalog entry")

    def test_filters_security_tools_by_name_description_and_blackarch_group(self):
        tools = [
            SecurityTool(
                "example-scan",
                "1",
                "Inspect authorized networks",
                ("blackarch-scanner",),
            ),
            SecurityTool(
                "example-audit",
                "1",
                "Review local configuration",
                ("blackarch-code-audit",),
            ),
        ]

        self.assertEqual(
            [tool.name for tool in filter_security_tools(tools, query="scanner")],
            ["example-scan"],
        )
        self.assertEqual(
            [
                tool.name
                for tool in filter_security_tools(tools, query="code audit")
            ],
            ["example-audit"],
        )

    def test_filters_security_favorites_and_searches_them(self):
        tools = [
            SecurityTool("nmap", "1", "Network scanner", ("blackarch-scanner",)),
            SecurityTool("sqlmap", "1", "Database auditing", ("blackarch-webapp",)),
        ]
        favorites = {security_tool_favorite_key(tools[0])}

        self.assertEqual(
            [tool.name for tool in filter_favorite_security_tools(tools, favorites)],
            ["nmap"],
        )
        self.assertEqual(
            filter_favorite_security_tools(tools, favorites, query="database"),
            [],
        )

    def test_builds_install_command_for_blackarch_and_arch_catalog_entries(self):
        blackarch_tool = SecurityTool("example-tool", "", "", ())
        arch_tool = SecurityTool("nmap", "", "", (), source="arch")

        self.assertEqual(
            install_command_for_tool(blackarch_tool),
            "sudo pacman -S --needed blackarch/example-tool",
        )
        self.assertEqual(install_command_for_tool(arch_tool), "sudo pacman -S --needed nmap")

    def test_builds_direct_gui_launch_command(self):
        tool = SecurityTool("ghidra", "1", "", (), executable="/usr/bin/ghidra", gui=True)

        self.assertEqual(launch_command_for_tool(tool), ["/usr/bin/ghidra"])

    def test_builds_cli_launch_command_without_shell_or_extra_arguments(self):
        tool = SecurityTool("nmap", "1", "", (), executable="/usr/bin/nmap")

        with patch(
            "blackarch.shutil.which",
            side_effect=lambda name: "/usr/bin/kitty" if name == "kitty" else None,
        ):
            command = launch_command_for_tool(tool)

        self.assertEqual(command, ["/usr/bin/kitty", "--hold", "-e", "/usr/bin/nmap"])

    def test_terminal_command_keeps_cli_output_visible_after_exit(self):
        tool = SecurityTool("nmap", "1", "", (), executable="/usr/bin/nmap")
        terminal_args = {
            "alacritty": ["--hold", "-e"],
            "ghostty": ["-o", "wait-after-command=true", "-e"],
            "foot": ["--hold", "-e"],
            "xterm": ["-hold", "-e"],
        }

        for selected, arguments in terminal_args.items():
            with self.subTest(terminal=selected):
                with patch(
                    "blackarch.shutil.which",
                    side_effect=lambda name, terminal=selected: (
                        f"/usr/bin/{terminal}" if name == terminal else None
                    ),
                ):
                    command = launch_command_for_tool(tool)

                self.assertEqual(command, [f"/usr/bin/{selected}", *arguments, tool.executable])

    def test_cli_launch_requires_terminal_and_tool_executable(self):
        with self.assertRaises(ValueError):
            launch_command_for_tool(SecurityTool("missing", "1", "", ()))

        tool = SecurityTool("nmap", "1", "", (), executable="/usr/bin/nmap")
        with patch("blackarch.shutil.which", return_value=None):
            with self.assertRaises(FileNotFoundError):
                launch_command_for_tool(tool)

    def test_resolves_ligolo_ng_package_to_its_installed_proxy_binary(self):
        with patch(
            "blackarch.shutil.which",
            side_effect=lambda name: (
                "/usr/bin/ligolo-ng-proxy" if name == "ligolo-ng-proxy" else None
            ),
        ):
            executable = _resolve_executable("ligolo-ng")

        self.assertEqual(executable, "ligolo-ng-proxy")
        tool = SecurityTool("ligolo-ng", "1", "", (), installed=True, executable=executable)
        self.assertEqual(launch_command_for_tool(tool)[-1], "ligolo-ng-proxy")

    def test_does_not_mark_impacket_collection_as_a_single_runnable_binary(self):
        with patch("blackarch.shutil.which", return_value=None):
            tools, _database_available = load_blackarch_tools(
                Path("/missing/blackarch.db"),
                installed_map={"impacket": "1"},
            )

        tool = next(item for item in tools if item.name == "impacket")
        self.assertTrue(tool.installed)
        self.assertFalse(tool.executable)

    def test_section_and_subtab_filters_select_expected_blackarch_groups(self):
        self.assertEqual(len(SECURITY_TOOL_SECTIONS), 9)
        self.assertEqual(
            security_group_filter("recon-intelligence"),
            {
                "blackarch-recon",
                "blackarch-scanner",
                "blackarch-fingerprint",
            },
        )
        self.assertEqual(
            security_group_filter("reverse-malware", "packer-unpacker"),
            {"blackarch-packer", "blackarch-unpacker"},
        )

        tools = [
            SecurityTool("scan", "", "", ("blackarch-scanner",)),
            SecurityTool("unpack", "", "", ("blackarch-unpacker",)),
            SecurityTool("wireless", "", "", ("blackarch-wireless",)),
        ]
        self.assertEqual(
            [
                tool.name
                for tool in filter_security_tools(
                    tools,
                    groups=security_group_filter("recon-intelligence"),
                )
            ],
            ["scan"],
        )
        self.assertEqual(
            [
                tool.name
                for tool in filter_security_tools(
                    tools,
                    groups=security_group_filter("reverse-malware", "packer-unpacker"),
                )
            ],
            ["unpack"],
        )


if __name__ == "__main__":
    unittest.main()
