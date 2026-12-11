#!/usr/bin/env python3
"""Exact local period-three closure, all 196 roots. Ring = Q(2cos(pi/14))."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as Q
from math import gcd,lcm,factorial
from collections import Counter,defaultdict
from functools import reduce
from itertools import product
import json,sys
KDEG=6
class K:
    __slots__=('a','c')
    def __init__(self,a=0,c=1):
        if isinstance(a,Q):a,c=a.numerator,c*a.denominator
        if isinstance(a,int):a=[a]+[0]*5
        g=reduce(gcd,a,c);self.a=tuple(x//g for x in a);self.c=c//g
    def __bool__(x):return any(x.a)
    def __add__(x,y):
        if not isinstance(y,K):y=K(y)
        if not x:return y
        if not y:return x
        return K(tuple(a*y.c+b*x.c for a,b in zip(x.a,y.a)),x.c*y.c)
    __radd__=__add__
    def __neg__(x):return K([-a for a in x.a],x.c)
    def __sub__(x,y):return x+(-y)
    def __mul__(x,y):
        if not isinstance(y,K):y=K(y)
        if not x or not y:return O
        v=[0]*11
        for i,a in enumerate(x.a):
            if a:
                for j,b in enumerate(y.a):v[i+j]+=a*b
        for k in range(10,5,-1):
            t=v[k];v[k-2]+=7*t;v[k-4]-=14*t;v[k-6]+=7*t
        return K(v[:6],x.c*y.c)
    __rmul__=__mul__
    def __truediv__(x,y):return K(x.a,x.c*y)
    def key(x):return (*x.a,x.c)
O=K(0);E=K(1);X=K([0,1,0,0,0,0]);T=[E*2,X]
for j in range(29):T.append(X*T[-1]-T[-2]);
C=[p/2 for p in T[:28]]
assert C[14].key()==(-E).key() and T[28].key()==T[0].key()
def Ajet(z,D):
    i,j=z
    def plus(x,y):
        v=dict(x)
        for k,t in y.items():v[k]=v.get(k,O)+t
        return {k:x for k,x in v.items() if x}
    def scale(x,s):return {k:s*v for k,v in x.items()}
    def mult(x,y):
        v={}
        for (i,j),a in x.items():
            for (p,q),b in y.items():
                k=(i+p,j+q)
                if sum(k)<=D:v[k]=v.get(k,O)+a*b
        return {k:x for k,x in v.items() if x}
    def trig(k,angle,is_p=False,sine=False):return {((0,h) if is_p else (h,0)):C[(k*2*angle+7*h-7*int(sine))%28]*K(k**h,factorial(h)) for h in range(D+1)}
    a=trig(7,i);c=trig(1,i);s=trig(1,i,sine=True);w={(0,0):E};R=mult(plus(w,scale(a,-1)),plus(w,c));H=mult(plus(w,a),plus(w,scale(c,-1)));d=plus(scale(trig(1,j,True),-3),scale(trig(1,j,True,True),4));f=plus(plus(plus(plus(a,scale(R,K(1,10))),scale(mult(R,s),K(1,100))),{(0,0):K(-1,10)}),scale(mult(H,d),K(1,500)))
    return f,({(p,q-1):(-q)*v for (p,q),v in f.items() if q},{(p-1,q):p*v for (p,q),v in f.items() if p})
def basis(n,up):
    l=[]
    for i in range(n):
        z=[Q(1)]
        for j in range(n):
            if i==j:continue
            v=[Q(0)]*(len(z)+1)
            for k,x in enumerate(z):v[k]-=j*x/(i-j);v[k+1]+=x/(i-j)
            z=v
        l.append(K(sum(x*up**(j+1)/(j+1) for j,x in enumerate(z))))
    return l
def pair(w,n):
    def pw(x):
        z=[[E]+[O]*n]
        for i in range(1,n+1):
            prior=z[-1];z.append([sum((x[k]*prior[j-k] for k in range(1,j-i+2) if x[k] and prior[j-k]),O) for j in range(n+1)])
        return z
    q,p=[pw(v) for v in w];return {(i,j):sum((q[i][k]*p[j][n-k] for k in range(i,n-j+1) if q[i][k] and p[j][n-k]),O) for i in range(n+1) for j in range(n+1-i)}
def comp(G,W):return sum((a*W[i] for i,a in G.items() if i in W and W[i]),O)
def LL(w):x,y=w;return [3*x-4*y,(-2)*x+3*y]
def orb(z):return tuple((a%14) for a in LL(z))
def full(R):
    nv=max(2,R);J=[None]+[[basis(n,w) for w in range(nv)] for n in range(1,R+1)];out=[];seen=set();m=3
    for z in product(range(14),repeat=2):
        if z in seen:continue
        zo=[z,orb(z),orb(orb(z))];assert orb(zo[-1])==z;seen.update(zo);G=[Ajet(x,R+1) for x in zo];w=[[[[O] for _ in range(2)] for v in range(nv)] for x in zo];end=[[[O] for i in (0,1)] for x in zo]
        for n in range(1,R+1):
            inc=[]
            for k in range(m):
                Vs=[]
                for v in range(n):
                    P=pair(w[k][v],n-1);Vs.append([comp(g,P) for g in G[k][1]])
                inc.append([[sum((a*Vs[j][c] for j,a in enumerate(l) if a),O) for c in (0,1)] for l in J[n]])
            for k in range(m):
                v=inc[(k-2)%m][1]
                for h in [(k-1)%m,k]:v=[t+u for t,u in zip(LL(v),inc[h][1])]
                a,b=v;end[k][0].append((7*a+10*b)/14);end[k][1].append((5*a+7*b)/14)
            for k in range(m):
                base=LL([x[-1] for x in end[(k-1)%m]])
                for v in range(nv):
                    for c in (0,1):w[k][v][c].append(base[c]+inc[k][v][c])
                assert all(w[k][1][c][-1].key()==end[k][c][-1].key() for c in (0,1))
        row=[sum((comp(G[k][0],pair(end[k],n)) for k in range(m)),O).key() for n in range(R+1)]
        q,p=map(lambda a:Q(a,14),z);u,v=q,p;S=Q(0)
        for j in range(3):
            s,t=LL((u,v));S-=Q(3*s*s-2*s*u+3*u*u,8);u,v=s,t
        B=(S-(v-p)*q)%1;out.append(dict(z=z,B=str(B),period=len(set(zo)),jets=row))
    return out
if __name__=='__main__':
    data=full(int(sys.argv[1]) if len(sys.argv)>1 else 2);stage=[]
    for j in range(len(data[0]['jets'])):
        M=defaultdict(list)
        for k,row in enumerate(data):M[tuple(row['jets'][:j+1])].append(k)
        stage.append(dict(action_order=j+1,groups=len(M),classes=[[data[k]['z'] for k in v] for v in M.values() if len(v)>1]));
    print(json.dumps(dict(stage=stage,data=data),indent=2))
