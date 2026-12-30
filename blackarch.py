"""Local BlackArch Linux repository parser and installed security tool index."""

from __future__ import annotations

import json
import re
import shlex
import shutil
import subprocess
import tarfile
from dataclasses import dataclass
from pathlib import Path
from typing import TypeGuard


BLACKARCH_DB_PATH = Path("/var/lib/pacman/sync/blackarch.db")
SECURITY_CATALOG_PATH = Path(__file__).with_name("data") / "security_tools.json"


@dataclass(frozen=True)
class CatalogTool:
    name: str
    binary: str
    gui: bool
    icon: str
    groups: tuple[str, ...]
    description: str
    url: str
    install_command: tuple[str, ...]


@dataclass(frozen=True)
class SecurityCatalog:
    arch_tools: tuple[CatalogTool, ...]
    known_gui_tools: dict[str, str]
    known_binaries: dict[str, str]
    non_tool_packages: frozenset[str]


def _is_json_object(value: object) -> TypeGuard[dict[str, object]]:
    return isinstance(value, dict)


def _is_json_list(value: object) -> TypeGuard[list[object]]:
    return isinstance(value, list)


def _string_tuple(value: object, field_name: str) -> tuple[str, ...]:
    if not _is_json_list(value):
        raise ValueError(f"Security catalog field {field_name!r} must be a string list.")
    items: list[str] = []
    for item in value:
        if not isinstance(item, str):
            raise ValueError(f"Security catalog field {field_name!r} must be a string list.")
        items.append(item)
    return tuple(items)


def _string_mapping(value: object, field_name: str) -> dict[str, str]:
    if not _is_json_object(value):
        raise ValueError(f"Security catalog field {field_name!r} must map strings to strings.")
    result: dict[str, str] = {}
    for key, item in value.items():
        if not isinstance(item, str):
            raise ValueError(f"Security catalog field {field_name!r} must map strings to strings.")
        result[key] = item
    return result


def load_security_catalog(path: Path = SECURITY_CATALOG_PATH) -> SecurityCatalog:
    """Load and validate text-only security-tool metadata from JSON."""
    try:
        raw: object = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        raise RuntimeError(f"Unable to load security catalog {path}: {error}") from error
    if not _is_json_object(raw) or raw.get("schema_version") != 1:
        raise ValueError(f"Unsupported or invalid security catalog schema in {path}.")

    raw_entries = raw.get("arch_tools")
    if not _is_json_list(raw_entries):
        raise ValueError("Security catalog field 'arch_tools' must be a list.")

    entries: list[CatalogTool] = []
    seen_names: set[str] = set()
    package_pattern = re.compile(r"[A-Za-z0-9][A-Za-z0-9@._+-]*")
    for index, item in enumerate(raw_entries):
        context = f"arch_tools[{index}]"
        if not _is_json_object(item):
            raise ValueError(f"Security catalog entry {context} must be an object.")
        name = item.get("name")
        binary = item.get("binary", name)
        gui = item.get("gui", False)
        icon = item.get("icon", "")
        groups = _string_tuple(item.get("groups"), f"{context}.groups")
        description = item.get("description")
        url = item.get("url")
        command = _string_tuple(item.get("install_command"), f"{context}.install_command")
        if (
            not isinstance(name, str)
            or not name
            or not isinstance(binary, str)
            or not isinstance(gui, bool)
            or not isinstance(icon, str)
            or not isinstance(description, str)
            or not isinstance(url, str)
        ):
            raise ValueError(f"Security catalog entry {context} has invalid metadata fields.")
        if name in seen_names:
            raise ValueError(f"Duplicate security catalog package name: {name!r}.")
        if (
            len(command) != 5
            or command[:4] != ("sudo", "pacman", "-S", "--needed")
            or command[4] != name
            or not package_pattern.fullmatch(command[4])
        ):
            raise ValueError(
                f"Security catalog entry {context} must use a fixed pacman install command for {name!r}."
            )
        seen_names.add(name)
        entries.append(
            CatalogTool(
                name=name,
                binary=binary,
                gui=gui,
                icon=icon,
                groups=groups,
                description=description,
                url=url,
                install_command=command,
            )
        )

    raw_non_tools = _string_tuple(
        raw.get("non_tool_packages"),
        "non_tool_packages",
    )

    return SecurityCatalog(
        arch_tools=tuple(entries),
        known_gui_tools=_string_mapping(raw.get("known_gui_tools"), "known_gui_tools"),
        known_binaries=_string_mapping(raw.get("known_binaries"), "known_binaries"),
        non_tool_packages=frozenset(raw_non_tools),
    )


