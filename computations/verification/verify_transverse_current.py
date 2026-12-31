"""Checks true collective conditional expectation in independent monomial test groups."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from collections import Counter
from fractions import Fraction as F
import itertools, json, math, random
import numpy as np


def run():
    if not __debug__: raise RuntimeError('unoptimized verification required')
    def ck(x):
        if not x: raise AssertionError('transverse current control')
    rng=random.Random(59935);ct=Counter();maxr=0.;maxt=0.;maxlift=0.; maxdet=0.
    primes=[2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83]
    for N in (5,7,9,11,13,17,19):
        I,J=np.meshgrid(np.arange(N),np.arange(N),indexing='ij')
        x=np.arange(N)/N+np.sqrt(primes[:N])/(12*N*N); w=np.exp(2j*np.pi*x)
        D=N*((x-np.roll(x,1)+.5)%1-.5); h=max(abs(w/np.roll(w,1)-1));ck(abs(np.mean(D)-1)<1e-12 and max(D)-min(D)>.001)
        for s,t in itertools.product((-1,1),repeat=2):
            for z in range(110):
                p,q,r,hz=[rng.randrange(-3,4) for _ in range(4)];M=1+max(abs(v) for v in (p,q,r,hz));det=p*hz-r*q
                A=(I-q)%N;B=(J-hz)%N
                if s==t:mask=((I==A)&(J==B))|((I==B)&(J==A))
                else:mask=((I==A)&(B==J))|((I==J)&(B==A))
                # Dense diagonal phase torus (Kronecker independence of sqrt primes), then the simultaneous cyclic shift.
                def E(X):return sum(np.roll(np.roll(mask*X,u,axis=0),u,axis=1) for u in range(N))/N
                X=w[I]**(s*p)*w[J]**(t*r)
                T1=E(s*D[I]*X);T2=E(t*D[J]*X)
                a=E(X);ua=E(w[I]**s*w[J]**t/(w[A]**s*w[B]**t)*X);va=E(np.roll(np.roll(X,1,axis=0),1,axis=1))
                ck(max(np.max(abs(a-ua)),np.max(abs(a-va)))<1.6e-14);ct['exact_collective_twirl_invariances']+=2
                # Conjugating one localized diagonal operator by shift^j is exactly equivalent to moving both indices.
                j=rng.randrange(-4,5);lift=E(s*np.roll(D,j)[I]*X);cyclic=E(s*D[I]*np.roll(np.roll(X,-j,axis=0),-j,axis=1));err=float(max(abs(lift-cyclic).flat));maxlift=max(maxlift,err);ck(err<2e-14)
                R1=p*T1+r*T2;R2=q*T1+hz*T2;rv=max(float(max(abs(R1).flat)),float(max(abs(R2).flat)));rr=rv/(M**3*N*h*h)
                ck(rr<=4);maxr=max(maxr,rr);ct['signed_uncentered_Ward_rows']+=2
                if det:
                    ck(max(abs(det*T1-(hz*R1-r*R2)).flat)<2e-14 and max(abs(det*T2-(-q*R1+p*R2)).flat)<2e-14)
                    u=max(float(np.max(abs(T1))),float(np.max(abs(T2))));maxt=max(maxt,u);ct['transverse_word_models']+=1;ct['nonzero_finite_transverse_T']+=u>1e-10
                else:ct['collinear_nonzero_examples']+=max(float(np.max(abs(T1))),float(np.max(abs(T2))))>.05
    for M in range(1,32):
        prim=Counter()
        for x,y in itertools.product(range(-M,M+1),repeat=2):
            if x==y==0:continue
            g=math.gcd(x,y);v=(x//g,y//g);v=v if v[0]>0 or (v[0]==0 and v[1]>0) else (-v[0],-v[1]);prim[v]+=1
        col=2*((2*M+1)**2)-1+sum(n*n for n in prim.values());ck(col<=100*M*M*(1+math.log(2*M)));ct['exact_collinear_counts']+=1
        if M<=4:
            pairs=list(itertools.product(range(-M,M+1),repeat=2));check=sum(x*v==y*u for (x,y),(u,v) in itertools.product(pairs,repeat=2));ck(check==col);ct['brute_frequency_pairs']+=len(pairs)**2
    ck(ct['nonzero_finite_transverse_T']>0 and ct['collinear_nonzero_examples']>0)
    print(json.dumps({'checks':dict(sorted(ct.items())),'max_scaled_Ward_residual':round(maxr,12),'max_nontrivial_finite_transverse_T':round(maxt,12),'max_lift_error':round(maxlift,15)},sort_keys=True,indent=2))
if __name__=='__main__':run()
