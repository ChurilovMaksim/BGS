"""Exact finite diagnostic of invariant sectors and the lattice criterion."""
from itertools import combinations,product
from math import gcd

def det(q):
    a,b,c,d=q
    return a*d-b*c
def mul(p,q):
    a,b,c,d=p; e,f,g,h=q
    return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h
def act(p,q):
    a,b,c,d=p; x,y=q
    return a*x+b*y,c*x+d*y
def adj(b):
    p,q,r,s=b
    return s,-q,-r,p
def cols(q):
    a,b,c,d=q; return (a,c),(b,d)
def aa(p,q):
    return p[0]*q[1]-p[1]*q[0]
def Q(v):
    x,y=v; return (x*y+x+y)%2
def dot(p,q):
    return p[0]*q[0]+p[1]*q[1]

def check(b,s):
    D=det(b);d=abs(D);h=2*d
    K=cols(adj(b))
    M=cols((s[0]-1,s[1],s[2],s[3]-1))
    chars=[c for c in product(range(h),repeat=2)
           if all((dot(c,k)-d*Q(k))%h==0 for k in K)]
    cs=[c for c in chars if all(dot(c,m)%h==0 for m in M)]
    if len(chars)!=d: raise RuntimeError(('all character count',b,s))
    bad=False
    for i,j in product(range(h),repeat=2):
        z=(i*M[0][0]+j*M[1][0],i*M[0][1]+j*M[1][1])
        if (z[0]%2 or z[1]%2) and all(v%d==0 for v in act(b,z)):
            bad=True
            break
    index=0
    for p,q in combinations(K+M,2):
        index=gcd(index,aa(p,q))
    if len(cs)!=(0 if bad else index): raise RuntimeError(('invariant count',b,s))
    half=sum(all(z%d==0 for z in c) for c in cs)
    mod2s=tuple(x%2 for x in s); I=(1,0,0,1)
    if all(not(x%2 or y%2) for x,y in K):
        order=1 if mod2s==I else 2 if tuple(x%2 for x in mul(s,s))==I else 3
        H={1:4,2:2,3:1}[order]
    else:
        H=2 if mod2s==I else 0
    if half!=H: raise RuntimeError(('half-period count',b,s,half,H))
    return len(cs),half

def main():
    count=0
    sm=[q for q in product(range(-2,3),repeat=4) if det(q)==1]
    for b in product(range(-2,3),repeat=4):
        D=det(b)
        if D==0 or D%2: continue
        for s in sm:
            d0=mul(mul(b,s),adj(b))
            if any(x%D for x in d0): continue
            check(b,s)
            count+=1
    first=check((1,-1,0,2),(2,3,1,2))
    second=check((1,-1,0,4),(8,3,5,2))
    if first!=(0,0) or second!=(2,0): raise RuntimeError('separating examples')
    print(f'{count} exact integral triples; separating examples {first}, {second}')

if __name__=='__main__': main()
