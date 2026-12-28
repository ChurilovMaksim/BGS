if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')

"""Exact rational phase enumeration and literal tiny-tau matrix checks.
The finite rational fixtures are generic, not claims about literal N->infty.
"""
from fractions import Fraction as Q
from itertools import product, combinations
from math import lcm
import numpy as np
import mpmath as mp


def matrix_mul(A,B):
    return [[sum(a*b for a,b in zip(row,col)) for col in zip(*B)] for row in A]


def quad(x,A,y):
    return sum(x[i]*A[i][j]*y[j] for i in range(len(x)) for j in range(len(y)))


def det(A):
    n=len(A)
    if n==0:return Q(1)
    return sum((-1)**j*A[0][j]*det([row[:j]+row[j+1:] for row in A[1:]]) for j in range(n))


def psd(A):
    return all(det([[A[i][j] for j in s] for i in s])>=0
               for k in range(1,len(A)+1) for s in combinations(range(len(A)),k))


def circle_samples(V):
    n=len(V);L=lcm(*(x.denominator for row in V for x in row));W=[[int(x*L) for x in row] for row in V]
    roots=((1,0),(0,1),(-1,0),(0,-1));out=[]
    for z in product(roots,repeat=n):
        out.append([sum(sum(W[i][j]*z[i][k] for i in range(n))**2 for k in (0,1)) for j in range(n)])
    return np.array(out,dtype=object),L*L


def w(t):
    return 16*max(Q(0),1-4*abs(t-Q(3,2)))**2


def exact_fixture(V,angles):
    n=len(V);one=[1]*n;A=[list(row) for row in V];I=[[Q(i==j) for j in range(n)] for i in range(n)]
    assert matrix_mul(list(map(list,zip(*A))),A)==I
    B=[[a*a for a in row] for row in A]
    BB=matrix_mul(list(map(list,zip(*B))),B)
    C=[[I[i][j]-BB[i][j] for j in range(n)] for i in range(n)]
    assert psd(C) and psd(BB)
    X,D=circle_samples(V);q=len(X)
    assert all(sum(row)==n*D for row in X)
    assert [sum(col) for col in X.T]==[q*D]*n
    cov=[[Q(sum((row[i]-D)*(row[j]-D) for row in X),q*D*D) for j in range(n)] for i in range(n)]
    assert C==cov
    cs=[1,0,-1,0];r=Q(4,5)
    K=[[(1-r*r)/(1+r*r-2*r*cs[(a-b)%4]) for b in angles] for a in angles]
    F=[[sum(w(Q(m,n))*cs[(m*(a-b))%4] for m in range(1,2*n+1)) for b in angles] for a in angles]
    # Fully exact all-pairs independent sample enumeration, including sign changes.
    checked=0;ratios=[]
    for M in [K,F,[[Q((-1)**(i+j)*(i+j+1)) for j in range(n)] for i in range(n)]]:
        scale=lcm(*(x.denominator for row in M for x in row));Mnum=np.array([[int(x*scale) for x in row] for row in M],dtype=object)
        estimates=X@Mnum@X.T;den=n*n*D*D*scale
        entries=estimates.ravel().tolist();actualmean=Q(sum(entries),len(entries)*den)
        actualvar=Q(sum(t*t for t in entries),len(entries)*den*den)-actualmean**2
        expect=quad(one,M,one)/n**2;R=[sum(row) for row in M]
        MC=matrix_mul(M,C);MCMC=matrix_mul(MC,MC)
        variance=(2*quad(R,C,R)+sum(MCMC[i][i] for i in range(n)))/n**4
        hs2=sum(a*a for row in M for a in row);simple=(2*sum(x*x for x in R)+hs2)/n**4
        assert actualmean==expect and actualvar==variance and 0<=variance<=simple
        if M==K:
            assert min(entries)>=0 and psd(K) and expect>=1
            diag=K[0][0];S=expect
            assert all(0<=x and x*x<=diag*n*n*S for x in R)
            assert hs2<=diag*n*n*S
            # Rational squared comparison, avoiding sqrt roundoff.
            lhs=max(Q(0),variance-diag*S/n**2)
            assert lhs**2<=4*diag*S**3/n**2
        if M==F:
            assert psd(F) and expect>=0
            row_cap=max(sum(abs(a) for a in row) for row in F)
            assert variance<=2*row_cap*expect/n**2+hs2/n**4
            if simple:ratios.append(float(variance/simple))
        checked+=len(entries)
    return checked,ratios,any(a<0 for row in F for a in row)


