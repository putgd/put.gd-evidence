import sys,time
from rt import *
r=RFB(5900); r.click(960,40); r.key("ctrl","l"); time.sleep(.3); r.type(str(ROOT/"dolphin"/sys.argv[1])); r.key("ret"); time.sleep(.8); r.key("ctrl","3"); time.sleep(.6); r.screenshot(str(ROOT/f"nav-{sys.argv[1]}.png")); r.close()
