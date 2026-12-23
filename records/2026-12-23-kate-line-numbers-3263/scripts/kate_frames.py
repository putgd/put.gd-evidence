"""Every step of a real Kate window as the screen shows it, without put.gd. Run through kate.py: exec'd in place of kate_runs.py. NOTCHES per step from the run name: f1 = one notch a step, f6 = six (as auto-scroll goes)"""
wheel = Wheel(); px, py = int(1300/sc), int(600/sc)
view.pointer(px, py); time.sleep(.3)
for _ in range(45): wheel.wheel(1); time.sleep(.02)
time.sleep(.8)
per = int(runs[0][1:]); k = 0; shot(root/"000.png"); was = None
while k < 40:
    for _ in range(per): wheel.wheel(-1); time.sleep(.05)
    time.sleep(.45); k += 1; a = shot(root/f"{k:03d}.png")
    if was is not None and (np.abs(a-was).max(2) > 40).sum() < 300: break
    was = a
print("steps", k)
