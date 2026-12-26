#!/bin/bash
export XDG_CURRENT_DESKTOP=niri XDG_SESSION_DESKTOP=niri
cd "$HOME/Documents/novel"
shot() { niri msg action "$1" --path "/out/$2.png" "${@:3}"; for _ in $(seq 200); do [ -s /out/$2.png ] && tail -c 12 /out/$2.png | grep -aq IEND && return; sleep .2; done; echo "timeout $2"; }
count() { niri msg windows | grep -c "Window ID"; }
open() { local n; n=$(($(count)+1)); "$@" & for _ in $(seq 100); do [ "$(count)" -ge $n ] && break; sleep .2; done; sleep 2; echo "$n $(date +%T)" >> /out/steps; }
K="kitty --config /usr/share/beonux/kitty/kitty.conf -d $HOME/Documents/novel"
dms run >/out/dms.log 2>&1 &
sleep 16; wtype -k Escape; sleep 1
open $K -e fish -C 'bat --style=plain --paging=never --language=md --theme=ansi outline.md'
open $K -e yazi "$HOME/Documents/novel/research/station.md"
open $K -e nvim -n -u /cap/init.vim chapter-one.md
open dms ipc call settings openWith theme
open $K -e fish -C 'eza --tree --icons=always; wc -w chapter-one.md'
sleep 3; niri msg windows > /out/windows.txt
niri msg action focus-column 3; niri msg action center-column; sleep 7
env > /out/env
shot screenshot-screen row-a --show-pointer false
echo done > /out/done; sleep infinity
