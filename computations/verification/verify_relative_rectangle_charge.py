"""Finite block-multiplicity controls of cyclicity, Bott index and mixed replacement."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from collections import Counter
from fractions import Fraction as F
import json, math
import numpy as np
import scipy.linalg as la


def run():
    if not __debug__: raise RuntimeError('unoptimized verification required')
    def ck(x):
        if not x: raise AssertionError('relative charge control')
    rng=np.random.default_rng(86491); counts=Counter(); badcyc=0; zmax=0.0; umax=0.0
    def ru(d):return np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))[0]
    def C(a,b):return a@b@a.conj().T@b.conj().T
    def herm(n):
        w=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));return (w+w.conj().T)/np.sqrt(2*n)
    def norm(a):return float(np.linalg.norm(a,2))
    for ds,ts,ks in [([17,19,23],[2,1,1],[1,-1,0]),([19,23,29],[1,3,2],[-2,1,0]),([17,23,31],[2,1,3],[1,2,-1])]:
        n=sum(d*t for d,t in zip(ds,ts));check_k=sum(k*t for k,t in zip(ks,ts));ck(check_k==1)
        size=[d*t for d,t in zip(ds,ts)]; p=np.cumsum([0]+size); I=np.eye(n)
        def E(a):
            v=[]
            for i,(d,t) in enumerate(zip(ds,ts)):
                h=a[p[i]:p[i+1],p[i]:p[i+1]].reshape(d,t,d,t); y=np.einsum('aiaj->ij',h)/d;v.append(np.kron(np.eye(d),y))
            return la.block_diag(*v)
        ua=[];va=[];d0a=[];zz=[]
        for d,t,k in zip(ds,ts,ks):
            # Exact rational gauge increments in turns; irreducible cyclic models with distinct dimensions.
            q=np.arange(d)*k/d+rng.uniform(-.002,.002,size=d);w=np.exp(2j*np.pi*q)
            delta=(q-np.roll(q,1)+.5)%1-.5;ck(abs(sum(delta)-k)<1e-12)
            u=np.diag(w);v=np.roll(np.eye(d,dtype=complex),1,axis=0);ua.append(np.kron(u,np.eye(t)));va.append(np.kron(v,np.eye(t)))
            d0a.append(np.diag(np.repeat(n*delta,t)));zz.append(n*k/d*np.eye(d*t));counts['nontrivial_Bott_blocks']+=bool(k)
        U,V,D,Z=map(lambda seq:la.block_diag(*seq),(ua,va,d0a,zz));c=C(U,V)
        ck(norm(E(D)-Z)<2e-12 and abs(np.trace(D)/n-1)<1e-12)
        Dlog=n/(2*np.pi)*np.angle(np.diag(c));ck(norm(np.diag(Dlog)-D)<2e-12)
        charge=sum(t*abs(k) for t,k in zip(ts,ks));ck(abs(np.linalg.norm(Z,'nuc')/n-charge)<1e-12);counts['charge_multiplicity_identities']+=1
        for j in range(13):
            W=la.block_diag(*(np.kron(ru(d),np.eye(t)) for d,t in zip(ds,ts)));X=herm(n);Y=herm(n)
            err=norm(E(W@X)-E(X@W));ck(err<2e-12);counts['genuine_relative_cyclicities']+=1
            badcyc+=norm(E(Y@X)-E(X@Y))>.005
            ck(norm(E(X))<=norm(X)+1e-12 and np.linalg.norm(E(X),'nuc')<=np.linalg.norm(X,'nuc')+2e-10)
            fk=np.linalg.matrix_power(U,j%4)@np.linalg.matrix_power(V,(j+1)%3);J=V if j%2 else U
            lhs=E((X-J@X@J.conj().T)@fk);rhs=E(X@(fk-J.conj().T@fk@J));ck(norm(lhs-rhs)<1.5e-12);counts['ambient_Coboundary_identities']+=1
            # Positive conditional state Schwarz on any multiplicity vector (all off-diagonal coherences retained).
            H=herm(n)+D; b=herm(n);P0=b@b;P0/=norm(P0);vec=rng.normal(size=n)+1j*rng.normal(size=n);vec/=np.linalg.norm(vec)
            val=lambda f:vec.conj()@E(f)@vec
            lhs0=val(H@H).real*val(P0).real;rhs0=abs(val(H@P0))**2;ck(rhs0<=lhs0+1e-10);counts['statewise_rare_Schwarz']+=1
            a=.02+.001*j;tw=la.expm(1j*a*X/norm(X));L=tw-I;bas=C(U,V)-I
            for left in (True,False):
                c1=C(tw@U,V) if left else C(U,tw@V); cob=(L-V@L@V.conj().T) if left else (U@L@U.conj().T-L)
                pred=norm(L)*(norm(bas)+norm(L));rat=norm(c1-c-cob)/pred
                ck(rat<=5);umax=max(umax,rat);counts['nonlocal_slot_replacements']+=1
            # Stable finite first-order charge ratios and failed ambient cyclicity kept apart.
            zmax=max(zmax,err)
    for n in range(3,110):
        for d in range(1,n):
            t=1+(n-d)%(n//d);k=(d%7)-3;v=F(n*k,d);w=F(t*d,n)
            ck(w*abs(v)==t*abs(k));counts['exact_charge_weightings']+=1
    ck(badcyc>0)
    print(json.dumps({'checks':dict(sorted(counts.items())),'ambient_cyclicity_counterexamples':badcyc,'max_true_relative_cyclic_error':round(zmax,15),'max_normalized_slot_replacement_remainder':round(umax,9)},sort_keys=True,indent=2))
if __name__=='__main__':run()
