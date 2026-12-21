# The written restore steps: quit, rename the copy over config.json, start.
import sys,os,glob;os.environ["PATH"]=os.path.expanduser("~/bin:")+os.environ["PATH"];sys.path.insert(0,os.path.expanduser("~"))
from t import *
quit_();c=sorted(glob.glob(C+"/config.before-older-version-*.json"))[-1]
subprocess.run(["mv",c,C+"/config.json"],check=True)
start(H+"/Applications/putgd.AppImage");state("restored")
a=json.load(open(C+"/config.json"));b=json.load(open(H+"/ref/before-"+sys.argv[1]+".json"))
diff=[k for k in set(a)|set(b) if a.get(k)!=b.get(k)];print("differs from before the switch in:",diff,a["preferences"]["updates"],b["preferences"].get("updates"))
upload("localtest");upload("mirror")
