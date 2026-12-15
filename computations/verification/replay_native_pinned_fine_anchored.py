"""Finite wiring, rational moments, and actual small-map matrix checks; no asymptotic test."""
from fractions import Fraction as F
from itertools import product
from math import cos, sin, pi, sqrt
from pathlib import Path
import importlib.util
import sys
import mpmath as mp
p = (Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[2]) / 'computations/verification/replay_native_pinned_cayley_pair_probe.py'
s = importlib.util.spec_from_file_location('bgs_native', p)
bgs = importlib.util.module_from_spec(s)
s.loader.exec_module(bgs)
def require(cond, detail):
    if not cond:
        raise ArithmeticError(detail)
def compositions(k):
    for a in range(k+1):
        for b in range(k-a+1):
            yield a,b,k-a-b
def count_windows(m,r):
    seen = 0
    for s1,s3,s2 in product(range(m), repeat=3):
        d1,d2 = (s3-s1)%m,(s2-s1)%m
        seen += r<=d1 and d1+r<=d2 and d2+r<=m
    return seen
def moment(j):
    return sum(F(c,4**(j+1)*(j+k+1)) for k,c in enumerate((16,-32,16)))
require(F(2)*moment(0)==F(8,3) and F(2)*moment(2)==F(1,60), 'moments')
require(F(3)*moment(0)==4 and (F(3,2)**3*moment(0)+F(9,2)*moment(2))==F(363,80), 'limit coefficients')
# Exact samples verify the analytic envelope's polynomial pieces, not its continuum proof.
def tail_right(t):
    u=F(7,4)-t
    return 256*(F(7,12)-u/4)*u**3
for j in range(1500,1701):
    t=F(j,1000)
    require(tail_right(t) > 4*(1-F(10,17)*t), ('tail envelope',t))
# This grid control is not a proof of the continuum finite-type bound.
min_sv=float('inf')
for j in range(16385):
    q=2*pi*j/16384
    c,s=cos(q),sin(q)
    C,S=cos(7*q),sin(7*q)
    R=(1+C)*(1-c)
    D=-7*S*(1-c)+(1+C)*s
    D2=-49*C*(1-c)-14*S*s+(1+C)*c
    D3=343*S*(1-c)-147*C*s-21*S*c-(1+C)*s
    k=.75
    rows=((D,-k*R),(D2-k*k*R,-2*k*D),(D3-3*k*k*D,k**3*R-3*k*D2))
    a=sum(x*x for x,y in rows); b=sum(y*y for x,y in rows)
    det=sum((rows[i][0]*rows[j][1]-rows[i][1]*rows[j][0])**2
            for i,j in ((0,1),(0,2),(1,2)))
    eigmin=2*det/(a+b+sqrt(max(0,(a+b)**2-4*det)))
    min_sv=min(min_sv,sqrt(eigmin))
require(min_sv>1e-4,('finite type grid minimum',min_sv))
counts=0
for m in range(3,43):
    for r in range(1, m//3+1):
        require(count_windows(m,r)==m*(m-3*r+1)*(m-3*r+2)//2,('windows',m,r))
        counts+=1
mp.mp.dps=112
max_err=mp.mpf(0)
wire=0
for n in (3,5,7):
    K,M=bgs.native(n,mp.mpf('1e-80'))
    U=K*M; P={i:U**i for i in range(-4,5)}
    for gap in (0,1,2,3,4):
        for a,b in product(compositions(gap),repeat=2):
            D=[P[a[i]]*P[b[i]].H for i in range(3)]
            res=mp.fsum(D[0][j,k]*D[1][k,i]*D[2][i,j]
                        for i,j,k in product(range(n),repeat=3))
            max_err=max(max_err,abs(res-n)); wire+=1
    # Verify the overlap matrix W_1=U and W_2 for actual singleton words.
    W1=mp.matrix(n); W2=mp.matrix(n)
    Q=[]
    for i in range(n):
        X=mp.matrix(n); X[i,i]=1; Q.append(X)
    for i in range(n):
        Y=Q[i]*U
        W1+=Y*Y.H*Y
        for j in range(n):
            Y=Q[j]*U*Q[i]*U
            W2+=Y*Y.H*Y
    B=mp.matrix([[abs(U[i,j])**2*U[i,j] for j in range(n)] for i in range(n)])
    max_err=max(max_err,max(abs((W1-U)[i,j]) for i,j in product(range(n),repeat=2)),
                max(abs((W2-B*U)[i,j]) for i,j in product(range(n),repeat=2)))
    # In the singleton alphabet compressed conjugate propagator is exactly
    # the true column/row bistochastic intensity matrix, not an ensemble.
    H=mp.matrix([[abs(U[i,j])**2 for j in range(n)] for i in range(n)])
    for i in range(n):
        max_err=max(max_err,abs(mp.fsum(H[i,j] for j in range(n))-1),
                    abs(mp.fsum(H[j,i] for j in range(n))-1))
    max_err=max(max_err,max(abs((H**3)[i,j]-mp.fsum(H[i,k]*H[k,l]*H[l,j]
                  for k,l in product(range(n),repeat=2))) for i,j in product(range(n),repeat=2)))
require(max_err<mp.mpf('1e-102'),('wire or singleton',max_err))
print(f'PASS rational moments/tail pieces; 16385 finite-type grid points (min singular value {min_sv:.8f}); {counts} placement cases; {wire} original-unitary wire cases, max discrepancy {mp.nstr(max_err,8)}.')
