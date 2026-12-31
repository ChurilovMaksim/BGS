"""Independent finite tests for deterministic convex order and full-sharp doubleton operator seam."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
import itertools, json, math, sys
import numpy as np
from random import Random
from scipy.integrate import solve_ivp

def hist(point,n,L):
    # Direct interval arithmetic, with explicit event breakpoints rather
    # than a sampled origin mesh; duplicate roots remain labeled.
    pts=[x%n for x in point];zero=pts[0]-pts[0]
    ends=sorted(set([zero,n]+pts+[(x-L)%n for x in pts]))
    h=[zero for _ in range(len(pts)+1)]
    for a,b in zip(ends,ends[1:]):
        if b>a:
            t=(a+b)/2;count=sum((x-t)%n<L for x in pts)
            h[count]+=(b-a)/n
    return h

def tensor(a):return np.kron(np.kron(np.kron(a[0],a[1]),a[2]),a[3])
def norm(a):return float(np.linalg.norm(a,2))
def H(a):return a.conj().T
def diagonal(mask):return np.diag(np.asarray(mask,dtype=float)).astype(complex)
def positive_budget(A):return np.max(np.linalg.eigvalsh(A-np.eye(len(A))))<1e-8
def convex():
    rng=Random(625733); exact=repeated=ode=reverse=0;worst=0.
    for n in range(1,13):
        for _ in range(80):
            y=sorted(Q(rng.randrange(7*n),7) for _ in range(n));repeated+=len(set(y))<n
            for L in (Q(1,9),Q(n,2),Q(8*n,9),Q(1)):
                if not 0<L<n:continue
                h=hist(y,n,L)
                assert sum(h)==1 and sum(j*v for j,v in enumerate(h))==L
                for j in range(n):
                    d=[y[(i+j)%n]+((i+j)//n)*n-y[i] for i in range(n)]
                    assert sum(max(0,m-j)*v for m,v in enumerate(h))==sum(max(0,L-x) for x in d)/n
                    exact+=1
    # Exact hostile tied start for >half arcs: omitting wrap would give
    # n-j wrong short distance, including each coincidence twice.
    n=7;y=[Q(0)]*n;L=Q(5)
    assert sum(max(0,m-3)*v for m,v in enumerate(hist(y,n,L)))==Q(20,7)
    assert Q(20,7)!=L
    g=lambda r,s:(r/20)/math.sqrt(1+s*r)
    nrng=np.random.default_rng(625733)
    def drift(x):
        n=len(x);d=x[:,None]-x[None,:];np.fill_diagonal(d,n/2)
        a=np.pi/n/np.tan(np.pi*d/n);np.fill_diagonal(a,0)
        return a.sum(axis=1)
    for n in (2,3,5,7,9,13):
        for _ in range(12):
            w=nrng.lognormal(0,1.3,n);y=np.r_[0,np.cumsum(w[:-1])]*n/w.sum()+nrng.uniform(-2*n,2*n)
            times=(0.,.004,.08,.51)
            sol=solve_ivp(lambda s,x:drift(x),[0,times[-1]],y,rtol=2e-11,atol=2e-12,method='DOP853',t_eval=times)
            assert sol.success
            for L in (.17,1.,.51*n,.83*n):
                h=[hist(list(row),n,L) for row in sol.y.T]
                for j in range(n):
                    lim=[sum(max(0,m-j)*v for m,v in enumerate(a)) for a in h]
                    worst=max(worst,max(np.diff(lim)));assert max(np.diff(lim))<5e-9;ode+=1
            base=hist(list(y),n,1.)
            for s,z in zip(times[1:],sol.y.T[1:]):
                later=hist(list(z),n,1.)
                for u in sorted(set([0.,*range(1,n+1),*(g(r,s) for r in range(1,n+1))])):
                    left=sum(r*v for r,v in enumerate(base) if g(r,s)+1e-12>=u)
                    right=4*sum(r*v for r,v in enumerate(later) if r+1e-12>=u)
                    assert left<=right+2e-9;reverse+=1
    return dict(exact_stop_losses=exact,initial_tied_geometries=repeated,positive_age_stop_loss_curves=ode,size_biased_inverse_thresholds=reverse,max_monotonicity_defect=worst)

def doubleton():
    rng=np.random.default_rng(877182);budgets=expansions=rowcols=loss=geometries=0;worst=0.;strict=0
    for d in (2,3):
        identity=np.eye(d);Istar=np.eye(d**4)
        for rep in range(12):
            # One genuinely complex unitary, identical on all four tapes.
            M=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d));q,_=np.linalg.qr(M);W=tensor([q]*4)
            L=2+rep%3
            # Nonadaptive date-dependent observed code cells (including
            # empty cells). Spectator neighbourhoods may overlap.
            C=rng.integers(0,2,size=(L,2,d)); R=rng.integers(0,d,size=(L,2))
            near=lambda a,b,k: min((a-b)%d,(b-a)%d)<=k
            positions=list(itertools.product(range(d),repeat=4));As=[];Fs=[];Aparts=[]
            for t in range(L):
                P=[]
                for i in (0,1):
                    C0=C[t,0]==i;C1=C[t,1]==i
                    C2=[any(C0[a] and near(a,b,R[t,0]) for a in range(d)) for b in range(d)]
                    C3=[any(C1[a] and near(a,b,R[t,1]) for a in range(d)) for b in range(d)]
                    P.append([diagonal(C0),diagonal(C1),diagonal(C2),diagonal(C3)])
                A=sum(tensor(p) for p in P);F=diagonal([C[t,0,a]==C[t,1,b] and near(a,c,R[t,0]) and near(b,e,R[t,1]) for a,b,c,e in positions])
                assert norm(A@A-A)<1e-12 and norm(A@F-F)<1e-12;strict+=np.trace(A-F).real>0;geometries+=len(positions);As.append(A);Fs.append(F);Aparts.append(P)
            T_A=Istar.copy();T_F=Istar.copy()
            for A,F in zip(As,Fs):T_A=A@W@T_A;T_F=F@W@T_F
            expanded=np.zeros_like(T_A);col=np.zeros((d,d),complex);row=col.copy();zs=[]
            for u in itertools.product((0,1),repeat=L):
                Bs=[identity.copy() for a in range(4)]
                for t,i in enumerate(u):
                    for a in range(4):Bs[a]=Aparts[t][i][a]@q@Bs[a]
                col+=H(Bs[0])@Bs[0];row+=Bs[1]@H(Bs[1]);zs.append(norm(Bs[2])*norm(Bs[3]));expanded+=tensor(Bs)
            assert positive_budget(col) and positive_budget(row);budgets+=2
            assert norm(expanded-T_A)<1e-9;expansions+=1
            bound=math.sqrt(norm(col)*norm(row))*max(zs)
            assert norm(T_A)<=bound+1e-8;rowcols+=1;worst=max(worst,norm(T_A)-bound)
            # Impulse comparison on complex test states, even where an
            # exact sharp time product is larger than its envelope.
            for j in range(5):
                x=rng.normal(size=d**4)+1j*rng.normal(size=d**4);x/=np.linalg.norm(x)
                exact_loss=1-np.linalg.norm(T_F@x)**2;base_loss=1-np.linalg.norm(T_A@x)**2
                assert base_loss<=(1+math.sqrt(L))**2*exact_loss+1e-9;loss+=1
    assert strict>0
    return dict(operator_row_column_budgets=budgets,full_envelope_expansions=expansions,complex_row_column_operator_controls=rowcols,sharp_nested_loss_controls=loss,full_sharp_support_memberships=geometries,strict_envelope_date_gaps=int(strict),max_row_column_defect=worst)
if __name__=='__main__':print(json.dumps({'convex':convex(),'doubleton':doubleton()},indent=2,sort_keys=True))
