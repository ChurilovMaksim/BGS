#!/usr/bin/env python3
"""Finite guards on the new high-rank steps. No empirical certification of a limit."""
if not __debug__:
    raise RuntimeError("Verification requires standard Python; -O/-OO/PYTHONOPTIMIZE is forbidden.")
import itertools, json, math
import mpmath as mp
import numpy as np
from verify_native_closed_history_sparse_date import actual
def check(ok, what):
    if not ok: raise ValueError(what)
def match(n,r):
    pack=n**(2*r)
    tuples=np.array(list(itertools.product(range(n),repeat=2*r)),dtype=int)
    test=0;cells=0
    inp=tuples
    powers=n**np.arange(2*r-1,-1,-1)
    for pi in itertools.permutations(range(2*r)):
        internal=[(i,pi[i]) for i in range(r) if pi[i]<r]
        d=r-len(internal)
        ys=np.empty_like(inp);ys[:,pi]=inp
        left=np.concatenate((inp[:,:r],ys[:,:r]),axis=1)@powers
        right=np.concatenate((inp[:,r:],ys[:,r:]),axis=1)@powers
        T=np.zeros((pack,pack),dtype=np.int64);T[left,right]=1
        direct=T@T.T
        ok=np.ones(pack,dtype=bool);used=set()
        for i,j in internal:
            ok &= (tuples[:,i]==tuples[:,r+j]);used.update((i,r+j))
        wanted=ok[:,None]&ok[None,:]
        for j in range(2*r):
            if j not in used: wanted &= (tuples[:,j,None]==tuples[None,:,j])
        check(np.array_equal(direct,n**(r-d)*wanted),("density",n,r,pi))
        check(int(np.trace(direct))==pack,"internal normalization");test+=1;cells+=pack**2
    return test,cells
def rows():
    tests=0
    for n,r in [(3,1),(3,2),(3,3),(5,2),(9,2)]:
        W=list(itertools.product(range(n),repeat=2))
        for u in [(1,0),(0,1),(2,3),(-3,4),(1,-1)]:
            hist=[0]*n
            for ws in itertools.product(W,repeat=r):
                c=sum(u[0]*x+u[1]*y for x,y in ws)%n
                hist[c]+=1
            check(hist==[n**(2*r-1)]*n,('modular Haar circle',n,r,u));tests+=n
    return tests
def sector():
    # Build full reset superoperator from exact matrix-unit Kraus operators,
    # then compare unnormalized cyclic trace vs common-sector conditional weights.
    rng=np.random.default_rng(952);spec=[(2,2),(2,1)];tot=sum(v*m for v,m in spec);zero=np.zeros((tot,tot),complex)
    E=np.zeros((tot**2,tot**2),complex);U=zero.copy();projs=[[zero.copy() for j in range(2)] for t in range(3)]
    start=0
    for v,m in spec:
        sl=slice(start,start+v*m); UU=np.linalg.qr(rng.normal(size=(v,v))+1j*rng.normal(size=(v,v)))[0]
        U[sl,sl]=np.kron(UU,np.eye(m))
        for x,y in itertools.product(range(v),repeat=2):
            A=zero.copy();a=np.zeros((v,v));a[x,y]=1/math.sqrt(v);A[sl,sl]=np.kron(a,np.eye(m));E+=np.kron(A,A.conj())
        for t in range(3):
            Z=np.linalg.qr(rng.normal(size=(v,v))+1j*rng.normal(size=(v,v)))[0]
            for j in range(2):
                vec=Z[:,j];projs[t][j][sl,sl]=np.kron(np.outer(vec,vec.conj()),np.eye(m))
        start+=v*m
    check(np.linalg.norm(E@E-E)<5e-14 and abs(np.trace(E)-5)<2e-14,"Haar reset dims/CP")
    words=[[p@U for p in PP] for PP in projs]
    # Complete records of length two per block (4 possible exact words).
    blocks=[[z@x for z in words[(t+1)%3] for x in words[t]] for t in range(3)]
    def testblock(B):return E@np.kron(B,B.conj())
    def marginal(B):
        out=[];st=0
        for v,m in spec:
            a=B[st:st+v*m,st:st+v*m];out.append(np.sum(abs(a)**2)/(v*m));st+=v*m
        return out
    masses=[];max_unconditional=0.; tested=0
    mm=[[marginal(B) for B in bb] for bb in blocks];cy=[[testblock(B) for B in bb] for bb in blocks]
    for w in itertools.product(range(4),repeat=3):
        mass=np.trace(cy[0][w[0]]@cy[1][w[1]]@cy[2][w[2]]).real
        true=sum(m*m*math.prod(mm[t][w[t]][a] for t in range(3)) for a,(v,m) in enumerate(spec))
        bad=5*math.prod(sum(m*m*mm[t][w[t]][a]/5 for a,(v,m) in enumerate(spec)) for t in range(3))
        check(abs(mass-true)<1e-13,"full Haar reset trace vs conditioned product")
        max_unconditional=max(max_unconditional,abs(mass-bad));tested+=1;masses.append(mass)
    check(abs(sum(masses)-5)<3e-13 and max_unconditional>1e-4,"incorrect independent-sector redraw survives")
    return tested,max_unconditional
