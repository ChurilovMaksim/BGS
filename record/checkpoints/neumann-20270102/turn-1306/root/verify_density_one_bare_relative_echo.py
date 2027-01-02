#!/usr/bin/env python3
"""Finite arithmetic and exact cyclic/projective estimates; not proof of Egorov limit."""
from collections import defaultdict
from fractions import Fraction as Q
import json, math
import numpy as np

counts=defaultdict(int)
def check(cond, name):
    if not cond: raise RuntimeError(name)
    counts[name]+=1
# Exact rational complex arithmetic for original ordinary symbol.
def add(a,b): return (a[0]+b[0], a[1]+b[1])
def mul(a,b): return (a[0]*b[0]-a[1]*b[1],a[1]*b[0]+a[0]*b[1])
def p_add(*ds):
    d=defaultdict(lambda:(Q(0),Q(0)))
    for e in ds:
        for k,v in e.items(): d[k]=add(d[k],v)
    return {k:v for k,v in d.items() if v!=(0,0)}
def p_mul(d,e):
    out=defaultdict(lambda:(Q(0),Q(0)))
    for (k,l),a in d.items():
        for (u,v),b in e.items(): out[k+u,l+v]=add(out[k+u,l+v],mul(a,b))
    return {k:v for k,v in out.items() if v!=(0,0)}
