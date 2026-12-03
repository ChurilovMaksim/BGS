"""Exact finite arithmetic for the chronological transfer; not a quantum simulation."""
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
import runpy

def require(test,*context):
    if not test:
        raise ArithmeticError(context)

def sqrt_up(q):
    q=Q(q)
    return Q(isqrt(q.numerator*10**30//q.denominator)+1,10**15)

source=Path(__file__).with_name('replay_ternary_post_heisenberg_interval_20261202.py')
u=runpy.run_path(str(source))
require(u['BU']<Q(559,1000)*u['WL'])
require(u['hi'][u['L']]<8*u['WL'])

node_checks=0
for N in range(2,260):
    tree=[(N,N)]
    levels=0
    inc={m:[] for m in range(N,2*N)}
    while any(n>1 for a,n in tree):
        new=[]
        kval=[]
        for a,n in tree:
            if n>1:
                k=n//2
                kval.append(k)
                new.extend(((a,k),(a+k,n-k)))
                for m in range(a+k,a+n):
                    inc[m].append((a,a+k))
        require(sum(kval)<=Q(N,2))
        require(sum(k*k for k in kval)<=Q(N*N,2**(levels+1)),N,levels)
        node_checks+=len(kval)
        levels+=1
        tree=new
    require(levels<=(N-1).bit_length(),N)
    for m,rs in inc.items():
        end=N
        for a,b in rs:
            require(a==end,N,m,rs)
            end=b
        require(end==m,N,m,rs)
print('PASS',node_checks,'binary block bounds and exact paths')

for j,margin in ((105,Q(42,100)),(106,Q(38,100)),(107,Q(7,100))):
    N=3**j; d=(N-1).bit_length()
    J=23*sqrt_up(j+1)
    v=sqrt_up(Q(N**3,10**160))
    A=Q(151,125)*v
    B=J*d*v*v/2
    E=sqrt_up(Q(32,3))*((1+d*sqrt_up(Q(1,2)))*A+(2+sqrt_up(2))*B)
    top=(sqrt_up(Q(559,1000))+E)**2-1+Q(8,3**81)
    require(top<-margin,j,top)
    print(f'PASS 3^{j}: exact weighted chronological upper Q/W<{float(top):.9f}')
