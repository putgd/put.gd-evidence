"""Container only, as root: puts the stand-in where the Proton helper is, and its checksum where put.gd expects the real one's."""
import hashlib, os, shutil
R='/usr/libexec/putgd/proton/putgd-proton-runtime'; B='/usr/bin/putgd'; K='/root/p6-original'; os.makedirs(K, exist_ok=True)
if not os.path.exists(K+'/helper'): shutil.copy2(R, K+'/helper'); shutil.copy2(B, K+'/putgd')
h=lambda p: hashlib.sha512(open(p,'rb').read()).hexdigest().encode()
b=open(K+'/putgd','rb').read(); old=h(K+'/helper'); print('checksum found', b.count(old), 'time(s)'); assert b.count(old)>=1
new='/run/user/1000/t/stand.py'; n=b.replace(old,h(new)); assert len(n)==len(b)
shutil.copyfile(new, R+'.n'); os.chmod(R+'.n',0o755); os.replace(R+'.n',R); open(B+'.n','wb').write(n); os.chmod(B+'.n',0o755); os.replace(B+'.n',B); print('bytes changed', sum(x!=y for x,y in zip(old,h(new))))
