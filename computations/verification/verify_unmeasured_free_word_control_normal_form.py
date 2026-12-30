#!/usr/bin/env python3
"""Finite controls only. Ordinary Python/SciPy. No inferred asymptotic rate from samples."""
import sys
if not __debug__ or sys.flags.optimize:
    raise SystemExit('refuses optimized Python: verification is fail-closed')
import itertools as it
import json, math
from collections import Counter
from fractions import Fraction as F
from random import Random
import numpy as np
import scipy.linalg as la
import scipy.special as sf

out=Counter(); rng=Random(693041)
def ck(truth,key):
    if not truth: raise AssertionError(key)
    out[key]+=1

# Free normal forms and conjugation Gram matrices; enumerate *all* reduced
# words up to length five and test both off-axis and axial controls.
def red(xs):
    s=[]
    for x in xs:
        if s and s[-1]==-x:s.pop()
        else:s.append(x)
    return tuple(s)
def inv(x):return tuple(-j for j in reversed(x))
def up(k):return (1 if k>=0 else -1,)*abs(k)
last=[()]
for ell in range(6):
    if ell:last=[w+(a,) for w in last for a in (-2,-1,1,2) if not w or a!=-w[-1]]
    for w in last:
        for d in (-4,-1,1,3):
            y=red(inv(w)+up(d)+w)
            ys=[red(up(j)+y+up(-j)) for j in range(7)]
            gram=sum(i==j for i in ys for j in ys)
            if any(abs(x)==2 for x in w):
                ck(any(abs(x)==2 for x in y) and len(set(ys))==7 and gram==7,'off_axis_gram_malnormality')
            else:ck(gram==49,'axial_nondecay_countercontrols')

# Integer Gaussian phases. The columns X, the spectator vector, and all
# gram entries are rational. Independent direct vector synthesis checks (5).
def rot(x,k):
    a,b=x;k%=4
    return ((a,b),(-b,a),(-a,-b),(b,-a))[k]
for n in (3,4,5,7):
    for cycle in range(7):
        x=[rng.randrange(1,6) for _ in range(n)];K=sum(z*z for z in x)
        X=[[K*(i==j)-2*x[i]*x[j] for j in range(n)] for i in range(n)] # Householder, scaled K
        eig=[rng.randrange(4) for _ in x]
        for a,L,s in it.product(range(n),(2,3,5,8),(-17,0,13)):
            col=[r[a] for r in X]; ds=[]
            for j in range(L):
                amp=rng.choice([(3,4),(4,-3),(0,5),(0,0),(-5,0)])
                gaus=[rot((v,0),rng.randrange(4)) for v in amp]
                ds.append(gaus)
            coords=[[[0,0] for _ in range(2)] for _ in range(n)]
            for t,row in enumerate(ds):
                for i in range(n):
                    for h,g in enumerate(row):
                        p,q=rot(g,(s+t+1)*(eig[a]-eig[i]))
                        coords[i][h][0]+=col[i]*p;coords[i][h][1]+=col[i]*q
            lhs=sum(p*p+q*q for row in coords for p,q in row) # physical K and spectator 5 omitted
            low=25*L*K*K; scale=10**14; low*=scale
            for d in range(1,L):
                br=bi=0
                for i,c in enumerate(col):
                    p,q=rot((c*c,0),eig[i]*d);br+=p;bi+=q
                # rigorous lower endpoint for |b|, sufficient to prove the test
                low+=50*(L-d)*math.isqrt((br*br+bi*bi)*scale*scale)
            ck(lhs*scale<=low,'integer_complex_row_block_inequality')

# Direct noncommuting chronological products on system x spectator, compared
# with right-to-left interaction products via matrix exponentials. Different
# bases, phases and controls; both the naive reversed order and the wrong
# conjugation offset are independently caught. The telescoping error estimate
# is tested per state on entire blocks and nonempty final partial blocks.
ng=np.random.default_rng(349001)
wrong_order=wrong_offset=0
def herm(d):
    h=ng.normal(size=(d,d))+1j*ng.normal(size=(d,d));h=(h+h.conj().T)/2
    return h/la.norm(h,2)
