#!/usr/bin/env python3
"""Exact phase matching and literal all-clock closure; no statistical BGS extrapolation."""
from fractions import Fraction as Q
from itertools import product,combinations
from math import factorial
from collections import defaultdict
import json

def ck(p,t):
    if not p:raise ArithmeticError(t)
def mul(P,R):
    v=defaultdict(Q)
    for n,z in P.items():
        for m,w in R.items():v[tuple(a+b for a,b in zip(n,m))]+=z*w
    return {n:z for n,z in v.items() if z}
def mat(A,B):return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]
def tr(A):return sum(row[i] for i,row in enumerate(A))
def exact():
    second=third=fourth=pop=0
    for N in range(2,6):
        zer=(0,)*N
        for b in range(17):
            A=[[Q((i*j+(i+j+3)*(b+1)+b*b)%7-3,3) if i!=j else 0 for j in range(N)] for i in range(N)]
            P={tuple(int(k==j)-int(k==i) for k in range(N)):A[i][j] for i,j in product(range(N),repeat=2) if i!=j and A[i][j]}
            pp=mul(P,P);p3=mul(pp,P);p4=mul(pp,pp);A2=mat(A,A);A3=mat(A2,A);A4=mat(A2,A2)
            v=pp.get(zer,0);ck(v==tr(A2),'exact native-form second phase contraction');second+=1
            ck(p3.get(zer,0)==2*tr(A3),'signed third contraction 2TrH^3');third+=1
            # Additional connected graph guard, not needed by the characteristic proof.
            cumul=p4.get(zer,0)-3*v**2
            q4=6*tr(A4)-12*sum(A2[i][i]**2 for i in range(N))+3*sum(x**4 for row in A for x in row)
            ck(cumul==q4,'connected closed four-edge configurations');fourth+=1
    for N in range(2,10):
        for v in range(4):
            w=[Q((i*i+i*v)%7-3,3) for i in range(N)]
            mean=sum(w)/N;J=sum(t*t for t in w)/N
            for k in range(1,N+1):
                vals=[sum(w[i] for i in take)/k for take in combinations(range(N),k)]
                e=sum((z-mean)**2 for z in vals)/len(vals)
                ck(e==Q(N-k,k*(N-1))*(J-mean**2),'finite-population all-coordinates variance');pop+=1
    return dict(exact_second_phase_contractions=second,exact_signed_cubic_contractions=third,exact_connected_fourth_extra_checks=fourth,exact_coordinate_sample_budget_tests=pop)

def quartet(N,prime):
    # Prove/enumerate the pair matching that underlies the finite phase quadrature.
    return sum(int((i+j-k-l)%prime==0 and (i*i+j*j-k*k-l*l)%prime==0) for i,j,k,l in product(range(N),repeat=4))

