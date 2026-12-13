import os
f,=os.listdir('/input')
a=open('/input/'+f).read().split()
i=1;o=''
while i<len(a):
 r,c=map(int,a[i:i+2]);i+=r+2;w=c+1;g='#'*w+'#'.join(a[i-r:i])
 s,e=map(g.find,'SE');v=q={s};d=0
 while q and e not in q:
  q={y for x in q for y in(x-1,x+1,x-w,x+w)if g[y:y+1]>'#'}-v
  v|=q;d+=1
 o+=f'{(d+1)*(e in q)-1}\n'
open('/output/'+f[:-2]+'out','w').write(o)