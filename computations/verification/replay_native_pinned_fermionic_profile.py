"""Finite two-shore determinant checks. Not an asymptotic verification."""
from collections import defaultdict
from itertools import combinations
import mpmath as p
from replay_native_pinned_cayley_pair_probe import check, native

def dminor(A, I, J):
    return p.det(p.matrix([[A[i,j] for j in J] for i in I])) if I else p.mpf(1)

def shell_count(I, cut):
    return (sum(i < cut for i in I), sum(i >= cut for i in I))

def eval_poly(tbl,z,u,v):
    return p.fsum(c*z**r*u[0]**a*u[1]**b*v[0]**d*v[1]**e
                  for (r,(a,b),(d,e)),c in tbl.items())

def case(n,tau):
    K,M=native(n,tau); U=K*M; sites=tuple(range(n)); E=p.eye(n)
    out=n//2; inc=(n+1)//2
    mark=n//2
    table=defaultdict(p.mpc)
    removed=defaultdict(p.mpc)
    detminus=(-1)**n*p.det(U)
    errs=[]
    total=0
    for r in range(n+1):
        for I in combinations(sites,r):
            for J in combinations(sites,r):
                ic=tuple(a for a in sites if a not in I)
                jc=tuple(a for a in sites if a not in J)
                sign=(-1)**r
                amp=sign*dminor(K,I,J)*dminor(M,J,I)
                amp2=(-1)**(n-r)*dminor(K,ic,jc)*dminor(M,jc,ic)
                errs.append(abs(amp2-detminus*p.conj(amp)))
                key=(r,shell_count(I,out),shell_count(J,inc))
                table[key]+=amp
                if mark not in I: removed[key]+=amp
                total+=1
    z=p.mpc('.61','.32')
    u=[p.exp(p.j*p.mpf('.12')),p.exp(p.j*p.mpf('1.72'))]
    v=[p.exp(-p.j*p.mpf('2.34')),p.exp(p.j*p.mpf('.26'))]
    h=p.mpf('.23')
    for s,cut in ((0,out),(1,inc)):
        a,b=u[:],v[:]
        (a if s==0 else b)[0]*=p.exp(h)
        x=z*p.exp(-h*p.mpf(cut)/n)
        B=p.diag([a[i>=out] for i in sites])*K*p.diag([b[i>=inc] for i in sites])*M
        raw=E-x*B
        marked=tuple(i for i in sites if i!=mark)
        d=p.det(raw)
        da=dminor(raw,marked,marked)
        errs += [abs(d-eval_poly(table,x,a,b)),abs(da-eval_poly(removed,x,a,b))]
        Db=raw
        turn=p.diag([-1 if i==mark else 1 for i in sites])
        errs.append(abs((p.det(Db)+p.det(E-x*turn*B))/2-da))
    c=[p.fsum(x for (r,_,_),x in table.items() if r==j) for j in range(n+1)]
    ca=[p.fsum(x for (r,_,_),x in removed.items() if r==j) for j in range(n+1)]
    hh=[p.mpf(1)]; P=E
    for m in range(2*n+1):
        if m:hh.append(-p.fsum(c[j]*hh[m-j] for j in range(1,min(n,m)+1)))
        coeff=p.fsum(ca[j]*hh[m-j] for j in range(min(n,m)+1))
        errs.append(abs(coeff-P[mark,mark]))
        P=P*U
    check(max(errs)<p.mpf('1e-95'),'two-shore coefficient checks',n,tau)
    print('N',n,'tau',p.nstr(tau,4),'pairs',total,'max residual',p.nstr(max(errs),6),flush=True)

if __name__=='__main__':
    p.mp.dps=115
    for n in (3,5,7):
        for tau in ((p.mpf('1e-80'),p.mpf('0.009')) if n<7 else (p.mpf('1e-80'),)):
            case(n,tau)