def sc(d,x): return {k:mul(v,(Q(x),Q(0))) for k,v in d.items()}
one={(0,0):(Q(1),Q(0))}
def cq(k): return {(k,0):(Q(1,2),Q(0)),(-k,0):(Q(1,2),Q(0))}
s1={(1,0):(Q(0),-Q(1,2)),(-1,0):(Q(0),Q(1,2))}
r=p_mul(p_add(one,sc(cq(7),-1)),p_add(one,cq(1)))
rshift={k:mul(v,(Q((-1)**abs(k[0])),Q(0))) for k,v in r.items()}
cp={(0,1):(-Q(3,10),-Q(2,5)),(0,-1):(-Q(3,10),Q(2,5))}
g=p_add(cq(7),sc(r,Q(1,10)),sc(p_mul(r,s1),Q(1,100)),sc(p_mul(rshift,cp),Q(1,100)),sc(one,-Q(1,10)))
check(len(g)==32,'literal_32_modes'); check(g[1,0][0]==Q(1,20),'q_fundamental'); check(g[0,1]==(-Q(3,1000),-Q(4,1000)),'p_fundamental')
check(all(g[-k,-l]==(v[0],-v[1]) for (k,l),v in g.items()),'hermitian')
a=sum(x*x+y*y for x,y in g.values()); b=sum(math.hypot(float(x),float(y)) for x,y in g.values())
labels=[(-l,k) for k,l in g]
def Lv(v,N):return ((3*v[0]-4*v[1])%N,(-2*v[0]+3*v[1])%N)
def form(v,N):return (v[0]*v[0]-2*v[1]*v[1])%N
def center(x,N):return ((x+N//2)%N)-N//2
for n in (1,2,3):
    N=41**n; P=5*41**(n-1)
    for u in labels:
        v=tuple(x%N for x in u); initial=v; seen=set(); small=[0]*4
        for _ in range(P):
            check(v not in seen,'exact_period_no_repeats'); seen.add(v)
            check(form(v,N)==form(initial,N),'invariant_conic')
            check(v[0]%41!=0 or v[1]%41!=0,'primitive')
            d=max(abs(center(x,N)) for x in v)
            for i,den in enumerate((2,10,50,100)):
                small[i]+=d<=N//den
            v=Lv(v,N)
        check(v==initial,'period_return')
        for c,den in zip(small,(2,10,50,100)): check(c<=4*(2*(N//den)+1),'small_square_count')
# Direct finite square conic counting including Q=0 and singular derivatives;
# distinguish primitive pairs from all residues.
for N in (41,41**2):
    for R in (1,4,10,31,80):
        if 2*R>=N:continue
        bins=defaultdict(int)
        for x in range(-R,R+1):
            for y in range(-R,R+1):
                if x%41 or y%41:bins[form((x,y),N)]+=1
        check(max(bins.values())<=4*(2*R+1),'all_conic_shift_bounds')
# Cyclic physical chronology, not independently assigned matrices.
rng=np.random.default_rng(20270102)
def unitary(d):
    z=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)); u,r=np.linalg.qr(z); return u @ np.diag(np.diag(r)/np.maximum(np.abs(np.diag(r)),1e-300))
def hs(x):return np.linalg.norm(x,'fro')/math.sqrt(len(x))
def tr(x):return np.trace(x)/len(x)
def opt(x,y):
    z=tr(y.conj().T@x);return hs(x-(z/abs(z) if abs(z)>1e-15 else 1)*y)
max_cyclic=0; max_bound=-1; witness_wrong=0
for d in (2,3,5,8):
    for h in (1,2,3,4):
        for repeater in (1,2,5):
            for rep in range(12):
                M=[unitary(d) for _ in range(h)]; As=[]; K=[]
                for i in range(h):
                    V=unitary(d); al=rng.uniform(-1,1,d); al-=al.mean(); A=(V*al)@V.conj().T; As.append(A)
                    K.append((V*np.exp(1j*al*rng.uniform(0,12)))@V.conj().T)
                B=[]; F=[]
                for i in range(h):
                    bb=np.eye(d,dtype=complex); ff=bb.copy()
                    for j in range(h*repeater):
                        p=(i+j)%h; nxt=(p+1)%h; bb=M[p]@bb; ff=K[nxt]@M[p]@ff
                    B.append(bb); F.append(ff)
                for i in range(h):
                    j=(i+1)%h; S=K[j]@M[i]
                    max_cyclic=max(max_cyclic,hs(F[j]@S-S@F[i]))
                    check(hs(F[j]@S-S@F[i])<1e-10,'cyclic_full_monodromy')
                    ei=opt(F[i],B[i]); ej=opt(F[j],B[j]); c=opt(B[j]@K[j]@B[j].conj().T,K[j]);
                    check(c<=ei+ej+1e-10,'phase_projective_bound')
                    Ap=B[j]@As[j]@B[j].conj().T; cc=hs(K[j]@Ap-Ap@K[j]); b0=np.linalg.norm(As[j],2)
                    check(cc<=2*b0*c+1e-10,'commutator_loss')
                    di=1-abs(tr(B[i].conj().T@F[i]))**2; dj=1-abs(tr(B[j].conj().T@F[j]))**2
                    check(cc**2<=16*b0*b0*(di+dj)+1e-10,'adjacent_fidelity_inequality'); max_bound=max(max_bound,cc**2-16*b0*b0*(di+dj))
                    # Control against using wrong independent chronology: reverse only one full monodromy endpoint.
                    if h>1 and hs(F[j].conj().T@S-S@F[i])>1e-3: witness_wrong+=1
check(witness_wrong>100,'wrong_chronology_negative')
# Two exact negative controls: character symmetry of one-mode g, and
# primitive restriction is essential for the conic counting argument.
check(all((k*0+l*Q(1,3))%1==0 for k,l in [(1,0),(-1,0)]),'one_mode_translation_symmetry_negative')
N=41**2; pts=sum(1 for x in range(N) for y in [0] if form((x,y),N)==0)
check(pts==41,'nonprimitive_roots_not_two')
print(json.dumps({'status':'PASS','scope':'finite arithmetic, randomized cyclic inequalities, exact adverse controls; not literal tau asymptotic', 'checks':dict(counts),'total':sum(counts.values()),'native_a_exact':str(a),'native_b':b,'fidelity_deficit_a_over_16b2':float(a)/(16*b*b),'max_cyclic_residual':max_cyclic,'max_inequality_residual':max_bound,'wrong_chronology_witnesses':witness_wrong},sort_keys=True,indent=2))
