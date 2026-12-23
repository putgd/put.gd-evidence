"""Auto-scroll on GNOME while only Mutter's input thread, which moves the pointer, gets too little processor time (#3338).

A recipe for put.gd's surface driver. Copy it to tools/lab/surface_driver/recipes/ and run slow_pointer_thread.busy with
tools/lab/map_suite/suite.py, only in a throwaway GNOME on Wayland guest with two processors. It passes when no capture pauses by itself.
"""
import json

from tools.lab.surface_driver.api import recipe


HOG = """import sys, time, os
open(sys.argv[1], 'a').write('%d\\n' % os.getpid())
while True: pass
"""


@recipe('scrollbar.cancel', needs=('scroll',), timeout=900)
def busy(ctx):
    """#3338: auto-scroll while Mutter's input thread alone waits long for its turn, and nobody touches the mouse. The thread has the lowest
    priority and one processor, which it shares with busy loops of priority NICE; LOOPS more share the other processor with the desktop."""
    import time
    s = ctx.fixture('scroll')
    s.open(rows=320)
    bus = 'export XDG_RUNTIME_DIR=/run/user/$(id -u) DBUS_SESSION_BUS_ADDRESS=unix:path=/run/user/$(id -u)/bus; '
    def sh(script, what):
        reply = ctx.shell(script)
        ctx.expect(reply['returncode'] == 0, what + (': ' + (reply.get('stderr') or '')[-200:].replace('/', '|') if reply['returncode'] else ''))
        return reply['stdout']
    sh("cat > /tmp/fourbugs-hog.py <<'EOF'\n" + HOG + "EOF", 'the load is ready')
    shell = sh('pgrep -o -x gnome-shell', 'the Shell').strip()
    group = '/sys/fs/cgroup' + sh('cut -d: -f3 /proc/%s/cgroup' % shell, 'its group').strip()
    thread = sh('for t in /proc/%s/task/*; do case "$(cat $t/comm)" in "Mutter Input"*) basename $t;; esac; done' % shell, 'its input thread').split()[0]
    sh('taskset -cp 1 %s && renice -n 19 -p %s' % (thread, thread), 'the input thread stays on one processor')
    waited = lambda: [int(v) for v in sh('cat /proc/%s/task/%s/schedstat' % (shell, thread), 'how long it waited').split()]
    def free():
        sh('test ! -s /tmp/fourbugs-hog.pids || kill $(cat /tmp/fourbugs-hog.pids); rm -f /tmp/fourbugs-hog.pids', 'the load is gone')
    def load(nice, loops):
        for n, (cpu, level) in enumerate([(1, nice)] * (nice is not None) + [(0, 0)] * loops):
            sh(bus + "systemd-run --user --quiet --collect --unit=fourbugs-hog-%d-$(date +%%s%%N) sh -c 'echo $$$$ > %s/cgroup.procs && exec taskset -c %d nice -n %d python3 /tmp/fourbugs-hog.py /tmp/fourbugs-hog.pids'" % (n, group, cpu, level), 'the load starts')
    outcomes, nice = [], 6
    try:
        for loops in (0, 0, 1, 2, 2, 3, 2, 1, 2, 3):
            s.again(0)
            view, since, before, level = s.begin('putgd'), time.monotonic(), waited(), nice if outcomes else None
            load(level, loops)
            while time.monotonic() - since < 35 and view['state'] == 'capturing' and view.get('activity') != 'paused':
                time.sleep(.5)
                view = s.look()
            after = waited()
            hogs = sh('cat /tmp/fourbugs-hog.pids 2>/dev/null | wc -l', 'how many loops ran').strip()
            free()
            wait = round((after[1] - before[1]) / 1e6 / max(1, after[2] - before[2]), 1)
            outcomes.append({'nice': level, 'loops': loops, 'ran': hogs, 'activity': view.get('activity'), 'state': view['state'], 'pausedBy': view.get('pausedBy'), 'end': view.get('endReason'),
                             'height': view.get('height'), 'steps': view.get('steps'), 'seconds': round(time.monotonic() - since, 1), 'threadWaitedMsEachTime': wait})
            if level is not None:       # aim for a wait between the 40 ms the pointer stays on the page and twice that
                nice = max(0, nice - 3) if wait < 25 else min(19, nice + 2) if wait > 90 else nice
            if s.look()['state'] == 'capturing':
                ctx.call('scroll.cancel', {'id': s.id})
                s.until(lambda v: v['state'] in ('done', 'failed', 'cancelled'), 20, 'it ends')
            time.sleep(1)
    finally:
        free()
        sh('taskset -cp 0,1 ' + thread, 'the input thread may use both processors again')
        print('TRIES ' + json.dumps(outcomes), flush=True)
        (ctx.out / 'tries.json').write_text(json.dumps(outcomes, indent=1))
        (ctx.out / 'scroll.log').write_text('\n'.join(s.lines('scroll')))
    paused = [o for o in outcomes if o['pausedBy'] == 'pointer' or o['activity'] == 'paused']
    ctx.expect(not paused, 'no capture paused by itself: %d of %d did' % (len(paused), len(outcomes)))