def true(n,prime):
    import mpmath as mp
    mp.mp.dps=165;tau=mp.mpf('1e-80');pi=mp.pi;h=pow(2,-1,n);inv=pow(8,-1,n);I=mp.eye(n)
    om=[mp.exp(2j*pi*i/n) for i in range(n)]
    M=mp.matrix([[om[-inv*(3*x*x-2*x*y+3*y*y)%n]/mp.sqrt(n) for y in range(n)] for x in range(n)])
    A=mp.matrix(n);rr=lambda q:(1-mp.cospi(14*q))*(1+mp.cospi(2*q))
    for j in range(n):
        q=mp.mpf(j)/n;A[j,j]+=mp.cospi(14*q)+rr(q)/10+rr(q)*mp.sinpi(2*q)/100-mp.mpf('.1')
        a=mp.mpc(-3,-4)/1000*rr(mp.mpf(j+h)/n);A[j,(j+1)%n]+=a;A[(j+1)%n,j]+=mp.conj(a)
    U=mp.expm(1j*n*tau*A)*M;trn=lambda G:sum(G[i,i] for i in range(n))/n
    clocks=[-2*n,-n-2,-n,-2,-1,0,1,2,n,n+1,2*n,2*n+1]
    pw={m:U**m for m in set(clocks)|set([m+h for m in clocks for h in (-1,1,2)])|set(range(6))}
    D=lambda G:mp.diag([G[i,i] for i in range(n)])
    B={m:G-D(G) for m,G in pw.items()};p={m:trn(G) for m,G in pw.items()}
    J={m:mp.re(trn(D(G).H*D(G))) for m,G in pw.items()}
    q=[mp.exp(2j*pi*i/prime) for i in range(prime)];cov={(h,m):mp.mpc(0) for h in (-1,1,2) for m in clocks}
    err=mp.mpf(0);gram=0;edge=0
    for a,b in product(range(prime),repeat=2):
        xi=mp.matrix([q[(a*i+b*i*i)%prime] for i in range(n)])
        vals={m:(xi.H*G*xi)[0]/n for m,G in pw.items() if m in clocks}
        for h,m in cov:cov[h,m]+=(vals[h]-p[h])*vals[m]*n/prime**2
    for (h,m),res in cov.items():
        K=trn(B[h]*B[m]);missing=trn(D(pw[h])*D(pw[m]))
        err=max(err,abs(K-res),abs(p[m+h]-K-missing))
        cap=max(abs(pw[h][i,i]) for i in range(n))**2*J[m]
        ck(abs(missing)**2<cap+mp.mpf('1e-145'),'squared native short-long diagonal residual');edge+=1
    for H in (2,3,5):
        rowbound=1+2*sum(abs(p[d]) for d in range(1,H))
        for start in (-n-1,n,2*n+1):
            mids=[U**(start+d) for d in range(H)]
            for variant in ('diagonal','offset1','signed','dense-sharp'):
                if variant=='dense-sharp':X=mp.sqrt(mp.mpf(H)/n)*U**(-start)
                else:
                    X=mp.matrix([[U[x,y]*(int(x==y) if variant=='diagonal' else int((x-y)%n==1) if variant=='offset1' else (-1)**(x+y)*int((x+3*y)%4==0)) for y in range(n)] for x in range(n)])
                F=n*mp.re(trn(X.H*X));actual=n*sum(abs(trn(X*G))**2 for G in mids)
                ck(actual<=rowbound*F+mp.mpf('1e-143'),'native all-start Frobenius frame for sparse and dense closures')
                if variant=='dense-sharp':ck(abs(n/H*abs(trn(X*mids[0]))**2-1)<mp.mpf('1e-14'),'sharp all-start unrestricted-Frobenius block at its first clock')
                gram+=1
    ck(err<mp.mpf('1e-138'),'native signed prepared covariance quadrature')
    count=quartet(n,prime);ck(count==2*n*n-n,'exact Sidon two-pair count')
    return dict(N=n,base_tau='1e-80',dps=165,quartic_state_count=prime**2,exact_Sidon_matches=count,signed_true_covariance_checks=edge,
                all_start_sparse_dense_frame=gram,max_residual=mp.nstr(err,6))

def cf():
    import mpmath as mp
    mp.mp.dps=80;rows=[];maxscaled=0;quad=0
    for sign in (-1,1):
        a,b,c=mp.mpf('.7'),mp.mpf('.45'),sign*mp.mpf('.6')
        v=2*(a*a+b*b+c*c)/3;sk=2*a*b*c
        for N in (3,6,12,24,48,96,192,384,1536,6144,24576):
            u=[2*t/mp.sqrt(N) for t in (a,b,c)]
            # Exact two-angle Fourier contraction on a triangle, raised to N/3 independent copies.
            S=mp.fprod(mp.besselj(0,x) for x in u)
            for k in range(1,23):S+=2*1j**(3*k)*mp.fprod(mp.besselj(k,x) for x in u)
            prodv=mp.fprod(abs(x/2) for x in u);tail=2*mp.exp(sum(x*x/4 for x in u))*prodv**23/mp.factorial(23)**3/(1-prodv/24**3)
            ck(tail*N<mp.mpf('1e-70'),'rigorous Bessel truncation beyond working bound')
            characteristic=S**(N//3);real0=mp.exp(-v/2);approx=real0*(1-1j*sk/(3*mp.sqrt(N)))
            normed=N*abs(characteristic-approx);maxscaled=max(maxscaled,normed)
            scaledimag=mp.sqrt(N)*mp.im(characteristic)
            ck(normed<mp.mpf('.25') and abs(scaledimag+real0*sk/3)<1/N,'signed first correction including 1/N remainder scale')
            if N in (3,384,24576):rows.append([N,sign,mp.nstr(scaledimag,13),mp.nstr(-real0*sk/3,13)])
            quad+=1
    return dict(disjoint_literal_triangle_characteristic_controls=quad,max_N_times_remainder=mp.nstr(maxscaled,11),sign_margin_controls=rows)

if __name__=='__main__':print(json.dumps(dict(exact=exact(),native=[true(n,p) for n,p in [(3,3),(5,5),(7,7),(9,11),(13,13)]],cubic=cf()),indent=2))
