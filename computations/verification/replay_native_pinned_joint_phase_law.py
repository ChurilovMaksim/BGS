#!/usr/bin/env python3
"""Portable exact verification of literal fixed-coupling high-dimensional phase exclusion.
Needs Python/SymPy/mpmath and C++17 for the input; neither fpylll nor reduction heuristics needed.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as Q
from pathlib import Path
from math import isqrt, comb, factorial
from hashlib import sha256
import json,mpmath as mp,sympy as sp
from replay_native_joint_action_integral_lift import calc
from native_joint_action_directed_intervals import directed
from replay_native_joint_action_collocation import calc as alternate
HERE=Path(__file__).parent

def ck(v,s):
    if not v:raise ArithmeticError(s)
def digest(x):return sha256(json.dumps(x,separators=(',',':')).encode()).hexdigest()
def gram_minors(A):
    n=len(A);prev=1;D=[];A=[r[:] for r in A]
    for k in range(n):
        x=A[k][k];ck(x>0,'positive Gram leading minor');D.append(x)
        for i in range(k+1,n):
            v=A[i][k]
            for j in range(i,n):
                b=x*A[i][j]-v*A[k][j];a,z=divmod(b,prev);ck(z==0,'fraction-free leading minor exact division');A[i][j]=a;A[j][i]=a
        prev=x
    return D

def cert(U,a,H):
    n=len(a);ck(len(U)==n and all(len(r)==n for r in U),'square unimodular-coordinate candidate');R=[r+[sum(x*y for x,y in zip(r,a))] for r in U];G=[[sum(x*y for x,y in zip(u,v)) for v in R] for u in R];M=gram_minors(G);ck(M[-1]==1+sum(x*x for x in a),'det(U)^2 =1 because det Gram = det(I+aa^T)');J=min(Q(x,y) for x,y in zip(M,[1]+M[:-1]));h=isqrt((J.numerator-1)//(5*J.denominator));ck(h==H and 5*h*h<J<=5*(h+1)**2,'precise certified l1 exclusion radius');return dict(n=n,lattice_coordinate_sha256=digest(U),gram_minors_sha256=digest([str(v) for v in M]),full_gram_equals_one_plus_integer_frequency_norm_squared=True,minimum_GS_squared_numerator=str(J.numerator),minimum_GS_squared_denominator=str(J.denominator),l1_exclusion_through=str(h))
def held(raw):
    ck(len(raw['primes_root8_root28'])==27,'all twenty-seven CRT split primes');J=22;R=[]
    for p in (7340033,998244353):
        g=int(sp.primitive_root(p));t8=pow(g,(p-1)//8,p);t28=pow(g,(p-1)//28,p);ck(p not in {a for a,_,_ in raw['primes_root8_root28']},'holdout prime disjoint from reconstruction');c=0
        for m,t in ((2,t8),(3,t28)):
            h=alternate(p,t,J,m);xi=(t+pow(t,-1,p))%p
            for i,z in enumerate(h['primitive_representative_order']):
                A=[r[i+1] for r in raw['second']] if m==2 else raw['third'][i]['jets'];ck(m==2 or tuple(raw['third'][i]['z'])==z,'primitive natural site ordering')
                vals=[sum(v*pow(xi,k,p) for k,v in enumerate(r[:-1]))*pow(r[-1],-1,p)%p for r in A];ck(vals==h['natural_jets'][i],'held-out collocation agrees with every reconstructed coefficient');c+=len(A)
        R.append([p,c])
    return R

def bounded_test():
    D=230;B=[[comb(n,k)**2 for k in range(n+1)] for n in range(D+1)];M=[1]+[0]*D
    for w in [9]*64+[4]:
        v=[w**k for k in range(D+1)];M=[sum(B[n][k]*v[k]*M[n-k] for k in range(n+1)) for n in range(D+1)]
    ck(M[1]==580 and Q(M[2],196**2)==Q(41725,2401) and Q(M[3],196**3)==Q(364705,2401),'walk lower degrees from original 64+1 weights');T=[Q(((-1)**n)*M[n],588**n*factorial(n)) for n in range(D+1)];lo=sum(T[:-1]);hi=sum(T);mp.mp.dps=75;Z=mp.mpf('1.5')*mp.quad(lambda r:r*mp.exp(-3*r*r/4)*mp.besselj(0,r/7)*mp.besselj(0,3*r/14)**64,[0,1,2,4,8,12,16,24]);ev=lambda q:mp.mpf(q.numerator)/q.denominator;ck(ev(lo)-mp.mpf('1e-68')<Z<ev(hi)+mp.mpf('1e-68'),'independent Gaussian–Bessel transform sanity check');return lo,hi,mp.nstr(Z,55)

def run():
    raw=calc(22);altern=held(raw);v=directed(raw,1600,22);C=json.loads((HERE.parent.parent/'evidence'/'executions'/'20261211'/'native-literal-joint-clock'/'native_literal_joint_phase_lattice_certificates.json').read_text());result={};H={}
    for tag in ('joint','third_relative'):
        a=list(map(int,v['vectors'][tag]['rows']));H[tag]=int(C[tag]['certified_height']);res=cert(C[tag]['unimodular_integer_rows'],a,H[tag]);res['integer_frequency_vector_sha256']=digest(list(map(str,a)));res['max_certified_rounding_error']=v['vectors'][tag]['max_verified_error'];result[tag]=res
    J=H['joint'];T=H['third_relative'];K=J//146;Kt=T//128;delta=Q(1,10**69);rawW=Q(560,K)+delta;anch=Q(5520,K)+delta;w3=Q(3810,Kt)+delta;comp=Q(140,Kt)+delta;D=T//2;n=D//16;eps=Q(25**16,31*24**31);cdf=34300*Q(24,n)+2*eps+175*delta
    ck(rawW<Q(1,10**16) and anch<Q(1,10**15) and w3<Q(4,10**19) and comp<Q(13,10**21) and cdf<Q(2,10**17),'named success distances');ck(112*33*J<10**80 and 112*40*T<10**80,'no nonzero angular wraparound on fixed odd residues');lo,hi,z=bounded_test();true_lo=lo-w3/3;true_hi=hi+w3/3;ck(Q(502460832169513,10**15)<true_lo<=true_hi<Q(502460832169516,10**15),'actual physical bounded cubic trace observable');return dict(physical_tau='1e-80',decimal_action_over_tau_precision=1600,high_exact_jet_input_sha256=digest(raw),CRT_prime_count=27,independent_holdouts=altern,controlled_roots_per_high_order=72,high_derivative_orders=23,exact_lattice_certificates=result,distance_upper_decimals={k:mp.nstr(mp.mpf(x.numerator)/x.denominator,20) for k,x in dict(raw_trace_triple_W1=rawW,anchored_pair_W1=anch,third_clock_energy_W1=w3,third_anchored_complex_W1=comp,third_energy_Kolmogorov=cdf).items()},uniform_joint_total_moment_degree=str(J//33),third_bounded_test=dict(name='exp(-|Tr U^3|²/3)',strict_lower='0.502460832169513',strict_upper='0.502460832169516',flat_walk_taylor_width=str(hi-lo),independent_walk_bessel_sanity=z,haar_large_dimension='1/2'))
if __name__=='__main__':print(json.dumps(run(),indent=2))
