export DBUS_SESSION_BUS_ADDRESS=unix:path=/run/user/1000/bus DISPLAY=:0
ev(){ gdbus call --session --dest org.Cinnamon --object-path /org/Cinnamon --method org.Cinnamon.Eval "$1"; }
q='let t=Main.messageTray; let n=t._notification; JSON.stringify([t._notificationState,t._notificationQueue.length,n?n.title:null,n?n.actor.hover:null])'
s(){ echo "$(date -u +%T) $1: $(ev "$q")"; }
glide(){ for i in $(seq 0 10); do xdotool mousemove $(( $1+($3-$1)*i/10 )) $(( $2+($4-$2)*i/10 )); sleep .03; done; sleep .4; }
idle(){ for i in 1 2 3 4 5 6 7 8; do case "$(ev "$q")" in *'[0,0,'*) s "idle"; return;; esac; glide 1300 300 1600 52; xdotool click 1; sleep .8; glide 1600 52 900 700; s "clear, click $i"; done; sleep 9; s "idle?"; }
cd ~/work/rt101/banner; s start; idle
for k in 1 2; do
echo "-- two ordinary ones, the first clicked ($k)"; notify-send "rt101 A" a; notify-send "rt101 B" b; sleep 1.5; glide 1300 300 1600 52; xdotool click 1; sleep 1.2; glide 1600 52 900 700; s "clicked A, mouse away"; sleep 9; s "9 s later"; idle; done
echo "-- one critical, clicked, nothing waiting"; notify-send -u critical "rt101 C" c; sleep 1.5; glide 1300 300 1600 52; xdotool click 1; sleep 1.2; glide 1600 52 900 700; s "clicked C"; notify-send "rt101 D" d; sleep 9; s "D sent, 9 s later"; idle
