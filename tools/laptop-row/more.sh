shot() { rm -f /out/$2.png; niri msg action "$1" --path "/out/$2.png" "${@:3}"; for _ in $(seq 200); do [ -s /out/$2.png ] && tail -c 12 /out/$2.png | grep -aq IEND && return; sleep .2; done; echo "timeout $2"; }
wins() { for i in 1 2 4 5 3; do niri msg action focus-column $i; sleep 1; shot screenshot-window $1$i; done; niri msg action center-column; sleep 7; shot screenshot-screen $1screen --show-pointer false; }
wins d
dms ipc call theme light; sleep 5
wins l
