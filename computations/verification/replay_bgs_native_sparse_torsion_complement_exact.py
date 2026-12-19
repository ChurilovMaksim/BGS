"""Finite exact centered carry geometry and symmetric relative-origin scope."""
from itertools import product
def need(test):
    if not test: raise ArithmeticError("carry tube control")
L=lambda x,y:(3*x-4*y,-2*x+3*y)
num=0
for n in (3,4,5,7,8,9,11,13,17):
    V=list(product(range(n),repeat=2))
    def act(v):return tuple(q%n for q in L(*v))
    def enc(v):return tuple((a+n//2)%n-n//2 for a in v)
    cc={(1,0):(1,0),(0,1):(0,1)}
    cur=tuple(cc)
    period=0
    while True:
        cur=tuple(act(v) for v in cur);period+=1
        if cur==tuple(cc):break
        need(period<10*n*n)
    S={};near={}
    for v in V:
        u=v;s=z=0
        for _ in range(period):
            w=act(u);a=enc(u);b=enc(w)
            s+=L(*a)!=b
            z+=32*max(map(abs,a))>=n
            u=w
        S[v]=s;near[v]=z
        need(z<=6*s)
    for w,u in product(V,repeat=2):
        v=tuple((a+b)%n for a,b in zip(w,u))
        need(12*S[v]>=S[w]-12*S[u])
        num+=1
    allowed={v for v in V if min(S[v], S[tuple((-x)%n for x in v)])<=period//3}
    need(all(act(v) in allowed and tuple((-x)%n for x in v) in allowed for v in allowed))
print(f'exact discrete centered carry-tube pairs: {num}; cyclic symmetric aperture invariant')