SECURITY_CATALOG = load_security_catalog()
KNOWN_GUI_TOOLS = SECURITY_CATALOG.known_gui_tools
KNOWN_BINARIES = SECURITY_CATALOG.known_binaries
NON_TOOL_PACKAGES = SECURITY_CATALOG.non_tool_packages


GROUP_LABELS: dict[str, str] = {
    "blackarch-webapp": "WebApp",
    "blackarch-recon": "Recon",
    "blackarch-scanner": "Scanner",
    "blackarch-exploitation": "Exploitation",
    "blackarch-cracker": "Cracker",
    "blackarch-wireless": "Wireless",
    "blackarch-forensic": "Forensic",
    "blackarch-reversing": "Reversing",
    "blackarch-sniffer": "Sniffer",
    "blackarch-networking": "Networking",
    "blackarch-crypto": "Crypto",
    "blackarch-proxy": "Proxy",
    "blackarch-fuzzer": "Fuzzer",
    "blackarch-spoof": "Spoof",
    "blackarch-dos": "DoS",
    "blackarch-voip": "VoIP",
    "blackarch-ai": "AI",
    "blackarch-defensive": "Defensive",
    "blackarch-code-audit": "Code Audit",
    "blackarch-anti-forensic": "Anti-Forensic",
    "blackarch-wordlist": "Wordlist",
}

SECURITY_TOOL_SECTIONS: tuple[
    tuple[str, str, tuple[tuple[str, str, tuple[str, ...]], ...]], ...
] = (
    (
        "recon-intelligence",
        "Recon & Intelligence",
        (
            ("recon", "Recon", ("recon",)),
            ("scanner", "Scanner", ("scanner",)),
            ("fingerprint", "Fingerprint", ("fingerprint",)),
        ),
    ),
    (
        "web-database",
        "Web & Database",
        (
            ("webapp", "WebApp", ("webapp",)),
            ("fuzzer", "Fuzzer", ("fuzzer",)),
            ("database", "Database", ("database",)),
            ("proxy", "Proxy", ("proxy",)),
        ),
    ),
    (
        "exploitation-post-ex",
        "Exploitation & Post-Ex",
        (
            ("exploitation", "Exploitation", ("exploitation",)),
            ("backdoor", "Backdoor", ("backdoor",)),
            ("social", "Social", ("social",)),
            ("dos", "DoS", ("dos",)),
        ),
    ),
    (
        "password-crypto",
        "Password & Crypto",
        (
            ("cracker", "Cracker", ("cracker",)),
            ("crypto", "Crypto", ("crypto",)),
            ("stego", "Stego", ("stego",)),
            ("keylogger", "Keylogger", ("keylogger",)),
        ),
    ),
    (
        "network-sniffing",
        "Network & Sniffing",
        (
            ("networking", "Networking", ("networking",)),
            ("sniffer", "Sniffer", ("sniffer",)),
            ("spoof", "Spoof", ("spoof",)),
            ("tunnel", "Tunnel", ("tunnel",)),
            ("voip", "VoIP", ("voip",)),
        ),
    ),
    (
        "wireless-hardware",
        "Wireless & Hardware",
        (
            ("wireless", "Wireless", ("wireless",)),
            ("bluetooth", "Bluetooth", ("bluetooth",)),
            ("nfc", "NFC", ("nfc",)),
            ("radio", "Radio", ("radio",)),
            ("hardware", "Hardware", ("hardware",)),
            ("firmware", "Firmware", ("firmware",)),
            ("automobile", "Automobile", ("automobile",)),
            ("drone", "Drone", ("drone",)),
        ),
    ),
    (
        "reverse-malware",
        "Reverse Engineering & Malware",
        (
            ("reversing", "Reversing", ("reversing",)),
            ("disassembler", "Disassembler", ("disassembler",)),
            ("decompiler", "Decompiler", ("decompiler",)),
            ("debugger", "Debugger", ("debugger",)),
            ("binary", "Binary", ("binary",)),
            ("packer-unpacker", "Packer / Unpacker", ("packer", "unpacker")),
            ("malware", "Malware", ("malware",)),
            ("code-audit", "Code Audit", ("code-audit",)),
        ),
    ),
    (
        "forensics-defense",
        "Forensics & Defense",
        (
            ("forensic", "Forensic", ("forensic",)),
            ("anti-forensic", "Anti-Forensic", ("anti-forensic",)),
            ("defensive", "Defensive", ("defensive",)),
            ("honeypot", "Honeypot", ("honeypot",)),
            ("ids", "IDS", ("ids",)),
        ),
    ),
    (
        "platform-utilities",
        "Platform & Utilities",
        (
            ("windows", "Windows", ("windows",)),
            ("mobile", "Mobile", ("mobile",)),
            ("automation", "Automation", ("automation",)),
            ("config", "Config", ("config",)),
            ("misc", "Misc", ("misc",)),
        ),
    ),
)


