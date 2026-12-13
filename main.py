import os,glob
i=os.environ.get('MAKEFUN_INPUT_DIR','/input')
f,=glob.glob(i+'/*.in')
t=open(f).read().split();n=lambda:int(t.pop(0))
h=open(os.environ.get('MAKEFUN_OUTPUT_DIR','/output')+f[len(i):-2]+'out','w')
for _ in range(n()):
 r=n();w=n()+1;g='#'.join(t.pop(0)for _ in range(r))+'#'*w
 e=g.find('E');q=s={g.find('S')};d=0
 while e not in q and q:
  q={x+y for x in q for y in(1,-1,w,-w)if g[x+y]!='#'}-s;s|=q;d+=1
 print(d if e in q else-1,file=h)
