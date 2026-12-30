#!/usr/bin/env python3
"""Exact deck characters and finite numerical twisted bare/interacting sector calculations."""
if not __debug__:
    raise RuntimeError("Run without -O/-OO/PYTHONOPTIMIZE.")
from fractions import Fraction as Q
import itertools as it
import math
import json
import numpy as np
from scipy import sparse
from verify_native_additive_level_coproduct import plan,bare,apply_tensor,ordinary_symbol_exact,tensor_weyl,req
def frac(x):return x-math.floor(x)
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def ey(q):return np.exp(2j*np.pi*float(q))
def twisted_bare(n,tq,tp):
    tq1=3*tq-4*tp
    x=(np.arange(n)[:,None]+float(tq1))/n
    y=(np.arange(n)[None,:]+float(tq))/n
    S=np.zeros((n,n),complex)
    for l in range(4):
        q=y+l
        F0=-(3*x*x-2*x*q+3*q*q)/8
        S+=np.exp(2j*np.pi*(n*F0+l*float(tp)))
    return np.exp(1j*np.pi/4)*S/(2*np.sqrt(n))
def twisted_weyl(n,tq,tp,k,l):
    j=np.arange(n);jp=j+l
    v=np.exp(2j*np.pi*(k*(j+float(tq)+l/2)/n +float(tp)*(jp//n)))
    return sparse.csr_matrix((v,(j,jp%n)),shape=(n,n))
def J_theta(ns,D,delta,A,tq,tp,grid):
    rows=[];cols=[];ph=[]
    for i,k,x in grid:
        jj=tuple(x[a]-tq[a]for a in range(len(ns)))
        if not all(v.denominator==1 for v in jj):continue
        qq=tuple(int(j) for j in jj)
        rows.append(i);cols.append(np.ravel_multi_index(tuple(j%n for j,n in zip(qq,ns)),ns))
        ph.append(ey(dot(tp,[j//n for j,n in zip(qq,ns)]))/np.sqrt(delta))
    return sparse.csr_matrix((ph,(rows,cols)),shape=(math.prod(D),math.prod(ns)))
def run():
    exact_deck=0;exact_phase=0;twisted_bare_tests=0;twisted_generator_tests=0
    max_orth=max_bare=max_gen=0.
    summary=[];co=ordinary_symbol_exact();rs=np.random.default_rng(3125141)
    for ns in ([1,1],[1,3],[3,3],[3,5],[1,1,1],[1,1,3],[3,3,3]):
        r=len(ns);A,D,delta=plan(ns)
        Z=[]
        for t in it.product(range(delta),repeat=r):
            th=tuple(Q(i,delta)for i in t)
            if all(sum(A[i][a]*th[i]for i in range(r)).denominator==1 for a in range(r)):Z.append(th)
        req(len(Z)==delta,"twist group cardinality")
        deck={}
        for w in it.product(range(delta),repeat=r):
            l=tuple(sum(A[i][a]*ns[i]*w[i]for i in range(r))%D[a]for a in range(r))
            deck.setdefault(l,w)
        req(len(deck)==delta,"deck label cardinality")
        grid=[]
        for k in it.product(*(range(d)for d in D)):
            x=tuple(sum(Q(ns[i]*A[i][a]*k[a],D[a])for a in range(r))for i in range(r))
            grid.append((np.ravel_multi_index(k,D),k,x))
        valid_by={th:[]for th in Z}
        for i,k,x in grid:
            th=tuple(frac(v)for v in x)
            req(th in valid_by,"valid shifted support cover")
            valid_by[th].append((i,k,x))
        req(all(len(v)==delta*math.prod(ns) for v in valid_by.values()),"shifted grid fibers")
        for l,w in deck.items():
            for k,v in deck.items():
                req(sum(Q(x*y,d)for x,y,d in zip(k,l,D)).denominator==1,"deck pair commutes")
                exact_deck+=1
            for th,rows in valid_by.items():
                for _,k,x in rows:
                    lhs=sum(Q(l[a]*k[a],D[a])for a in range(r))
                    req((lhs-dot(w,th)).denominator==1,"deck modulation character")
                    kn=tuple((a+b)%d for a,b,d in zip(k,l,D))
                    xn=tuple(sum(Q(ns[i]*A[i][a]*kn[a],D[a])for a in range(r))for i in range(r))
                    dif=[(u-v)/n for u,v,n in zip(xn,x,ns)]
                    req(all(z.denominator==1 for z in dif),"deck source integer shift")
                    for tp in Z:
                        req((dot(tp,dif)-dot(tp,w)).denominator==1,"deck translation character")
                        exact_phase+=1
        H=sparse.csr_matrix((math.prod(D),math.prod(D)),dtype=complex)
        for (k,l),c in co.items():
            for i in range(r):
                H+=ns[i]*c*tensor_weyl(D,[k*A[i][a]for a in range(r)],[l*A[i][a]for a in range(r)])
        bt=[bare(n)for n in D]
        blocks=[];orth_this=0.;bare_this=0.;gen_this=0.
        for tq in Z:
            for tp in Z:
                J=J_theta(ns,D,delta,A,tq,tp,valid_by[tq]);blocks.append(J)
                tq1=tuple(3*a-4*b for a,b in zip(tq,tp));tp1=tuple(-2*a+3*b for a,b in zip(tq,tp))
                J1=J_theta(ns,D,delta,A,tq1,tp1,valid_by[tuple(frac(x)for x in tq1)])
                bs=[twisted_bare(n,a,b)for n,a,b in zip(ns,tq,tp)]
                req(all(np.linalg.norm(B@B.conj().T-np.eye(len(B)))<1e-10 for B in bs),"twisted bare unitarity")
                x=rs.normal(size=math.prod(ns))+1j*rs.normal(size=math.prod(ns));x/=np.linalg.norm(x)
                e=np.linalg.norm(apply_tensor(bt,J@x)-J1@apply_tensor(bs,x))
                req(e<1e-9,("twisted bare",ns,tq,tp,e))
                bare_this=max(bare_this,e);twisted_bare_tests+=1
                # Generator covariance at actual shifted twists, including wrap phases.
                v=np.zeros_like(x)
                for i,n in enumerate(ns):
                    G=sum((c*twisted_weyl(n,tq[i],tp[i],k,l) for (k,l),c in co.items()),sparse.csr_matrix((n,n),dtype=complex)).toarray()
                    mats=[np.eye(a)for a in ns];mats[i]=n*G
                    v+=apply_tensor(mats,x)
                ge=np.linalg.norm(H@(J@x)-J@v)
                req(ge<1e-9,("twisted generator",ns,tq,tp,ge))
                gen_this=max(gen_this,ge);twisted_generator_tests+=1
        JJ=sparse.hstack(blocks,format='csr')
        req(JJ.shape==(math.prod(D),math.prod(D)),"full deck dimension")
        dif=JJ.conj().T@JJ-sparse.eye(math.prod(D),format='csr')
        orth_this=np.linalg.norm(dif.data)
        req(orth_this<1e-9,"complete twisted orthogonality")
        max_orth=max(max_orth,orth_this);max_bare=max(max_bare,bare_this);max_gen=max(max_gen,gen_this)
        summary.append({"source":ns,"target":D,"sector_count":delta**2,
                        "orthogonality_error":float(orth_this),"bare_covariance_error":float(bare_this),"generator_covariance_error":float(gen_this)})
    print(json.dumps({"exact_deck_pairings":exact_deck,"exact_deck_character_phases":exact_phase,
                      "twisted_bare_numeric":twisted_bare_tests,"twisted_generator_numeric":twisted_generator_tests,
                      "cases":summary,"max_orth":float(max_orth),"max_bare":float(max_bare),"max_gen":float(max_gen)},sort_keys=True))
if __name__=="__main__":run()