@dataclass(frozen=True)
class SecurityTool:
    name: str
    version: str
    description: str
    groups: tuple[str, ...]
    url: str = ""
    installed: bool = False
    executable: str = ""
    gui: bool = False
    icon: str = ""
    source: str = "blackarch"
    install_command: tuple[str, ...] = ()

    @property
    def primary_group(self) -> str:
        return self.groups[0] if self.groups else "blackarch-misc"

    @property
    def initials(self) -> str:
        parts = [p for p in self.name.replace("-", " ").replace("_", " ").split() if p]
        if not parts:
            return "BA"
        if len(parts) == 1:
            return parts[0][:2].upper()
        return f"{parts[0][0]}{parts[1][0]}".upper()


def group_label(group: str) -> str:
    if group in GROUP_LABELS:
        return GROUP_LABELS[group]
    clean = group.removeprefix("blackarch-")
    return " ".join(part.capitalize() for part in clean.split("-")) or "Misc"


def security_group_filter(section_id: str, subtab_id: str = "ALL") -> set[str] | None:
    """Return BlackArch groups selected by a section/sub-tab pair."""
    if section_id == "ALL":
        if subtab_id == "ALL":
            return None
        raise ValueError(f"Unknown security-tools section: {section_id!r}")

    section = next(
        (item for item in SECURITY_TOOL_SECTIONS if item[0] == section_id),
        None,
    )
    if section is None:
        raise ValueError(f"Unknown security-tools section: {section_id!r}")

    subtabs = section[2]
    if subtab_id == "ALL":
        selected_suffixes = {
            group
            for _tab_id, _label, groups in subtabs
            for group in groups
        }
    else:
        subtab = next((item for item in subtabs if item[0] == subtab_id), None)
        if subtab is None:
            raise ValueError(f"Unknown security-tools sub-tab: {subtab_id!r}")
        selected_suffixes = set(subtab[2])
    return {f"blackarch-{suffix}" for suffix in selected_suffixes}


def parse_pacman_desc(text: str) -> dict[str, list[str]]:
    fields: dict[str, list[str]] = {}
    key: str | None = None
    buf: list[str] = []
    for raw_line in text.splitlines():
        line = raw_line.strip()
        if line.startswith("%") and line.endswith("%") and len(line) > 2:
            if key is not None:
                fields[key] = buf
            key = line[1:-1]
            buf = []
        elif line and key is not None:
            buf.append(line)
    if key is not None:
        fields[key] = buf
    return fields


def _installed_packages() -> dict[str, str]:
    """Return {package_name: version} from pacman -Q without failing hard."""
    if not shutil.which("pacman"):
        return {}
    try:
        output = subprocess.check_output(
            ["pacman", "-Q"],
            text=True,
            stderr=subprocess.DEVNULL,
            timeout=5,
        )
    except (OSError, subprocess.SubprocessError):
        return {}
    result: dict[str, str] = {}
    for line in output.splitlines():
        parts = line.split(None, 1)
        if len(parts) == 2:
            result[parts[0]] = parts[1].strip()
    return result


def _resolve_executable(name: str, fallback_binary: str = "") -> str:
    for candidate in (fallback_binary, KNOWN_BINARIES.get(name, ""), name):
        if candidate and shutil.which(candidate):
            return candidate
    return ""


