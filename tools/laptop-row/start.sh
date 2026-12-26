#!/bin/bash
set -eu
export HOME=/tmp/home XDG_RUNTIME_DIR=/tmp/runtime PATH=/capture:$PATH LD_LIBRARY_PATH=/libdux SHELL=/usr/bin/fish
export WLR_BACKENDS=headless WLR_LIBINPUT_NO_DEVICES=1 WLR_RENDERER=pixman LIBGL_ALWAYS_SOFTWARE=1 QT_QPA_PLATFORM=wayland
export DMS_SHELL_DIR=/shell DMS_DISABLE_HOT_RELOAD=1 DMS_DISABLE_MATUGEN=1 DMS_DISABLE_POLKIT=1
mkdir -p "$HOME"/{.config/{dms,niri,fish/functions},.local/state/dms,.local/share/applications,Documents} "$XDG_RUNTIME_DIR"
chmod 700 "$XDG_RUNTIME_DIR"
cp /dms/settings.json "$HOME/.config/dms/"; cp /dms/session.json "$HOME/.local/state/dms/"
cp -r /cap/novel "$HOME/Documents/"
echo 'set -g fish_greeting' > "$HOME/.config/fish/config.fish"
printf 'function fish_prompt\n set_color 9CA2FF; printf "~/Documents/novel "; set_color F1F0F8; printf "> "; end\n' > "$HOME/.config/fish/functions/fish_prompt.fish"
for pair in 'yazi Files' 'kitty Terminal' 'com.google.Chrome Browser' 'beonux-ctl Settings'; do
 read -r id name <<<"$pair"; icon=$id; [[ $id == com.google.Chrome ]] && icon=web-browser
 printf '[Desktop Entry]\nType=Application\nName=%s\nIcon=%s\nExec=/bin/true\n' "$name" "$icon" >"$HOME/.local/share/applications/$id.desktop"
done
printf 'output HEADLESS-1 mode 5120x2880\nseat seat0 hide_cursor 1\ndefault_border none\nfocus_follows_mouse no\n' >/tmp/sway.conf
cp /usr/bin/sway /tmp/sway; /tmp/sway -c /tmp/sway.conf >/out/sway.log 2>&1 &
sleep 2
export WAYLAND_DISPLAY=$(basename "$(find /tmp/runtime -name 'wayland-*' -type s|head -1)")
cp /cap/niri.kdl "$HOME/.config/niri/config.kdl"
export BEONUX_VERSION=0.0.1 NIRI_CONFIG=$HOME/.config/niri/config.kdl
touch "$HOME/.config/dms/.changelog-"{2.3,0.0,2.2}
niri -c "$NIRI_CONFIG" -- bash /cap/inside.sh >/out/niri.log 2>&1
