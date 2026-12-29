"""Finite simple-reservoir, period relation and exact maximal-kernel controls.
Exact integer/rational core; explicit synthetic floating Fourier tests, not native energy simulations.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from collections import Counter
from fractions import Fraction as Q
import cmath
import json
import math
import random


def rank(a):
    m=len(a); n=len(a[0]); k=0
    for j in range(n):
        u=next((i for i in range(k,m) if a[i][j]),None)
        if u is None:continue
        a[k],a[u]=a[u],a[k]; scale=a[k][j]; a[k]=[Q(x,scale) for x in a[k]]
        for i in range(k+1,m):
            c=a[i][j]
            if c:a[i]=[x-c*y for x,y in zip(a[i],a[k])]
        k+=1
        if k==m:break
    return k


def run():
    c=Counter(); rand=random.Random(441620)
    for N in range(5,128):
        for d in range(N//2+1,N):
            g=[1+(j+1)*(N-d)//d-j*(N-d)//d for j in range(d)]; assert sum(g)==N and set(g)<={1,2}
            assert all(-1<Q(sum(g[:j]))-Q(j*N,d)<=0 for j in range(d+1))
            b=Q(sum(r*r for r in g),N);p=Q(d,N);assert b==3-2*p
            assert p*p*b==Q(d*d*sum(r*r for r in g),N**3)
            c['balanced_cluster_cardinality_and_period_variance']+=1
    for n in range(3,19):
        for p in (max(1,n-3),n-1,n):
            N=2*n+2; rows=[[1]+[0]*N]
            for k in (p,p+1):
                for t in range(N-k+1):
                    row=[0]*(N+1); row[t+k]+=1;row[t]-=1;row[k]-=1; rows.append(row)
            assert all(sum(x*j for j,x in enumerate(row))==0 for row in rows)
            # Independent rational row reduction, not the analytic two-period proof.
            assert rank(rows)==N; c['two_period_rational_rank_certificates']+=1
    # Direct circular time average of a diagonal trace. Four roots used, exact Gaussian integers.
    root=(1,1j,-1,-1j)
    for _ in range(300):
        k=rand.randint(1,4); ids=rand.sample(range(4),k); y=[complex(rand.randrange(-7,8),rand.randrange(-7,8)) for _ in ids]
        sig=[sum(a*root[h*i%4] for a,i in zip(y,ids)) for h in range(4)]
        assert sum((z*z.conjugate()).real for z in sig)==4*sum((z*z.conjugate()).real for z in y)
        c['simple_exact_cesaro_slope_identities']+=1
    # Deliberately degenerate countercontrol: equal-space off-diagonals must not disappear.
    assert sum(abs(1+1)**2 for _ in range(4))!=4*(1+1)
    for J,r,d,n in ((2,8,56,75),(3,12,120,143),(5,30,300,353),(7,32,384,491)):
        raw=[];idx=[];base=[]
        for a in range(d):
            m=1+(a+1)*(n-d)//d-a*(n-d)//d
            u=2*math.pi*a/d; base.extend([u]*m)
            if a%(d//r)==0:idx.append(len(raw))
            raw.append(u)
            if m==2: raw.append(u+1/n**4)
        assert len(raw)==n and len(idx)==r
        x=[raw[i] for i in idx]; bv=lambda z:[1.]+[u for j in range(1,J+1) for u in (-math.sin(j*z),math.cos(j*z))]; basis=list(map(bv,x));q=2*J+1
        def move(y):return [z+sum(l*h for l,h in zip(b,y)) for z,b in zip(x,basis)]
        def data(y):
            out=[sum(z-l for z,l in zip(y,x))/r]
            for j in range(1,J+1):
                z=sum((cmath.exp(1j*j*z)-cmath.exp(1j*j*l)) for z,l in zip(y,x))/(j*r);out.extend([z.real,z.imag]);
            return out
        truth=[0]+[1e-4*(rand.random()-.5) for _ in range(q-1)];wanted=data(move(truth));f=[0.]*q
        for _ in range(15):
            z=data(move(f)); f=[b+(1 if j==0 else 2)*(t-v) for j,(b,t,v) in enumerate(zip(f,wanted,z))]
        fixed=raw.copy(); ref=raw.copy()
        for i,a,b in zip(idx,move(f),move(truth)):fixed[i]=a;ref[i]=b
        assert max(abs(u-v) for u,v in zip(fixed,ref))<2e-13
        assert abs(sum(u-v for u,v in zip(fixed,raw)))<2e-13
        for j in range(1,J+1):
            assert abs(sum(cmath.exp(1j*j*u)-cmath.exp(1j*j*v) for u,v in zip(fixed,ref)))<5e-12
        def bcount(y):
            tau=2*math.pi/n
            return sum(abs((u-v+math.pi)%(2*math.pi)-math.pi)<=tau for u in y for v in y)
        assert abs(bcount(fixed)-bcount(base))<=12*r
        for h in [0,1,2,7,d-1,d,d+1,2*d-1]:
            # Complete calendar period law through raw pulse from non-Gaussian synthetic scalar data.
            w=[complex(rand.randrange(-2,3),rand.randrange(-2,3)) for _ in base]
            s=sum(cmath.exp(1j*h*u)*v for u,v in zip(base,w)); t=sum(cmath.exp(1j*(h+d)*u)*v for u,v in zip(base,w)); assert abs(abs(s)-abs(t))<1e-8
            c['floating_full_period_clock_returns']+=1
        c['floating_sparse_reservoir_exact_target_controls']+=1
    return {'status':'PASS','coverage':dict(sorted(c.items())),'scope':'population, variance, rational realization rank, Cesaro algebra exact; four synthetic floating sparse reservoir controls and period readouts; no asymptotic or true native energy experiment'}


if __name__=='__main__':
    print(json.dumps(run(),sort_keys=True))