def house(v):
    norm=sum(a*a for a in v)
    return [[Q(i==j)-Q(2*a*b,norm) for j,b in enumerate(v)] for i,a in enumerate(v)]


def literal(n):
    mp.mp.dps=112
    A=mp.matrix(n);M=mp.matrix(n);inv=pow(8,-1,n)
    rel=lambda t:(1-mp.cospi(14*t))*(1+mp.cospi(2*t))
    for x in range(n):
        t=mp.mpf(x)/n
        A[x,x]+=mp.cospi(14*t)+rel(t)/10+rel(t)*mp.sinpi(2*t)/100-mp.mpf('.1')
        off=(-3-4j)*mp.mpf('.001')*rel(t+mp.mpf('.5')+mp.mpf(1)/(2*n))
        A[x,(x+1)%n]+=off;A[(x+1)%n,x]+=mp.conj(off)
        for y in range(n):M[x,y]=mp.expjpi(mp.mpf(2*((-inv*(3*x*x-2*x*y+3*y*y))%n))/n)/mp.sqrt(n)
    U=mp.expm(1j*mp.mpf('1e-80')*n*A)*M
    assert mp.norm(U.H*U-mp.eye(n))<mp.mpf('1e-105')
    # Exact fourth-root quadrature suffices for second moments in each independent phase vector.
    ws=[];vs=[];pows=[];W=mp.eye(n)
    for m in range(1,2*n+1):
        W=W*U;wm=w(Q(m,n))
        if wm:
            ws.append(mp.mpf(wm.numerator)/wm.denominator);pows.append(W.copy())
    roots=[mp.mpc(1),mp.mpc(0,1),mp.mpc(-1),mp.mpc(0,-1)]
    # For n=3 enumerate the entire X,Y table; for n=5 use exact separated sum over features.
    for z in product(roots,repeat=n):
        vec=mp.matrix(z);b=[(vec.H*W*vec)[0]/n for W in pows]
        vs.append([t for q in b for t in (q.real,q.imag)])
    q=len(vs);d=len(vs[0]);ww=[t for a in ws for t in (a,a)]
    mu=[sum(row[i] for row in vs)/q for i in range(d)]
    sig=mp.matrix(d)
    for i in range(d):
        for j in range(d):sig[i,j]=sum((row[i]-mu[i])*(row[j]-mu[j]) for row in vs)/q
    E=sum(ww[i]*mu[i]**2 for i in range(d))
    pred=2*sum(ww[i]*mu[i]*sig[i,j]*ww[j]*mu[j] for i in range(d) for j in range(d))+sum(ww[i]*ww[j]*sig[i,j]**2 for i in range(d) for j in range(d))
    target=sum(a*abs(sum(W[i,i] for i in range(n))/n)**2 for a,W in zip(ws,pows))
    assert abs(E-target)<mp.mpf('1e-100')
    if n==3:
        vals=[sum(ww[i]*x[i]*y[i] for i in range(d)) for x in vs for y in vs]
        direct=sum((v-E)**2 for v in vals)/len(vals)
        assert abs(pred-direct)<mp.mpf('1e-100')
    return str(mp.nstr(target,9)),str(mp.nstr(pred,9)),q


fixtures=[(house([1,2]),[0,2]),(house([1,2,3]),[0,1,1]),(house([1,2,2]),[0,1,3]),
          ([[Q(a,2) for a in row] for row in [[1,1,1,1],[1,-1,1,-1],[1,1,-1,-1],[1,-1,-1,1]]],[0,1,2,3]),
          (house([1,-1,2,3]),[0,0,0,2])]
count=0;ratios=[];neg=0
for V,ang in fixtures:
    c,r,s=exact_fixture(V,ang);count+=c;ratios.extend(r);neg+=s
assert neg>=1
print('exact rational independent two-probe estimates enumerated:',count,'; signed PSD kernels:',neg,'; variance/elementary bound max:',max(ratios))
for n in range(3,130):
    diff=sum(abs(w(Q(m+1,n))-2*w(Q(m,n))+w(Q(m-1,n))) for m in range(0,2*n+2))
    assert diff<=Q(512,n)
print('exact canonical second-difference TV bound: 127 dimensions, TV(w\')=512')
for n in (3,5):
    v,s,q=literal(n);print('actual literal 112-digit N=',n,'canonical V=',v,'two-probe variance=',s,'phase samples=',q)
