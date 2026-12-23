# fresh.sh : after the queue is empty: plain, critical and put.gd banners, no uinput device anywhere
export DBUS_SESSION_BUS_ADDRESS=unix:path=/run/user/1000/bus DISPLAY=:0
ev(){ gdbus call --session --dest org.Cinnamon --object-path /org/Cinnamon --method org.Cinnamon.Eval "$1"; }
q='let t=Main.messageTray; let n=t._notification; JSON.stringify([t._notificationState,t._notificationQueue.length,n?n.title:null,n?n.urgency:null,n?n.actor.hover:null])'
s(){ echo "$(date -u +%T) $1: $(ev "$q")"; }
cd ~/work/rt101/banner; xinput list --name-only | tr '\n' ';'; echo; xdotool mousemove 900 700
for i in $(seq 100); do case "$(ev "$q")" in *'[0,0,'*) break;; esac; sleep 2; done; s "queue empty"
notify-send -u normal "rt101 plain" "made-up text"; sleep 1.2; s "plain shown"; import -window root plain-shown.png; sleep 6; s "plain after 7 s"; import -window root plain-gone.png
notify-send -u critical -t 10000 "rt101 critical" "made-up text"; sleep 1.2; s "critical shown"; sleep 14; s "critical after 15 s, asked for 10 s"
notify-send -u normal "rt101 behind" "made-up text"; sleep 2; s "a plain one sent behind it"; import -window root critical-blocks.png
xdotool mousemove 1600 50; sleep .6; s "pointer over"; xdotool click 1; sleep 1.2; s "after one click"; xdotool mousemove 900 700; sleep 7; s "end"