def load_blackarch_tools(
    db_path: Path = BLACKARCH_DB_PATH,
    *,
    installed_map: dict[str, str] | None = None,
) -> tuple[list[SecurityTool], bool]:
    """Load BlackArch catalog tools from the local pacman sync DB.

    Returns (tools, db_available).
    """
    installed = installed_map if installed_map is not None else _installed_packages()
    tools_by_name: dict[str, SecurityTool] = {}
    db_available = db_path.is_file()

    if db_available:
        try:
            with tarfile.open(db_path, "r:*") as archive:
                for member in archive:
                    if not member.name.endswith("/desc"):
                        continue
                    extracted = archive.extractfile(member)
                    if extracted is None:
                        continue
                    fields = parse_pacman_desc(
                        extracted.read().decode("utf-8", errors="replace")
                    )
                    name = fields.get("NAME", [""])[0]
                    if not name or name in NON_TOOL_PACKAGES:
                        continue
                    version = fields.get("VERSION", [""])[0]
                    description = " ".join(fields.get("DESC", []))
                    url = fields.get("URL", [""])[0]
                    groups = tuple(
                        sorted(
                            {g for g in fields.get("GROUPS", []) if g.startswith("blackarch-")}
                        )
                    )
                    is_installed = name in installed
                    tools_by_name[name] = SecurityTool(
                        name=name,
                        version=installed.get(name, version),
                        description=description,
                        groups=groups,
                        url=url,
                        installed=is_installed,
                        executable=_resolve_executable(name) if is_installed else "",
                        gui=name in KNOWN_GUI_TOOLS,
                        icon=KNOWN_GUI_TOOLS.get(name, ""),
                        source="blackarch",
                    )
        except (OSError, tarfile.TarError):
            db_available = False

    # Merge well-known Arch repo security tools so installed tools like nmap,
    # metasploit, hydra, sqlmap, ghidra, wireshark always appear in the list.
    for entry in SECURITY_CATALOG.arch_tools:
        name = entry.name
        if name in tools_by_name:
            continue
        is_installed = name in installed
        tools_by_name[name] = SecurityTool(
            name=name,
            version=installed.get(name, ""),
            description=entry.description,
            groups=entry.groups,
            url=entry.url,
            installed=is_installed,
            executable=_resolve_executable(name, entry.binary) if is_installed else "",
            gui=entry.gui,
            icon=entry.icon,
            source="arch",
            install_command=entry.install_command,
        )

    ordered = sorted(
        tools_by_name.values(),
        key=lambda tool: (not tool.installed, tool.name.casefold()),
    )
    return ordered, db_available


def collect_blackarch_groups(tools: list[SecurityTool]) -> list[tuple[str, int]]:
    counts: dict[str, int] = {}
    for tool in tools:
        for group in tool.groups:
            counts[group] = counts.get(group, 0) + 1
    return sorted(counts.items(), key=lambda item: (-item[1], group_label(item[0]).casefold()))


def filter_security_tools(
    tools: list[SecurityTool],
    *,
    installed_only: bool = False,
    group: str = "ALL",
    groups: set[str] | None = None,
    query: str = "",
) -> list[SecurityTool]:
    needle = query.strip().casefold()
    results: list[SecurityTool] = []
    for tool in tools:
        if installed_only and not tool.installed:
            continue
        if group != "ALL" and group not in tool.groups:
            continue
        if groups is not None and not groups.intersection(tool.groups):
            continue
        if needle:
            labels = " ".join(group_label(item) for item in tool.groups)
            searchable = (
                f"{tool.name} {tool.description} {' '.join(tool.groups)} {labels}".casefold()
            )
            if needle not in searchable:
                continue
        results.append(tool)
    return sorted(results, key=lambda tool: (not tool.installed, tool.name.casefold()))


def security_tool_favorite_key(tool: SecurityTool) -> str:
    return f"security:{tool.name}"


def filter_favorite_security_tools(
    tools: list[SecurityTool],
    favorite_keys: set[str],
    *,
    query: str = "",
) -> list[SecurityTool]:
    return [
        tool
        for tool in filter_security_tools(tools, query=query)
        if security_tool_favorite_key(tool) in favorite_keys
    ]


def install_command_for_tool(tool: SecurityTool) -> str:
    if tool.install_command:
        return shlex.join(tool.install_command)
    if tool.source == "arch":
        package = tool.name
    else:
        package = f"blackarch/{tool.name}"
    return shlex.join(("sudo", "pacman", "-S", "--needed", package))


def launch_command_for_tool(tool: SecurityTool) -> list[str]:
    if not tool.executable:
        raise ValueError(f"Executable for {tool.name!r} was not found on PATH.")
    if tool.gui:
        return [tool.executable]
    terminal_commands = (
        ("kitty", ("--hold", "-e")),
        ("alacritty", ("--hold", "-e")),
        ("ghostty", ("-o", "wait-after-command=true", "-e")),
        ("foot", ("--hold", "-e")),
        ("xterm", ("-hold", "-e")),
    )
    for terminal_name, terminal_args in terminal_commands:
        terminal = shutil.which(terminal_name)
        if terminal:
            return [terminal, *terminal_args, tool.executable]

    hold_script = (
        '"$1"\n'
        'status=$?\n'
        'printf "\\nTool exited with status %s. Press Enter to close." "$status"\n'
        "IFS= read -r _\n"
        'exit "$status"\n'
    )
    fallback_terminals = (
        ("wezterm", ("start", "--")),
        ("gnome-terminal", ("--",)),
        ("x-terminal-emulator", ("-e",)),
    )
    for terminal_name, terminal_args in fallback_terminals:
        terminal = shutil.which(terminal_name)
        if terminal:
            return [
                terminal,
                *terminal_args,
                "sh",
                "-c",
                hold_script,
                "nexvar-tool-run",
                tool.executable,
            ]
    raise FileNotFoundError("No terminal emulator found to launch CLI security tool.")
