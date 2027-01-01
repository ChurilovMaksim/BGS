#!/usr/bin/env python3
"""Finite controls for sparse common-gauge and physical factor envelopes; not an asymptotic proof."""
import sys
if not __debug__:
    raise SystemExit("refuse optimized mode")
import itertools, json, math
from fractions import Fraction as F
import numpy as np
rng=np.random.default_rng(20270101)
stats={}
maxerr=0.
def ck(k,ok):
    if not ok: raise AssertionError(k)
    stats[k]=stats.get(k,0)+1
def near(k,x,y,tol=2e-10):
    global maxerr
    err=float(np.max(np.abs(np.asarray(x)-np.asarray(y))))
    maxerr=max(maxerr,err)
    ck(k,err<tol)
def U(n):
    v=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    q,r=np.linalg.qr(v)
    return q*np.exp(-1j*np.angle(np.diag(r)))
def re(a):return (a+a.conj().T)/2
def sq(a):return float(np.vdot(a,a).real)
def conj(a,x):return a@x@a.conj().T
def kick_w(l,n):
    u,v=l
    return np.diag(np.exp(2j*np.pi*u*(np.arange(n)+v*((n+1)//2))/n))@np.roll(np.eye(n),-v,axis=0)
# Scalar critical exponents and counterfactual margins at the exact literal powers.
D=F(3,10000); nu=F(6,10000); a=F(551,1000); b=F(999999,1000000)
for j in range(8):
    s=(1+a)/2+nu
    vals=[F(1,10)+2*D-a-2*nu,2*(1-b)*(1-a)-4*nu,-2*a-4*nu,
          2-2*b-D,1-b-D-2*(s-F(1,2)),F(3,2)-2*b,-2*D+3*(1-b)]
    for v in vals:ck("strict_induction_margins",v<0)
    a=a/2+F(51,1000)
ck("strict_induction_margins",a==F(26561,256000) and a<F(104,1000))
for v in [F(2,10)+F(4,1000)-F(25,100),F(2,10)+F(78,100)-1+F(8,1000),4*(1-F(78,100))-F(9,10),2-4*F(78,100),F(4,10)-2*b*F(896,1000)+F(9,10)]:
    ck("neutral_and_transfer_margins",v<0)
near("summed_rank_power",float(F(78,100)+2*F(104,1000)),.988)
# Actual finite Weyl character on both physical slots, including exact cancellation of total phase.
for n in (3,5,7,9):
    grid=list(itertools.product(range(n),repeat=2))
    wl={u:kick_w(u,n) for u in grid}
    for _ in range(90):
        z,v,w=(grid[int(rng.integers(len(grid)))] for j in range(3))
        ph=lambda u:np.trace(wl[u].conj().T@conj(wl[z],wl[u]))/n
        tot=tuple((v[i]+w[i])%n for i in range(2))
        near("same_total_weyl_characters",ph(v)*ph(w),ph(tot))
# General norm/trace finite controls with deliberately noncommuting families and varying bases.
for n in (3,4,5,7):
    blocks=np.array([i % n for i in range(2*n+1)])
    d=len(blocks); eye=np.eye(d); co=np.exp(2j*np.pi*np.outer(np.arange(n),blocks)/n)
    for rep in range(12):
        pre=U(d)@np.diag(rng.uniform(.31,1,size=d))@U(d)
        pre/=np.linalg.svd(pre,compute_uv=False)[0]
        evd=pre@pre.conj().T; sig=[]; mats=[]; quen=[]; th=[]
        for j in range(5):
            gates=[U(d) for t in range(3)]; M=(eye+sum(gates)/3)/2
            E=sum(eye-re(g) for g in gates); ED=E*(blocks[:,None]==blocks[None,:])
            Ms=[u[:,None]*M*u.conj()[None,:] for u in co]
            Es=[u[:,None]*E*u.conj()[None,:] for u in co]
            near("direct_matrix_pinches",sum(Es)/n,ED)
            lam=float(np.linalg.eigvalsh(ED)[max(1,d//9)])+.00007
            s=sum(np.linalg.eigvalsh(ED)<=lam); p=.02+.97*rng.random()
            quen.append(Ms); th.append(p); Me=(1-p)*M+p*sum(Ms)/n
            ck("lazy_contraction_LOEWNER",np.linalg.eigvalsh(re(eye-Me.conj().T@Me-p*ED/6)).min()>-1e-10)
            Br=U(d); L0=sum(sq(m@Br@pre) for m in Ms)/n
            ck("conditional_trace_loss",L0<=sq(pre)-lam*(sq(pre)-s)/6+2e-10)
            S0=sq(pre)
            pre=min((m@Br@pre for m in Ms),key=sq)
            ck("greedy_prefix_trace",sq(pre)<=L0+1e-10 and sq(pre)<=S0+1e-10)
            mats.append(Me@Br); sig.append(np.linalg.svd(mats[-1],compute_uv=False))
        actual=np.linalg.svd(np.linalg.multi_dot(mats[::-1]),compute_uv=False)
        upto=np.cumprod(actual); target=np.cumprod(np.prod(np.asarray(sig),axis=0))
        for lhs,rhs in zip(upto,target):ck("noncommuting_exterior_power",lhs<=rhs+2e-10)
        ck("weak_log_Frobenius",np.sum(actual**2)<=np.sum(np.prod(np.asarray(sig),axis=0)**2)+2e-10)
# Exact adversarial tests distinguish common (time-locked) from independent relative gauges.
for q in range(2,7):
    for k in range(1,7):
        total=q**k; surviving=sum(1 for path in itertools.product(range(q),repeat=k) if len(set(path))==1)
        near("fresh_vs_locked_character_path",F(surviving,total),F(1,q**(k-1)))
        ck("rare_event_entropy",abs(math.log(total/surviving)-(k-1)*math.log(q))<1e-12)
# Rank-envelope matrices, product frames and normalized conjugation leakage.
for d in (3,4,5,7):
    for t in (1,2):
        N=d*t; I=np.eye(d); T=np.eye(t)/np.sqrt(t)
        A=np.stack([np.kron(np.outer(I[i],I[j]),T).reshape(-1) for i in range(d) for j in range(d)],axis=1)
        for skew in (False,True):
            b1=[(np.outer(I[i],I[j])+(-1 if skew else 1)*np.outer(I[j],I[i]))/np.sqrt(2) for i in range(d) for j in range(i+1,d)]
            b1+=([np.eye(d)/np.sqrt(d)] if skew else [np.outer(x,x) for x in I])
            bb=[np.kron(b,T) for b in b1]; B=np.stack([v.reshape(-1) for v in bb],axis=1)
            Cas=sum(w.conj().T@w for w in bb)
            val=(F(d-1,2)+(F(1,d) if skew else 1))/t
            near("quadratic_Casimir",Cas,float(val)*np.eye(N))
            prod=np.stack([(a@b).reshape(-1) for a in b1 for b in b1],axis=1)
            lo=np.linalg.eigvalsh(prod@prod.T)[0]
            ck("dimension_free_product_frame",lo>=(d-2)/4-1e-10)
            for _ in range(7):
                g=U(N); A1=np.stack([conj(g,w.reshape(N,N)).reshape(-1) for w in A.T],axis=1)
                B1=np.stack([conj(g,w).reshape(-1) for w in bb],axis=1)
                la=1-sq(A.conj().T@A1)/(d*d);lb=1-sq(B.conj().T@B1)/len(bb)
                ck("adjoint_envelope_leakage",la<=16*float(val)*t/(d-2)*lb+2e-10)
print(json.dumps({"status":"PASS","seed":20270101,"counts":stats,"max_abs_matrix_or_character_error":float(f"{maxerr:.3g}"),"scope":"finite controls only; no physical asymptotic estimates from simulation"},sort_keys=True,indent=2))
