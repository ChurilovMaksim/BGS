#!/usr/bin/env python3
"""Independent coherent charge and exact polar/Schur audit of 4b41f578, not an asymptotic simulation."""
import sys
if sys.flags.optimize: raise SystemExit("refusing disabled assertions")
from collections import Counter
import itertools,json
import numpy as np
from scipy import linalg as la
import mpmath as mp
ct=Counter(); rng=np.random.default_rng(81442071)
def flags():
    for n in (3,4,7,9):
        for th in (.03,.009,.001):
            for rep in range(5):
                # Work backwards from a triangular perturbation, not diagonalizing W;
                # share eigenvalues in a defective block and repeatedly rotate the entire flag.
                rates=np.array([.48]*2+sorted(rng.uniform(-.45,.42,n-2),reverse=True))
                phase=rng.uniform(-np.pi,np.pi,n);phase[1]=phase[0]
                T=np.diag(np.exp(th*rates+1j*phase))
                T+=th*.4*np.triu(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)),1)
                K=la.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0];W=K@T@K.conj().T
                # Choose a genuinely NONZERO, commuting imaginary perturbation after the left polar.
                V,S=la.polar(W,side='left');val,Y=la.eigh(S);H=(Y*(np.log(val)/th))@Y.conj().T
                Phi=(Y*np.exp(1j*th*.7*np.sin(np.log(val)/th)))@Y.conj().T;Q=Phi.conj().T@V
                eps=la.norm(W-Q,2);eta=la.norm(H,2)
                for k in range(1,n+1):
                    C=K[:,:k];P=C@C.conj().T;o=np.eye(n)-P
                    assert la.norm(o@W@P,2)<1e-13
                    A=C.conj().T@W@C
                    prod=np.prod(np.exp(th*rates[:k]))
                    # Exterior-power squared norm using Cauchy-Binet in the ambient (not flag) basis.
                    we=W@C;vol=sum(abs(la.det(we[np.array(ids),:]))**2 for ids in itertools.combinations(range(n),k))
                    assert abs(vol-prod**2)<2e-12
                    G=C.conj().T@Q.conj().T@S@S@Q@C
                    assert abs(la.det(G)-vol)<3e-12
                    rho=P/k;sv=la.svdvals(o@Q@C)
                    assert abs(la.norm(Q@rho@Q.conj().T-rho,'nuc')-2*sum(sv)/k)<5e-14
                    assert 2*sum(sv)/k<=2*eps+1e-14
                    z=np.trace(rho@H).real
                    assert abs(np.mean(rates[:k])-z)<2*eps*eta+8*th*eta**2+1e-10
                    ct['conjugated_defective_exterior_volumes_principal_angles']+=1
                for m in (1,3,7,13):
                    assert abs(np.trace(np.linalg.matrix_power(W,m))-sum(np.exp(m*(th*rates+1j*phase))))<1e-12
                    ct['algebraic_not_geometric_multiplicity_traces']+=1

