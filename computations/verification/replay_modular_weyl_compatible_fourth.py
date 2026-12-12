#!/usr/bin/env python3
"""Independent odd-dimensional finite checks; does not import any repository quantizer or transfer."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

import itertools as it, math, json, cmath
import numpy as np
E=lambda x: cmath.exp(2j*math.pi*x)
def plus(x,y): return tuple(a+b for a,b in zip(x,y))
def minus(x,y): return tuple(a-b for a,b in zip(x,y))
def det(x,y): return x[0]*y[1]-x[1]*y[0]
def mv(T,v): return (T[0][0]*v[0]+T[0][1]*v[1],T[1][0]*v[0]+T[1][1]*v[1])
def q(T,v): return det(v,mv(T,v))
def pseed(T,k):
    for p in range(1,1000):
        s=[(1,0),(p,1),(p+k,1),(p+k+1,1)]
        if len(set(q(T,n) for n in s))==4: return p,s
    assert False
def neg(n): return (-n[0],-n[1])
def mod(n,N): return (n[0]%N,n[1]%N)
def Wmatrix(v,N):
    k,c=v; z=np.zeros((N,N),complex); j=np.arange(N)
    z[j,(j+c)%N]=np.exp(2j*np.pi*((k*(j+pow(2,-1,N)*c))%N)/N)
    return z
def buildM(T,N):
    Zt=Wmatrix(mv(T,(1,0)),N); Xt=Wmatrix(mv(T,(0,1)),N)
    P0=sum(np.linalg.matrix_power(Zt,j) for j in range(N))/N
    p=P0[:,max(range(N),key=lambda j: np.linalg.norm(P0[:,j]))]; p=p/np.linalg.norm(p)
    M=np.stack([np.linalg.matrix_power(Xt.conj().T,j)@p for j in range(N)],axis=1)
    err=np.linalg.norm(M@M.conj().T-np.eye(N))
    for v in it.product(range(N),repeat=2):
        err=max(err,np.linalg.norm(M@Wmatrix(v,N)@M.conj().T-Wmatrix(mv(T,v),N)))
    assert err<1e-12
    return M,float(err)
def seriesmult(A,B,mat=False):
    return [sum((A[j]@B[k-j] if mat else A[j]*B[k-j]) for j in range(k+1)) for k in range(3)]
def polarize(A):
    a=seriesmult(A,[x.conjugate() for x in A]); return np.array(seriesmult(a,a))
def gridside(T,N,m,coef):
    M,eg=buildM(T,N)
    R=np.array(T,dtype=int).T
    B=np.linalg.matrix_power(R,m)-np.eye(2,dtype=int)
    D=int(abs(B[0,0]*B[1,1]-B[0,1]*B[1,0])); I=np.eye(N,dtype=complex)
    work={n:c*Wmatrix(n,N) for n,c in coef.items()}
    terms=[]; gauge=herm=0.; dense=[]
    lifts=sorted(set([(0,0),(1,0),(0,1),(N-1,2),(N//2,N-1)]))
    for a0 in it.product(range(D),repeat=2):
        a=np.array(a0,dtype=int)
        if any((B@a)%D): continue
        val=None
        for ell in lifts:
            X=a+D*np.array(ell); h=(B@X)//D
            assert np.array_equal(D*h,B@X)
            J=(-int(h[1]),int(h[0])); V=[I.copy(),I*0,I*0]; Vb=I.copy(); beta=1e-4
            Dt=N*D
            for j in range(m):
                H=sum(mat*E((int(n[0]*X[0]+n[1]*X[1])%Dt)/Dt) for n,mat in work.items())
                herm=max(herm,np.linalg.norm(H-H.conj().T))
                V=seriesmult(V,[M,1j*H@M,(-.5)*H@H@M],True)
                if ell==(0,0):
                    l,Q=np.linalg.eigh(H); Vb=Vb@((Q*np.exp(1j*beta*l))@Q.conj().T@M)
                X=R@X
            Wj=Wmatrix(J,N)
            v=polarize([np.trace(vv@Wj) for vv in V])
            if ell==(0,0):
                dense.append(float(abs(np.trace(Vb@Wj))**4))
            if val is None: val=v
            else: gauge=max(gauge,np.max(abs(val-v)))
        terms.append(val)
    assert len(terms)==D and herm<2e-12 and gauge<1e-9
    avg=sum(terms)/D
    assert max(abs(avg.imag))<2e-11
    derror=abs(float(np.mean(dense))-float(sum((1e-4**j)*avg[j].real for j in range(3))))
    assert derror<5e-8
    return avg,dict(N=N,m=m,grid=D,gcd_N_grid=math.gcd(N,D),lifts_per_point=len(lifts),weil_all_N_squared_covariance=float(eg),lift_representative_taylor_error=float(gauge),hermitian_defect=float(herm),literal_beta_1e_minus_4_versus_taylor=float(derror))
def wordside(T,N,m,coef):
    # No matrices M, no compatible-grid points and no base quadrature here.
    Ts=np.array(T,dtype=int); B=np.eye(2,dtype=int)-np.linalg.matrix_power(Ts,m)
    b00,b01,b10,b11=map(int,B.ravel()); bd=b00*b11-b01*b10
    rot=[np.linalg.matrix_power(Ts,m-1-j) for j in range(m)]
    w=pow(2,-1,N); sine=[E((-w*d)%N/N)-E((w*d)%N/N) for d in range(N)]
    val=np.zeros(3,complex); count=[0,0,0]; distinct=set()
    for qs in it.product(range(3),repeat=m):
        Q=sum(qs)
        if Q>2: continue
        slots=[j for j in range(m) for z in range(qs[j])]
        for ns in it.product(coef,repeat=Q):
            dx,dy=(0,0)
            for j,n in zip(slots,ns):
                x,y=mv(rot[j],n); dx+=int(x); dy+=int(y)
            a,b=b11*dx-b01*dy,-b10*dx+b00*dy
            if a%bd or b%bd: continue
            v=(a//bd,b//bd); distinct.add(v)
            for legs in it.product((0,1),repeat=Q):
                count[Q]+=1
                cp=(1j**Q)*math.prod(coef[n] for n in ns)/math.prod(math.factorial(qj) for qj in qs)
                for ini in it.product(range(N),repeat=2):
                    a=ini; b=mod(minus(v,ini),N); stopb=b; wcoef=cp; ii=0
                    for j in range(m):
                        a=mod(mv(T,a),N); b=mod(mv(T,b),N)
                        for _ in range(qs[j]):
                            n=ns[ii]
                            if legs[ii]==0: wcoef*=sine[det(n,a)%N]; a=mod(plus(a,n),N)
                            else: wcoef*=sine[det(n,b)%N]; b=mod(plus(b,n),N)
                            ii+=1
                    if a==ini and b==stopb: val[Q]+=wcoef
    return val,dict(closed_base_freq_count=len(distinct),eligible_slot_words=count)
def commpacket(T,N,m,coef):
    # Finite Fejer in coefficient space, independently of the dense one-body return test.
    P=list(it.product(range(N),repeat=2)); idx={v:j for j,v in enumerate(P)}
    vv=lambda n: [idx[mod(minus(u,n),N)] for u in P]
    perm=[idx[mod(mv(T,v),N)] for v in P]
    f=np.array([np.sin(j*3.1)+1j*np.cos(j/4.7) for j in range(N*N)])
    f[0]=0; f[1:]-=np.mean(f[1:]); f/=np.linalg.norm(f)
    seed=lambda n,g: np.array([(E(-(pow(2,-1,N)*det(n,v))%N/N)-E((pow(2,-1,N)*det(n,v))%N/N)) for v in P])*(g[vv(n)]-g)
    def orbit_sum(coefs,g,z,h):
        blocks={}
        for n,c in coefs.items():
            ncur=n; y=c*seed(n,g)
            for j in range(h):
                if ncur in blocks: blocks[ncur]+=y
                else: blocks[ncur]=y.copy()
                nexty=np.empty_like(y); nexty[perm]=y/z; y=nexty; ncur=mv(T,ncur)
        return sum(float(np.vdot(x,x).real) for x in blocks.values())
    A=sum(np.linalg.norm(seed(n,f))**2 for n in coef)
    tail={mv(T,n):-.013*c for n,c in coef.items()}; assert not set(tail)&set(coef)
    allc=dict(coef); allc.update(tail)
    lower=(max(0.,min(map(abs,coef.values()))*A**.5-sum(abs(c)*np.linalg.norm(seed(n,f)) for n,c in tail.items())))**2/2
    z=E(3/13)
    for h in (1,7,23,51):
        got=orbit_sum(allc,f,z,h)/(2*h)
        assert got+1e-12>=lower
    # Deliberately nondominant exact coboundary on a D-invariant, nontrivial g.
    cyc=[]; unseen=set(P[1:])
    while unseen:
        x=min(unseen); cycle=[]
        while x in unseen: unseen.remove(x); cycle.append(x); x=mod(mv(T,x),N)
        cyc.append(cycle)
    assert len(cyc)>=2
    g=np.zeros(len(P),complex)
    for x in cyc[0]: g[idx[x]]=1/len(cyc[0])
    for x in cyc[1]: g[idx[x]]=-1/len(cyc[1])
    g/=np.linalg.norm(g); assert np.linalg.norm(g[perm]-g)<1e-14
    c2=dict(coef); c2.update({mv(T,n):-c for n,c in coef.items()})
    energy=sum(abs(c)**2*np.linalg.norm(seed(n,g))**2 for n,c in coef.items())
    # Initial-only and final-only supports are disjoint at every h>=1 for the chosen seeds.
    assert energy>1e-9
    cb=[orbit_sum(c2,g,1,h) for h in (1,7,23)]
    assert max(abs(x-2*energy) for x in cb)<1e-10
    return dict(prepared_Fejér_lower=float(lower),prepared_Fejér_h51=float(got),bare_invariant_nonzero_cycles=len(cyc),coboundary_seed_energy=float(energy),coboundary_norm_squared_h1_h7_h23=cb)
def main():
    report=[]
    for T,N,m,k in [(((2,1),(1,1)),3,1,1),(((2,1),(1,1)),5,2,2),(((-2,-1),(-1,-1)),5,1,1),(((3,1),(5,2)),9,1,2),(((3,1),(5,2)),9,2,1),(((1,2),(2,5)),15,1,3)]:
        p,S=pseed(T,k)
        coef={s:complex((j+2)/11,(-1)**j*(j+1)/31) for j,s in enumerate(S)}
        coef.update({neg(n):c.conjugate() for n,c in list(coef.items())})
        grid,rec=gridside(T,N,m,coef); word,rec2=wordside(T,N,m,coef)
        err=float(max(abs(grid-word))); assert err<2e-9,([T,N,m],grid,word)
        rec.update(rec2); rec.update(T=T,k=k,shear=p,direct_coefficients=[float(x.real) for x in grid],independent_Weyl_word_coefficients=[float(x.real) for x in word],absolute_taylor_identity_error=err)
        rec.update(commpacket(T,N,m,coef)); report.append(rec)
    result={'method':'Direct periodic fibers via computed modular Weil implementer and independently enumerated Weyl commutator words; floating-point finite checks, not asymptotic evidence.', 'cases':report}
    print(json.dumps(result,indent=2,sort_keys=True))
if __name__=='__main__': main()