for n in (3,4,5):
  for ks in (2,3):
    for L in (2,3,4):
      th=ng.uniform(-np.pi,np.pi,n); u=np.diag(np.exp(1j*th));m=3*L+1;T=31; Id=np.eye(n*ks)
      v=la.expm(1j*herm(n)); bu=np.kron(u,np.eye(ks)); bt=bu.conj().T
      a=herm(n); XX=[v,v.conj().T,a]; P=Id.copy();E=Id.copy();E0=Id.copy();bad0=Id.copy();badrev=Id.copy();D=0
      for j in range(m):
        c=herm(ks)@herm(ks);g=herm(ks);b=herm(ks)
        axis=np.kron(u,b)+np.kron(u.conj().T,b);H=axis+np.kron(v,c)+np.kron(v.conj().T,c.conj().T)+np.kron(a,g)
        D=max(D,la.norm(H,2),la.norm(axis,2));p=la.expm(1j*H/T); q=la.expm(1j*axis/T)
        proj=np.linalg.matrix_power(bu,j+1); prev=np.linalg.matrix_power(bu,j)
        P=p@bu@P;inj=proj.conj().T@p@proj
        E=inj@E;E0=q@E0;badrev=badrev@inj;bad0=prev.conj().T@p@prev@bad0
        ck(la.norm(proj.conj().T@P-E,2)<3e-13,'true_chronological_interaction_identity')
        for aa in range(n):
          h=0
          for x in XX:
            col=x[:,aa];pwr=abs(col)**2
            hh=pwr.sum()/L+2/L*sum((1-d/L)*abs(pwr@np.exp(1j*th*d)) for d in range(1,L));h+=math.sqrt(max(hh,0))
          sl=slice(aa*ks,(aa+1)*ks);err=la.norm((E-E0)[:,sl],2)
          k,r=divmod(j+1,L);bound=k*((L/T)*h+math.exp(D*L/T)*(D*L/T)**2)+2*D*r/T
          ck(err<=bound+1e-12,'noncommuting_block_spectator_bound')
      wrong_order+=int(la.norm(E-badrev,2)>1e-6);wrong_offset+=int(la.norm(E-bad0,2)>1e-6)
ck(min(wrong_order,wrong_offset)==18,'all_chronology_orientation_countercontrols')

# Exact physical coupling arithmetic at the literal tau, including signed
# schedules; the two exponentials then combine since the generator is identical.
for n,c in it.product(range(1,10),[F(-9,2),F(-1),F(0),F(3,7),F(27,4)]):
    N=41**n; tau=F(1,10**80)
    ck(N*(tau+c/N**2)==N*tau+c/N,'native_signed_kick_schedule_exact')
# Bare grid direct finite trace and an independent Bessel series; these dates
# are the exact four bare revivals of the physical reference. Error decreases
# with depth; don't expect literal tau=1e-80 evidence at tiny N.
for n in (1,2,3):
  N=41**n;T=5*N//41
  sz=np.zeros(T,dtype=np.int64);sz[0]=1
  for l in range(1,n+1):
      d=5*41**(l-1);sz[::T//d]+=8
  ck(sum(map(int,sz))==N,'exact_physical_bare_grid_marginal')
  for q,s in it.product((11,12,13,14),(0.37,0.8,1.3)):
      c=q*T/N;t=2*s*c
      # Rotation determined from the literal Gaussian-kernel normalized trace:
      # tr(M)=phase for n=1..3, but an arbitrary common bare rotation is enough
      # for the asymptotic limit; test three fixed rotations rather than assume 0.
      for phi in (0.,0.4,1.1):
          obs=sz@np.exp(1j*t*np.cos(phi+2*np.pi*np.arange(T)/T))/N
          def grid(d):
              return np.exp(1j*t*np.cos(phi+2*np.pi*np.arange(d)/d)).mean()
          exact=(np.exp(1j*t*np.cos(phi))+sum(8*(5*41**(l-1))*grid(5*41**(l-1)) for l in range(1,n+1)))/N
          ck(abs(obs-exact)<1e-13,'finite_bare_echo_grid_aggregation')
          # Jacobi-Anger exact grid identity truncated far past tiny tail.
          bess=(np.exp(1j*t*np.cos(phi))+sum(8*(5*41**(l-1))*sum((1j**k)*sf.jv(k,t)*np.exp(1j*k*phi) for k in range(-90,91) if k%(5*41**(l-1))==0) for l in range(1,n+1)))/N
          ck(abs(obs-bess)<2e-13 and 2-2*abs(sf.jv(0,t))>0,'independent_bessel_grid_and_global_phase_separation')
print(json.dumps({'status':'PASS','finite':dict(out),'scope':'finite kernels and countercontrols; not BGS convergence'},sort_keys=True))
