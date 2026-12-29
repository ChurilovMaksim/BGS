"""Finite rounded-measurement checks; matrix experiments are numerical, laws/controls tagged."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import sys
if not __debug__: raise SystemExit('ERROR: optimization disables this verification')
import itertools as it, math, json, numpy as np
from fractions import Fraction as F
import random
rng=np.random.default_rng(202612291); rr=random.Random(31020); C={}
def inc(k):C[k]=C.get(k,0)+1
# Exact scalar transport and optimal-decoder relations for ragged tables incl zero marginals.
for v in it.product(range(4),repeat=6):
    n=sum(v)
    if not n:continue
    rows=[v[:3],v[3:]];cols=list(zip(*rows))
    losses=[]
    for T in (rows,cols):
        g=sum((sum(row)-F(sum(x*x for x in row),sum(row))) for row in T if sum(row))/n
        err=1-F(sum(max(row) for row in T),n)
        assert err<=g<=2*err
        losses.append(g)
    matched=sum(v[3*i+j] for i,j in it.product(range(2),range(3)) if 2*v[3*i+j]>max(sum(rows[i]),sum(cols[j])))
    assert 1-F(matched,n)<=2*sum(losses);inc('exact_decoder_tables')
# Fractional selections: deterministic complete integer POVM spectra in diagonal states;
# check top-N trace-budget independent of eigendirection and ways of distributing spectra.
for den in (2,3,7,10,19):
    for n in range(1,13):
        for k in range(1,7):
            spectra=[]
            for col in range(n):
                weights=[0]*k
                for _ in range(den):weights[rr.randrange(k)]+=1
                spectra.extend([F(z,den) for z in weights])
            top=sum(sorted(spectra,reverse=True)[:n]);assert sum(spectra)==n
            assert sum(z*z for z in spectra)<=top and top<=n;inc('exact_spectral_selection')
def haar(n):
    z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));q,r=np.linalg.qr(z);return q*(np.diag(r)/np.abs(np.diag(r))).conj()
def pvm(n,m,U):
    rows=[[] for i in range(m)]
    for j in range(n):rows[j%m].append(j)
    return [U[:,s]@U[:,s].conj().T for s in rows]
def povm(n,m):
    z=rng.normal(size=(n*m,n))+1j*rng.normal(size=(n*m,n));V=np.linalg.qr(z)[0]
    return [x.conj().T@x for x in np.array_split(V,m)]
def round_top(E):
    n=len(E[0]); m=len(E); evs=[];sq=[]
    for i,e in enumerate(E):
        v,B=np.linalg.eigh(e);assert v.min()>-1e-12 and v.max()<1+1e-12
        v=np.maximum(v,0);sq.append((B*np.sqrt(v))@B.conj().T)
        for ii,x in enumerate(v):evs.append((x,i,B[:,ii]))
    # Add deterministic random tie keys to exercise non-full-rank completions.
    order=sorted([(round(float(x[0]),14),rr.random(),h) for h,x in enumerate(evs)],reverse=True)
    ids=[u[2] for u in order[:n]];T=np.column_stack([np.sqrt(evs[h][0])*evs[h][2] for h in ids]);S=np.linalg.norm(T)**2
    X,s,Y=np.linalg.svd(T);V=X@Y;P=[]
    for i in range(m):
        ix=[j for j,h in enumerate(ids) if evs[h][1]==i];U=V[:,ix];P.append(U@U.conj().T)
    alpha=1-sum(np.linalg.norm(e)**2 for e in E)/n
    assert np.linalg.norm(sum(P)-np.eye(n))<1e-9 and n-S<=n*alpha+1e-9
    assert np.linalg.norm(V-T)**2<=n-S+1e-9
    assert sum(np.linalg.norm(s-q)**2 for s,q in zip(sq,P))<=4*n*alpha+1e-9
    assert sum(np.sum(np.abs(np.linalg.eigvalsh(e-q))) for e,q in zip(E,P))/n<=alpha+2*np.sqrt(max(0,alpha))+1e-9
    if np.min(s)<1e-10:inc('singular_polar')
    return np.array(sq),np.array(P),max(0,alpha)
def check(E,F,W):
    n=len(W);X,P,a=round_top(E);Y,Q,b=round_top(F)
    A=np.array([[y@W@x for y in Y] for x in X])/math.sqrt(n)
    B=np.array([[q@W@p for q in Q] for p in P])/math.sqrt(n)
    p=np.sum(np.abs(A)**2,axis=(2,3));v=np.sum(np.abs(B)**2,axis=(2,3))
    def g(p):return 1-sum(np.sum(np.divide(z*z,z.sum(axis=1)[:,None],out=np.zeros_like(z),where=z.sum(axis=1)[:,None]>1e-17)) for z in (p,p.T))/2
    g0,g1=g(p),g(v)
    assert a+b<=2*g0+2e-10 and np.linalg.norm(A-B)**2<=8*(a+b)+2e-10
    assert (np.linalg.norm(np.sqrt(p)-np.sqrt(v))**2<=np.linalg.norm(A-B)**2+1e-10)
    r=p.sum(axis=1)[:,None];s=p.sum(axis=0)[None,:];M=(2*p>r)&(2*p>s)
    assert (p[~M].sum()<=4*g0+1e-10 and v[~M].sum()<=36*g0+1e-9 and g1<=72*g0+1e-9)
    bad1=np.ones_like(p,dtype=bool);bad1[np.arange(len(p)),np.argmax(p,axis=1)]=False
    bad2=np.ones_like(p,dtype=bool);bad2[np.argmax(p,axis=0),np.arange(p.shape[1])]=False
    x=p[bad1].sum()+p[bad2].sum();y=v[bad1].sum()+v[bad2].sum()
    assert y<=(math.sqrt(x)+math.sqrt(32*max(g0,0)))**2+1e-9 and g1<=50*g0+1e-9
    if g0<1e-5:inc('small_gini')
    if any(np.linalg.norm(E[0]@e-e@E[0])>1e-7 for e in E):inc('noncommuting_source')
    inc('quantum_joint_cases')
for n in (2,3,5,8,11):
    for m in (2,3,n+3):
        U=haar(n);W=haar(n);E0=pvm(n,m,U);F0=[W@e@W.conj().T for e in E0]
        A=povm(n,m);B=povm(n,m)
        for e in [0,1e-10,1e-7,1e-5,.005,.033,.25,1.0]:
            E=[(1-e)*x+e*a for x,a in zip(E0,A)];F1=[(1-e)*x+e*b for x,b in zip(F0,B)]
            for V in [W,haar(n)]:check(E,F1,V)
        check([np.eye(n)/m for a in range(m)],povm(n,m+1),W)
        check(A,[np.eye(n)],W)
assert C.get('singular_polar',0)>0 and C.get('small_gini',0)>0 and C.get('noncommuting_source',0)>0
print(json.dumps({'status':'PASS','coverage':C,'boundary':'Exact finite scalar and floating PSD/measurement identities only; not a native asymptotic proof.'},sort_keys=True))
