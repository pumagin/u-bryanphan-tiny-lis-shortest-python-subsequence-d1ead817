import os
from bisect import*
I=os.getenv('MAKEFUN_INPUT_DIR')or'/input'
O=os.path.join(os.path.dirname(__file__),os.getenv('MAKEFUN_OUTPUT_DIR')or'out')
f=os.listdir(I)[0]
a=map(int,open(I+'/'+f).read().split())
r=[]
for _ in[0]*next(a):
 d=[]
 for _ in[0]*next(a):
  x=next(a);j=bisect_left(d,x);d[j:j+1]=[x]
 r.append(str(len(d)))
os.makedirs(O,exist_ok=1)
open(O+'/'+f[:-2]+'out','w').write('\n'.join(r)+'\n')
