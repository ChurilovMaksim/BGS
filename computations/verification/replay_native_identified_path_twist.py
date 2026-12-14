from fractions import Fraction as F
from collections import deque
def partitions(r, x=(0,), top=0):
    if len(x)==r+1:
        if x[0]!=x[-1]:
            yield x
    else:
        for i in range(top+2):
            yield from partitions(r,x+(i,),max(top,i))
def replay(r,p):
    k=max(p)+1
    H=[[F(0) for _ in range(k)] for _ in range(k)]
    d=[0]*k; A=[set() for _ in range(k)]
    for time,(x,y) in enumerate(zip(p,p[1:])):
        da=F(5+(time*x+3*y)%3,8)
        db=F(5+(time*y+2*x)%3,8)
        w=F(1+(2*x+y+time)%3,8)
        H[x][x]+=da; H[y][y]+=db; H[x][y]-=w; H[y][x]-=w
        d[x]+=1; d[y]+=1
        if x!=y: A[x].add(y); A[y].add(x)
    a,b=p[0],p[-1]
    queue=deque([(a,)])
    visited={a}
    while queue:
        path=queue.popleft()
        if path[-1]==b: break
        for y in A[path[-1]]-visited:
            visited.add(y);queue.append(path+(y,))
    else: raise RuntimeError("quotient graph disconnected")
    c=F(8)**(-(len(path)-1))
    for j in path[1:-1]: c/=d[j]
    Q=H; ids=set(range(k))
    for z in range(k):
        if z in (a,b): continue
        if Q[z][z]<=0: raise RuntimeError("nonpositive pivot")
        ids.remove(z)
        R={(i,j):Q[i][j]-Q[i][z]*Q[z][j]/Q[z][z] for i in ids for j in ids}
        for (i,j),v in R.items(): Q[i][j]=v
    if not -Q[a][b]>=c>0: raise RuntimeError((r,p,path,Q[a][b],c))
    return len(path)-1
count=0; maxlen=0
for r in range(1,8):
    for p in partitions(r):
        maxlen=max(maxlen,replay(r,p)); count+=1
print(f'exact affine quotient Hessian replay PASS: {count} partitions, max chosen path length {maxlen}')
