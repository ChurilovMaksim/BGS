"""Finite exact connected three-row cap replay with shared chains and cycles."""
from itertools import product

def need(ok):
    if not ok:
        raise ArithmeticError("connected cap factorization replay")
D=range(3)
A=[[1+(2*x+3*y+x*y)%5 for y in D] for x in D]
B=[[1+(x+2*y+2*x*y)%7 for y in D] for x in D]
q=3
u=2
index=lambda c,j,s: 2*(q*c+j)+s

def compare(modes,left,right):
    nv=2*q*u
    x=lambda c,j:index(c,j,0)
    y=lambda c,j:index(c,j,1)
    def weight(v):
        ans=1
        for j in range(q):
            a=p=left[j]
            for c in range(u):
                z=v[x(c,j)]; w=v[y(c,j)]
                ans*=A[a][z]*B[p][w]
                a,p=z,w
            ans*=A[a][right[j]]*B[p][right[j]]
        return ans
    def column(c):
        good=[]
        for v in product(D,repeat=2*q):
            ok=True
            for j in range(q):
                z,w=v[2*j:2*j+2]; u2=v[2*((j+1)%q)]
                kind=modes[c][j]
                status='D' if w==z==u2 else 'O' if w==z and z!=u2 else 'N' if w!=z and w!=u2 else '?'
                ok &= kind==status
            if ok:
                good.append(v)
        return good
    direct=sum(weight(v+w) for v,w in product(column(0),column(1)))
    mandatory=[];optional=[];nil=[]
    for c,j in product(range(u),range(q)):
        z=x(c,j); p=y(c,j); zn=x(c,(j+1)%q)
        kind=modes[c][j]
        if kind in ('D','O'):
            mandatory.append((z,p))
        if kind=='D':
            mandatory.append((z,zn))
        elif kind=='O':
            optional.append((z,zn))
        else:
            optional.append((p,zn)); nil.append((p,z))
    split=0
    for flags in product((False,True),repeat=len(optional)):
        parent=list(range(nv))
        def find(a):
            while parent[a]!=a:
                a=parent[a]
            return a
        for a,b in mandatory+[pair for f,pair in zip(flags,optional) if f]:
            parent[find(a)]=find(b)
        classes=sorted({find(a) for a in range(nv)})
        ids=[classes.index(find(a)) for a in range(nv)]
        if any(ids[a]==ids[b] for a,b in nil):
            continue
        subtotal=0
        for f in product(D,repeat=len(classes)):
            if any(f[ids[a]]==f[ids[b]] for a,b in nil):
                continue
            subtotal+=weight(tuple(f[i] for i in ids))
        split+=(-1)**sum(flags)*subtotal
    need(direct==split and direct>0)
    return direct
values=[compare(m,a,b) for m in [('DDD','NNO'),('DDN','OND')]
        for a,b in [((0,1,2),(2,0,1)),((1,1,0),(2,2,1))]]
print(f'exact protected three-row D-chain/cycle pin controls: {values}')
