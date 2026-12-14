import os;E=os.getenv;f,=os.listdir(i:=E('MAKEFUN_INPUT_DIR'));O=open(f"{E('MAKEFUN_OUTPUT_DIR')}/{f[:-2]}out",'w');next(t:=open(i+'/'+f))
for l in t:
 R,w=map(int,l.split());g=t.read(R*-~w)+'#'*w;I=g.index;e={I('E')};d=0;q=s={I('S')}
 while q and e-q:q={x+y for x in q for y in(1,-1,-~w,~w)if'#'<g[x+y]}-s;s|=q;d+=1
 O.write(f"{d*(e<s)or-1}\n")
