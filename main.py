import os
I=os.getenv('MAKEFUN_INPUT_DIR','/input');O=os.getenv('MAKEFUN_OUTPUT_DIR','/output');f=os.listdir(I)[0]
a=iter(open(I+'/'+f).read().split());r=''
for _ in range(int(next(a))):
 R,c=int(next(a)),int(next(a));g=''.join(next(a)+'#'for _ in range(R))+'#'*c;e=g.find('E');v=q={g.find('S')};d=0
 while q and e not in q:q={y for x in q for y in(x-1,x+1,x-c-1,x+c+1)if g[y]!='#'}-v;v|=q;d+=1
 r+=f'{d*(e in q)or-1}\n'
open(O+'/'+f[:-2]+'out','w').write(r)