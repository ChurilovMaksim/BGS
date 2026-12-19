def require(test):
    if not test:
        raise ArithmeticError('nearest translated stack replay')

from functools import lru_cache
from itertools import product

labels=range(3)
lower,upper='DNOD','NNOD'
U,V=(1,2,0,1),(0,1,2,0)
L=len(lower)
A=[[1+(2*x+3*y+x*y)%5 for y in labels] for x in labels]
B=[[1+(x+2*y+2*x*y)%7 for y in labels] for x in labels]

def direct(x,y,u,v):
    @lru_cache(None)
    def go(j,a,p,b,q):
        if j==L:
            return A[a][y]*B[p][y]*A[b][v]*B[q][v]
        total=0
        for z,r,w,t in product(labels,repeat=4):
            if z==V[j]:
                continue
            lo=(r==z==w) if lower[j]=='D' else (
                (r==z and z!=w) if lower[j]=='O' else r!=z and r!=w)
            hi=(t==w==U[j]) if upper[j]=='D' else (
                (t==w and w!=U[j]) if upper[j]=='O' else t!=w and t!=U[j])
            if lo and hi:
                total+=A[a][z]*B[p][r]*A[b][w]*B[q][t]*go(j+1,z,r,w,t)
        return total
    return go(0,x,x,u,u)

def split(x,y,u,v):
    cross=[j for j in range(L) if lower[j]!='D' and upper[j]!='D']
    total=0
    for bits in product((False,True),repeat=len(cross)):
        selected={j for j,b in zip(cross,bits) if b}
        pin=[[[None,None] for _ in lower] for _ in range(2)]
        groups=[]
        for j in range(L):
            if upper[j]=='D':
                pin[1][j]=[U[j],U[j]]
            if lower[j]=='D':
                if upper[j]=='D':
                    pin[0][j]=[U[j],U[j]]
                else:
                    block=[(0,j,0),(0,j,1),(1,j,0)]
                    if upper[j]=='O':
                        block.append((1,j,1))
                    groups.append(block)
            elif j in selected:
                block=[(0,j,0),(0,j,1)] if lower[j]=='O' else [(0,j,1)]
                block.append((1,j,0))
                if upper[j]=='O':
                    block.append((1,j,1))
                groups.append(block)
        def row(s,x,y):
            @lru_cache(None)
            def go(j,a,b):
                if j==L:
                    return A[a][y]*B[b][y]
                acc=0
                for z,p in product(labels,repeat=2):
                    f,g=pin[s][j]
                    if (f is not None and f!=z) or (g is not None and g!=p):
                        continue
                    mode=(lower if s==0 else upper)[j]
                    if (p==z)==(mode=='N'):
                        continue
                    if s==0 and (z==V[j] or (lower[j]!='D' and upper[j]=='D' and p==U[j])):
                        continue
                    if s==1 and ((mode=='N' and p==U[j]) or (mode=='O' and z==U[j])):
                        continue
                    acc+=A[a][z]*B[b][p]*go(j+1,z,p)
                return acc
            return go(0,x,x)
        for vals in product(labels,repeat=len(groups)):
            for z,group in zip(vals,groups):
                for r,j,s in group:
                    pin[r][j][s]=z
            total+=(-1)**len(selected)*row(0,x,y)*row(1,u,v)
    return total

def incidence():
    k,h,ell=1360,80,80
    N,D=set(),set()
    for j in range(17):
        a,b=15+j,15+j+ell
        if j%2:
            N.add(a); D.add(b)
        else:
            D.add(a); N.add(b)
    x=list(range(k))
    for j in D:
        x[(j+ell)%k]=x[j]
    y=[k+j if j in N else x[(j+ell*(j%h>=41))%k] for j in range(k)]
    top=[0]*k; bottom=[0,0,0]; S=C=0
    for j in range(k):
        a=(y[j]==x[j]); b=(y[j]==x[(j+ell)%k])
        require(a+b==(0 if j in N else 2 if j in D else 1))
        S+=a; C+=b; top[j]+=a; top[(j+ell)%k]+=b; bottom[a+b]+=1
    require((S,C)==(680,680))
    require(bottom==[17,1326,17] and [top.count(j) for j in range(3)]==[8,1344,8])
    require(x[15]==x[95]==y[15] and y[95]!=x[95])

checksum=0
for args in product(labels,repeat=4):
    z=direct(*args)
    require(z==split(*args))
    checksum+=z
require(checksum==24919358138640)
incidence()
print('exact two-row pin conditioning, hard quotas, and incidence witness passed')
