#!/usr/bin/env python3
"""Independent exact Fourier-polynomial, native high-precision and partition controls."""
from fractions import Fraction as Q
from itertools import product
from math import factorial
from collections import Counter
import json

def ck(p,t):
    if not p:raise ArithmeticError(t)
def plus(a,b):
    c=dict(a)
    for n,v in b.items():c[n]=c.get(n,0)+v
    return {n:v for n,v in c.items() if v}
def scale(a,c):return {n:v*c for n,v in a.items() if v*c}
def times(a,b):
    c={}
    for n,v in a.items():
        for m,w in b.items():
            o=tuple(x+y for x,y in zip(n,m));c[o]=c.get(o,0)+v*w
    return {n:v for n,v in c.items() if v}
def sumdict(L):
    d={}
    for x in L:d=plus(d,x)
    return d

def controls():
    ds=[[[Q(3,5),Q(4,5)],[Q(4,5),Q(-3,5)]],
        [[Q(int(i==j))-Q(2*x*y,9) for j,y in enumerate([1,2,2])] for i,x in enumerate([1,2,2])],
        [[Q((-1)**((i&j).bit_count()),2) for j in range(4)] for i in range(4)]]
    qcov=qp=ql=ff=ch=gcount=0
    for D in ds:
        n=len(D);z=(0,)*n;Y=[]
        for j in range(n):
            pol={}
            for k,l in product(range(n),repeat=2):
                w=tuple(int(x==k)-int(x==l) for x in range(n));pol[w]=pol.get(w,0)+D[j][k]*D[j][l]
            Y.append({k:v for k,v in pol.items() if v})
        ck(sumdict(Y)=={z:n},'flat-state normalization as Laurent polynomial')
        p=[[v*v for v in x] for x in D];K=[[sum(x*y for x,y in zip(p[i],p[j])) for j in range(n)] for i in range(n)]
        YY=[[times(Y[i],Y[j]) for j in range(n)] for i in range(n)]
        EYY=[[YY[i][j].get(z,0) for j in range(n)] for i in range(n)]
        for i,j in product(range(n),repeat=2):
            ck(EYY[i][j]==1+int(i==j)-K[i][j],'exact fourth phase pairing');qcov+=1
        for i,j,k in product(range(n),repeat=3):
            ck(0<=times(YY[i][j],Y[k]).get(z,0)<=6,'exact third intensity moment bound');ch+=1
        for j in range(n):
            power={z:1}
            for h in range(1,7):
                power=times(power,Y[j]);ck(0<=power.get(z,0)<=factorial(h),'all-phase physical row moment');ch+=1
        A=[[[Q(int(i==j)) for j in range(n)] for i in range(n)]]
        for b in range(12):
            A.append([[Q(((i+j+3)*(i*j+1)*(b+3)+2*i*j+b*b)%7-3,3) for j in range(n)] for i in range(n)])
        for B in A:
            T=scale(sumdict(scale(YY[i][j],B[i][j]) for i,j in product(range(n),repeat=2)),Q(1,n))
            var=sum(v*v for k,v in T.items() if k!=z);dirichlet=sum(sum(i*i for i in k)*v*v for k,v in T.items())
            H=[sumdict(scale(Y[j],B[i][j]) for j in range(n)) for i in range(n)]
            middle=Q(16,n*n)*sum(times(Y[j],times(H[j],H[j])).get(z,0) for j in range(n))
            cap=Q(96,n*n)*sum(sum(abs(t) for t in row)**2 for row in B)
            ck(0<=var<=dirichlet<=middle<=cap,'exact torus energy, gradient contraction, occupancy upper');qp+=1
        # phases are repeated deliberately. All Fourier transforms are exact.
        for theta in [tuple(i%4 for i in range(n)),tuple(i//2%4 for i in range(n)),(0,)*n]:
            c=[1,0,-1,0]
            I=[Q(sum(K[i][j]*c[(m*(theta[i]-theta[j]))%4] for i,j in product(range(n),repeat=2)),n) for m in range(4)]
            for m in range(-2*n-1,2*n+2):
                B=[[c[(m*(a-b))%4] for b in theta] for a in theta]
                measured=Q(sum(EYY[i][j]*B[i][j] for i,j in product(range(n),repeat=2)),n*n)
                central=Q(sum(map(sum,B)),n*n)
                ck(measured==central+(1-I[m%4])/n,'exact raw one-state Heisenberg correction');ff+=1
            for R in range(3):
                B=[[int(min((x-y)%4,(y-x)%4)<=R) for y in theta] for x in theta]
                corrected=Q(sum(EYY[i][j]*B[i][j] for i,j in product(range(n),repeat=2)),n)-2
                factorial_count=Q(sum(B[i][j] for i,j in product(range(n),repeat=2) if i!=j),n)
                leak=Q(sum(K[i][j]*B[i][j] for i,j in product(range(n),repeat=2)),n)
                ck(corrected==factorial_count-leak,'grouped observable keeps all distinct-index collisions');gcount+=1
            for T in range(1,13):
                tri=sum(Q(T-abs(m),T)*I[m%4] for m in range(1-T,T))
                for start in range(-12,13):
                    trishift=sum(Q(T-abs(m),T)*I[(start+m)%4] for m in range(1-T,T))
                    ck(0<=trishift<=tri,'two-sided all-start Fejer positivity');ql+=1
    return dict(exact_physical_basis_PSD_covariances=qcov,exact_torus_Poincare_full_chain=qp,exact_signed_late_Fejer=ql,
                exact_self_Heisenberg_calibrations=ff,exact_mark_moment_controls=ch,exact_unresolved_floquet_multiplicity_controls=gcount)

def partitions(n):
    if n==0:yield ();return
    for p in partitions(n-1):
        yield p+((n-1,),)
        for i in range(len(p)):yield p[:i]+(p[i]+(n-1,),)+p[i+1:]
def prod(x):
    y=1
    for z in x:y*=z
    return y
def hierarchy():
    count=0;cells=0;mom=0;vals=[]
    for n in (2,3,4):
        for d in range(1,8):
            pp=list(partitions(d))
            for variant in range(4):
                F=[[(((i+2)*(j+3)+i*j*j+variant*(i+4))%7)-3 for j in range(n)] for i in range(d)]
                each=sum(prod(F[i][vec[i]] for i in range(d))*prod(factorial(s) for s in Counter(vec).values()) for vec in product(range(n),repeat=d))
                rhs=0
                for pi in pp:
                    factor=prod(factorial(len(block)-1) for block in pi)
                    for labels in product(range(n),repeat=len(pi)):
                        factor2=prod(F[i][labels[b]] for b,block in enumerate(pi) for i in block)
                        rhs+=factor*factor2
                ck(each==rhs,'all-order independent-exponential moment transform, signed data');count+=1
    for n in range(1,5):
        for h in product(range(5),repeat=n):
            for d in range(1,7):
                ck(sum(c**(2*d-1) for c in h)**d<=sum(c**d for c in h)**(2*d-1),'top-density concentration exponent');cells+=1
    for n in (2,4,8,16,128,1024):
        for order in range(1,7):
            a=[Q(1)]+[Q(0)]*order;t=[Q(1,factorial(i)**2) for i in range(order+1)]
            for j in range(n):a=[sum(a[k-l]*t[l] for l in range(k+1)) for k in range(order+1)]
            x=Q(factorial(order)**2,n**order)*a[order]
            ck(0<x<=factorial(order),'exact normalized flat Fourier coherent moment')
            if order==2:ck(x==2-Q(1,n),'exact finite Porter-Thomas second moment')
            if order==6:vals.append([n,str(x)])
            mom+=1
    return dict(exact_signed_complete_partition_transforms=count,max_order=7,exact_density_exponent_tests=cells,
                exact_Fourier_row_Lindeberg_sanity_controls=mom,examples_sixth_intensity_moment=vals)

def native(n,sval,prime,basis):
    import mpmath as mp
    mp.mp.dps=165;tau=mp.mpf('1e-80');s=mp.mpf(sval);h=pow(2,-1,n);inv=pow(8,-1,n);pi=mp.pi
    w0=[mp.exp(2j*pi*i/n) for i in range(n)]
    M=mp.matrix([[w0[-inv*(3*x*x-2*x*y+3*y*y)%n]/mp.sqrt(n) for y in range(n)] for x in range(n)])
    A=mp.matrix(n);rr=lambda q:(1-mp.cospi(14*q))*(1+mp.cospi(2*q))
    for j in range(n):
        q=mp.mpf(j)/n;A[j,j]+=mp.cospi(14*q)+rr(q)/10+rr(q)*mp.sinpi(2*q)/100-mp.mpf('.1')
        a=mp.mpc(-3,-4)/1000*rr(mp.mpf(j+h)/n);A[j,(j+1)%n]+=a;A[(j+1)%n,j]+=mp.conj(a)
    U=mp.expm(1j*n*tau*A)*M;V=mp.expm(1j*(n*tau+s)*A)*M
    tr=lambda G:sum(G[j,j] for j in range(n))/n
    hs=lambda G:mp.sqrt(mp.re(tr(G.H*G)))
    def diag(G):
        z=mp.exp(mp.mpc(0,'.314159'));_,B=mp.eighe((z*G+mp.conj(z)*G.H)/2)
        D=B.H*G*B;mu=[mp.exp(1j*mp.arg(D[k,k])) for k in range(n)]
        ck(hs(D-mp.diag(mu))<mp.mpf('1e-105'),'literal high-precision spectral resolution')
        return B,mu
    X,mu=diag(U);L,nu=diag(V);L=mp.eye(n) if basis=="coordinate" else L;D=X.H*L;P=mp.matrix([[abs(D[i,j])**2 for j in range(n)] for i in range(n)]);Qm=P*P.T
    z=[mp.exp(2j*pi*i/prime) for i in range(prime)];cov=mp.zeros(n);quart=prime**2;zsum=0
    largest=mp.mpf(0);direct=0
    for a,b in product(range(prime),repeat=2):
        xi=mp.matrix([z[(a*k+b*k*k)%prime] for k in range(n)])
        Z=D*xi;Y=mp.matrix([abs(t)**2 for t in Z]);zsum=max(zsum,abs(sum(Y)-n))
        cov+=Y*Y.T/quart
        if a==0 and b<2:
            psi=L*xi/mp.sqrt(n)
            for m in (-n-1,0,n,2*n+1):
                meas=(psi.H*(U**m)*psi)[0]; spec=sum(Y[j]*mu[j]**m for j in range(n))/n
                largest=max(largest,abs(meas-spec));direct+=1
    for j,l in product(range(n),repeat=2):
        largest=max(largest,abs(cov[j,l]-(1+int(j==l)-Qm[j,l])))
    fs=0
    for m in (-2*n-1,-1,0,1,n-1,n,n+1,2*n):
        Am=U**m;G=L.H*Am*L;J=sum(abs(G[k,k])**2 for k in range(n))/n;central=abs(tr(Am))**2
        intensity=sum(cov[j,l]*mu[j]**m*mu[l]**(-m) for j,l in product(range(n),repeat=2))/n**2
        largest=max(largest,abs(intensity-central-(1-J)/n));fs+=1
    ck(max(largest,zsum)<mp.mpf('1e-100'),'native full phase-measurement comparison')
    wh=0
    if basis=="coordinate":
        for T in (1,2,3,7):
            pd=[U**k for k in range(T)]
            for j,x in product(range(n),repeat=2):
                vec=sum((mu[j]**(-k)*pd[k][:,x] for k in range(T)),mp.zeros(n,1))/T
                tnorm=sum(abs(t)**2 for t in vec)
                cap=(T+2*sum((T-k)*abs(pd[k][x,x]) for k in range(1,T)))/T**2
                ck(P[j,x]-tnorm<mp.mpf('1e-104') and tnorm-cap<mp.mpf('1e-104'),'actual projective eigenstate coordinate Fejer bound')
                wh+=1
    return dict(N=n,preparation_basis=basis,base_tau='1e-80',s=sval,dps=165,coordinate_row_Fejer_tests=wh,exact_quartic_design_size=quart,design_prime=prime,
                evaluated_one_state_returns=direct,Heisenberg_fourth_phase_tests=fs,largest_residual=mp.nstr(largest,6),
                largest_norm_sum_error=mp.nstr(zsum,6),mean_IPR=mp.nstr(tr(Qm),8))

if __name__=='__main__':
    print(json.dumps(dict(exact=controls(),all_order=hierarchy(),
          literal=[native(n,s,p,basis) for basis in ('coordinate','companion') for n,s,p in [(3,'.09',3),(5,'.36',5),(7,'.25',7),(9,'.05',11),(13,'.12',13)]]),indent=2))