def native(tau):
    n=3;W=list(itertools.product(range(n),repeat=2));idx={w:i for i,w in enumerate(W)}
    q,dist=actual(n,tau);Q=np.eye(9,dtype=complex);Q[1:,1:]=q;Q=np.kron(Q,Q)
    T=list(itertools.product(W,repeat=2));coords={s:[i for i,(a,b) in enumerate(T) if tuple((a[j]+b[j])%n for j in range(2))==s] for s in W}
    swap=np.zeros(81);eye=np.zeros(81);eye[0]=1
    for w in W[1:]:swap[9*idx[w]+idx[tuple(-x%n for x in w)]]=1/math.sqrt(8)
    K=np.eye(81)-np.outer(eye,eye)-np.outer(swap,swap)
    check(np.linalg.norm(Q@K-K@Q)<5e-14,"collective pair complement reduces actual Q")
    reps={}
    for s,sel in coords.items():
        P=K[sel,:][:,sel];eig,V=np.linalg.eigh(P)
        B=np.zeros((81,int(np.sum(eig>0.5))),complex);B[sel,:]=V[:,eig>0.5];reps[s]=B
    U={(a,b):reps[a].conj().T@Q@reps[b] for a,b in itertools.product(W,repeat=2)}
    dims={w:s.shape[1] for w,s in reps.items()};check(sum(dims.values())==79,'true complement')
    P={(a,b):np.sum(abs(T)**2)/79 for (a,b),T in U.items()};maxbad=0;tests=0;norm=0
    for x,y,z in itertools.product(W,repeat=3):
        L=U[z,y]@U[y,x];v=np.sum(abs(L)**2)/79
        pm=P[z,y]*P[y,x]/(dims[y]/79)
        maxbad=max(maxbad,abs(v-pm));norm+=v;tests+=1
        two=U[x,z]@L
        C=np.kron(U[x,z],U[x,z].conj())@np.kron(L,L.conj())
        check(abs(abs(np.trace(two))**2-np.trace(C))<1e-11,"true trace-square cyclic chronology");tests+=1
    check(abs(norm-1)<1e-12,"full true chronology normalization")
    return dict(checks=tests,native_to_bare=dist,high_rank_not_scalar_Markov_max_defect=maxbad)
def main():
    m=c=0
    for n,r in [(3,1),(3,2),(5,2),(2,3)]:
        k,v=match(n,r);m+=k;c+=v
    s,e=sector();mp.mp.dps=120
    qq={str(t):native(t) for t in [mp.mpf('1e-80'),mp.mpf('0.157')]}
    check(qq['0.157']['high_rank_not_scalar_Markov_max_defect']>1e-5,'stress detects false higher-degree Markov assertion')
    print(json.dumps(dict(status='PASS',matching_reductions=m,matching_density_entries=c,affine_modular_conditionings=rows(),conditioned_sector_cyclic_word_tests=s,negative_control_independent_sector_redraw=e,
                          actual_adjoints_and_declared_stress=qq,scope='Finite guards only; no empirical proof of the Poisson limit, uniform gap or BGS.'),indent=2,sort_keys=True))
if __name__=='__main__':main()
