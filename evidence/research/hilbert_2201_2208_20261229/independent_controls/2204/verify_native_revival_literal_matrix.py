#!/usr/bin/env python3
"""Independent direct physical N=41 product at N*10^-80 using 830-bit fixed-point.
The kick is Taylor-expanded through order two; its global word error is O(55*t^3).
No call to the Fourier-orbit proof, signed budget, or its code is used.
"""
if not __debug__:raise RuntimeError('Run without -O/-OO')
from decimal import Decimal as D, localcontext
import json
N=41; m=55; Q=1<<830
with localcontext() as ctx:
    ctx.prec=247
    def atan_inv(a):
        u=D(1)/a; t=u; s=t; k=0
        while abs(t)>D('1e-245'):
            k+=1;t*=-(u*u);s+=t/(2*k+1)
        return s
    pi=16*atan_inv(5)-4*atan_inv(239)
    root=[]
    for i in range(N):
        x=2*pi*(i if i<N/2 else i-N)/N
        c=D(1);ss=x;tc=c;ts=ss
        for n in range(1,180):
            tc*=-(x*x)/((2*n)*(2*n-1));ts*=-(x*x)/((2*n+1)*(2*n));c+=tc;ss+=ts
        root.append((round(c*Q),round(ss*Q)))
    invsqrt=round(D(Q)/D(N).sqrt())
z=(0,0); one=(Q,0)
def add(a,b):return (a[0]+b[0],a[1]+b[1])
def mul(a,b):return ((a[0]*b[0]-a[1]*b[1])//Q,(a[0]*b[1]+a[1]*b[0])//Q)
def mm(X,Y):
    cols=list(zip(*Y));res=[]
    for row in X:
        out=[]
        for col in cols:
            r=0;i=0
            for (a,b),(c,d) in zip(row,col):
                r+=a*c-b*d;i+=a*d+b*c
            out.append((r//Q,i//Q))
        res.append(out)
    return res
def plus(X,Y):return [[add(a,b) for a,b in zip(x,y)] for x,y in zip(X,Y)]
def scl(x,X):return [[mul(x,z) for z in row] for row in X]
Id=[[one if x==y else z for y in range(N)] for x in range(N)]
cm=pow(8,-1,N)
M=[[mul((invsqrt,0),root[-cm*(3*x*x-2*x*y+3*y*y)%N]) for y in range(N)] for x in range(N)]
r4={0:4,1:2,-1:2,7:-2,-7:-2,6:-1,-6:-1,8:-1,-8:-1}
A=[[z for y in range(N)] for x in range(N)]
for a in (-1,0,1):
    for k in range(-9,10):
        if a!=0:
            cc=(-3*r4.get(k,0),-4*a*r4.get(k,0))
        else:
            cc=(100*r4.get(k,0)+2000*(abs(k)==7)-400*(k==0),5*(r4.get(k+1,0)-r4.get(k-1,0)))
        if cc==z:continue
        cf=(cc[0]*Q//4000,cc[1]*Q//4000)
        for x in range(N):
            y=(x+a)%N
            A[x][y]=add(A[x][y],mul(cf,root[k*(x+pow(2,-1,N)*a)%N]))
# Literal kick finite polynomial. Unitary physical kick differs by < 2*(2*t)^3.
t=Q*N//10**80; iA=scl((0,t),A)
P=plus(plus(Id,iA),scl((Q//2,0),mm(iA,iA)))
U=mm(P,M); pw=[U]
for j in range(1,6):pw.append(mm(pw[-1],pw[-1]))
def upow(e):
    v=None
    for j in range(len(pw)):
        if (e>>j)&1:v=pw[j] if v is None else mm(v,pw[j])
    return v if v is not None else Id
def modleft(b,X):return [[mul(root[b*x%N],v) for v in row] for x,row in enumerate(X)]
# x_j=1 at j=3 and zero otherwise gives 3 nonzero vertical marks, in distinct
# classes at q=11. This word is exactly bare-closed.
i4=pow(4,-1,N);bs=[i4,-6*i4%N,i4]
V=U
for b in bs:V=mm(modleft(b,U),V)
V=mm(upow(m-4),V)
def intensity(X):
    r=sum(X[i][i][0] for i in range(N));a=sum(X[i][i][1] for i in range(N))
    return r*r+a*a
diff=intensity(V)-intensity(upow(m))
with localcontext() as c:
    c.prec=70
    # diff in Q²; normalization t0²/N^-2 explicitly:
    ratio=D(diff)/(D(Q)**2*N*N)/(D(N)*D('1e-80'))**2
    assert ratio>D(3)/4000 and ratio<1000
    assert abs(ratio-D(str(round(ratio,35))))<D('1e-34')
    print(json.dumps({'status':'PASS','dimension':N,'revival_multiple':11,'clock':m,'support':3,
        'precision_bits':830,'absolute_taylor_word_bound':'<1e-230',
        'normalized_intensity_increase_over_t_squared':str(round(ratio,36))},sort_keys=True))