def physical():
    mp.mp.dps=112;rec=[]
    for n,m in ((3,2),(5,2),(7,2)):
        roots=[mp.exp(2j*mp.pi*k/n) for k in range(n)];iv=pow(2,-1,n);inv8=pow(8,-1,n)
        def v(j):return (1-roots[7*j%n].real)*(1+roots[j%n].real)
        A=mp.matrix(n);M=mp.matrix(n)
        for i in range(n):
            A[i,i]=roots[i*7%n].real+v(i)*(mp.mpf('.1')+roots[i%n].imag/100)-mp.mpf('.1')
            j=(i+1)%n;A[i,j]=mp.mpc(-3,-4)/1000*v(i+iv);A[j,i]=mp.conj(A[i,j])
            for j in range(n):M[i,j]=roots[-inv8*(3*i*i-2*i*j+3*j*j)%n]/mp.sqrt(n)
        E,S=mp.eighe(A);B=S.H*M*S;U=mp.diag([mp.exp(1j*mp.mpf('1e-80')*n*e) for e in E])*B
        words=list(itertools.product(range(n),repeat=m))
        def amps(T):return [mp.fprod(T[x[(j+1)%m],x[j]] for j in range(m)) for x in words]
        X,Y=amps(U),amps(B);h=mp.mpf('.413');b=mp.mpf('.733')
        # chi=sin(h charge)*cos(b cross) on the support, extended as smooth compactly supported.
        # Build signed two-copy reader using the identity Tr[(DQ)^2]=sum_i,j D_iD_j Qij Qji,
        # not enumerating loops; the control compares full powers against a separate native word table.
        def diagread(alpha,beta):
            dd=[mp.exp(1j*(alpha*(E[i]-E[j])+beta*E[i]*E[j])/m) for i in range(n) for j in range(n)]
            return sum(dd[n*i+j]*dd[n*u+v]*U[i,u]*U[u,i]*mp.conj(U[j,v]*U[v,j]) for i,j,u,v in itertools.product(range(n),repeat=4))
        register=sum(k*diagread(k*h,l*b) for k,l in itertools.product((-1,1),repeat=2))/(4j)
        scores=[];physical=0;bare=0
        for ix,x in enumerate(words):
            for iy,y in enumerate(words):
                sa=sum(E[i]-E[j] for i,j in zip(x,y))/m
                sc=sum(E[i]*E[j] for i,j in zip(x,y))/m
                mask=mp.sin(h*sa)*mp.cos(b*sc)
                orig=X[ix]*mp.conj(X[iy]);old=Y[ix]*mp.conj(Y[iy])
                assert abs(orig-old*mp.exp(1j*mp.mpf('1e-80')*n*m*sa))<mp.mpf('1e-106')
                physical+=mask*orig;bare+=mask*old;ct['literal_tau_pair_winding_and_nonlinear_cutoff']+=1
        assert abs(physical-register)<mp.mpf('1e-104')
        rec.append(dict(n=n,m=m,abs_fixed_minus_bare=mp.nstr(abs(physical-bare),12)))
        if n!=7: assert abs(physical-bare)>mp.mpf('1e-90')
        ct['true_unaveraged_four_trace_readers']+=1
    return rec
def dual():
    # Finite convex invariant-measure model: edge nonseparation and l.s.c. constrained cost.
    from scipy.optimize import linprog
    n=10;pts=rng.uniform(-1,1,(n,2));cost=rng.uniform(.15,1.9,n);pts[0]=0;cost[0]=0
    for r in (1,2):
        cap=r/2
        for p in list(pts)+[np.zeros(2)]+list(rng.uniform(-1.5,1.5,(75,2))):
            a=linprog(cost,A_ub=[cost],b_ub=[cap],A_eq=np.vstack((np.ones(n),pts.T)),b_eq=[1,*p],bounds=(0,None),method='highs')
            # Vertices of a simplex cut by one plane: feasible vertices and pair-edges at cap.
            verts=[(q,c) for q,c in zip(pts,cost) if c<=cap]
            for i,j in itertools.combinations(range(n),2):
                if (cost[i]-cap)*(cost[j]-cap)>=0:continue
                t=(cap-cost[j])/(cost[i]-cost[j]);verts.append((t*pts[i]+(1-t)*pts[j],cap))
            b=linprog([p[0],p[1],1],A_ub=[[q[0],q[1],-1] for q,c in verts],b_ub=[-(r-2*c) for q,c in verts],bounds=[(None,None)]*3,method='highs')
            # x=-l; objective z+p.x; constraints z >= D(v)-v.x? explicitly use x=l and objective z-p.l
            b=linprog([-p[0],-p[1],1],A_ub=[[q[0],q[1],-1] for q,c in verts],b_ub=[-(r-2*c) for q,c in verts],bounds=[(None,None)]*3,method='highs')
            if a.success:assert b.success and abs(b.fun-(r-2*a.fun))<1e-8;ct['compact_hypograph_duality_inside']+=1
            else:assert b.status==3;ct['compact_hypograph_duality_outside']+=1
flags();rec=physical();dual()
print(json.dumps(dict(counts=ct,native=rec,scope='Finite controls only; TRACE2247 is an analytic input.'),sort_keys=True,indent=2))
