#!/bin/sh
set -eu

script_dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
data_home=${XDG_DATA_HOME:-"$HOME/.local/share"}
bin_dir=${HOME}/.local/bin

case "$data_home" in
    /*) ;;
    *)
        printf '%s\n' "XDG_DATA_HOME must be an absolute path." >&2
        exit 1
        ;;
esac

app_dir=$data_home/nexvar-launcher
applications_dir=$data_home/applications
icons_dir=$data_home/icons/hicolor/scalable/apps
docs_dir=$data_home/doc/nexvar-launcher
launcher=$bin_dir/nexvar-launcher

mkdir -p "$app_dir/data" "$applications_dir" "$icons_dir" "$docs_dir" "$bin_dir"
for source_file in app.py blackarch.py ui_gtk.py ui_i18n.py ui_style.py; do
    cp "$script_dir/$source_file" "$app_dir/$source_file"
done
cp "$script_dir/data/security_tools.json" "$app_dir/data/security_tools.json"
cp "$script_dir/assets/nexvar-launcher.svg" "$icons_dir/nexvar-launcher.svg"
cp "$script_dir/README.md" "$docs_dir/README.md"
cp "$script_dir/LICENSE" "$docs_dir/LICENSE"

cat > "$launcher" <<'LAUNCHER'
#!/bin/sh
set -eu
data_home=${XDG_DATA_HOME:-"$HOME/.local/share"}
exec python3 "$data_home/nexvar-launcher/app.py" "$@"
LAUNCHER
chmod 755 "$launcher"

desktop_exec=$(python3 -c '
import sys
path = sys.argv[1]
path = path.replace("\\", "\\\\").replace("\"", "\\\"").replace("%", "%%")
print("\"" + path + "\"")
' "$launcher")
cat > "$applications_dir/nexvar-launcher.desktop" <<DESKTOP
[Desktop Entry]
Type=Application
Name=Nexvar Launcher
Comment=Desktop launcher for applications and security research tools
Exec=$desktop_exec
Icon=nexvar-launcher
Terminal=false
Categories=Utility;System;
Keywords=Launcher;Security;BlackArch;
StartupNotify=true
DESKTOP

printf 'Nexvar Launcher installed.\n'
printf 'Open it from your application menu or run: %s\n' "$launcher"
printf 'If it does not appear in the menu immediately, log out and back in.\n'
