# Nexvar Launcher

GTK 4 + Libadwaita desktop application launcher with a dedicated **Security Tools** category for browsing BlackArch and Arch packages.
![Uploading 20261230134414.png…]()


## Features

- Browse, search, favorite, and launch installed desktop applications.
- The **Favorites** view includes pinned desktop apps and Security Tools; pin changes persist and update the sidebar count.
- Configure grid/list view, theme, UI scale, splash screen, and language.
- Choose English (the default) or Bahasa Indonesia in **Settings → Language**; restart the launcher to apply a language change.
- Open **Security Tools** to browse the local BlackArch package catalog, with its nine category groups and sub-tabs.
- Curated tool metadata is stored as plain-text JSON in [`data/security_tools.json`](data/security_tools.json): package name, description, upstream URL, category, executable hint, and a declarative pacman install command.
- BlackArch tool cards use category-adaptive accent colors and include a static catalog preview, icon or monogram, version, description, pin, Help, Run/Install, and overflow actions.
- The compact Security Tools grid fits up to four cards per row at the default window size and reflows for narrower windows; list view remains available.
- Card previews are not terminals. Run launches installed GUI tools directly or opens CLI tools in an external terminal without extra arguments; CLI output stays visible after exit. Packages without one launchable executable show **Unavailable**. The launcher does not embed a terminal.
- Filter BlackArch tools by category and search query. The catalog renders in small batches to keep the existing UI responsive.
- Install actions keep the existing confirmation and external terminal handoff for the package manager.
- Preferences from earlier launcher versions are still read for compatibility; new preference writes use `nexvar-launcher`.

## Security and third-party tools

Nexvar Launcher is a GUI wrapper for discovering and managing security-research tools, with CLI tools opened in an external terminal. It does not implement scanning or exploitation itself and does not include or distribute tool binaries, exploit payloads, or third-party scripts. The curated catalog contains text metadata only; live BlackArch package details may also be read from the local pacman sync database.

Use the launcher and any third-party tool only for lawful research or systems you own or are explicitly authorized to assess. Users are responsible for reviewing install commands and complying with applicable laws and each third-party tool's license. Upstream projects are independent of Nexvar Launcher; their names and links are provided for identification. This project makes no guarantee about GitHub or antivirus classification.

## License

Nexvar Launcher source code is licensed under the [MIT License](LICENSE). Third-party tools and their metadata remain subject to their respective licenses and terms.

## Run

GTK 4, Libadwaita, and PyGObject are required:

```bash
python3 app.py
```

## Install on Linux

The installer registers Nexvar Launcher in the current user's application menu; it does not need root privileges and does not install security tools.

On Arch Linux or BlackArch:

```bash
sudo pacman -S --needed python gtk4 libadwaita python-gobject
./install.sh
```

On Debian or Ubuntu:

```bash
sudo apt install python3 python3-gi gir1.2-gtk-4.0 gir1.2-adw-1
./install.sh
```

The launcher is installed under `~/.local/share/nexvar-launcher`, with a menu entry and icon under the XDG user data directory. To remove a default-path installation, delete `~/.local/share/nexvar-launcher`, `~/.local/share/applications/nexvar-launcher.desktop`, `~/.local/share/icons/hicolor/scalable/apps/nexvar-launcher.svg`, `~/.local/share/doc/nexvar-launcher`, and `~/.local/bin/nexvar-launcher`. This leaves user preferences under `~/.config/nexvar-launcher` intact.

## Tests

```bash
python3 -m unittest discover -s tests -v
```
