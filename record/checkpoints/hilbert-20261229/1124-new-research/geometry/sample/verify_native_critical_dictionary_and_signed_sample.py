#!/usr/bin/env python3
"""Independent exact arithmetic controls and native-feature/Haar finite stress models.
No Monte Carlo is represented as verification of a native asymptotic threshold."""
if not __debug__: raise RuntimeError('Assertions disabled')
from fractions import Fraction as Q
import collections,itertools, math,json
import numpy as np
rng=np.random.default_rng(4111319);checks=collections.Counter()
def ck(v,s):
    if not v:raise ArithmeticError(s)
    checks[s]+=1
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def inv(A):
    n=len(A); T=[[Q(z) for z in row]+[Q(j==i) for j in range(n)] for i,row in enumerate(A)]
    for i in range(n):
        q=next(j for j in range(i,n) if T[j][i]);T[i],T[q]=T[q],T[i]
        p=T[i][i];T[i]=[z/p for z in T[i]]
        for j in range(n):
            if j!=i:
                h=T[j][i];T[j]=[z-h*u for z,u in zip(T[j],T[i])]
    return [row[n:] for row in T]
# Exact Sherman-Morrison, signed Hölder deficit, and least-norm constraints.
for D in (2,3,4,5):
    for M in (D+1,2*D+1,3*D):
        for rep in range(7):
            A=[[int(i==j) for j in range(D)] for i in range(D)]
            A += [list(map(int,rng.integers(-2,3,size=D))) for i in range(M-D)]
            S=[[Q(sum(v[i]*v[j] for v in A),M) for j in range(D)] for i in range(D)]
            x=list(map(int,rng.integers(-3,4,size=D))); SI=inv(S)
            mu=[dot(row,x) for row in SI]; w=[dot(mu,row) for row in A]
            ck(all(sum(v[j]*u for v,u in zip(A,w))==M*x[j] for j in range(D)) and
               Q(sum(z*z for z in w),M)==dot(mu,x),"exact_least_norm")
            for lam in (Q(1,2),Q(1,7)):
                G=inv([[S[a][b]+lam*(a==b) for b in range(D)] for a in range(D)])
                br=[]
                for i,v in enumerate(A):
                    Si=[[S[a][b]-Q(v[a]*v[b],M)+lam*(a==b) for b in range(D)] for a in range(D)]
                    Gi=inv(Si);h=[dot(row,v) for row in Gi];r0=dot(v,h)/M;br.append(r0)
                    ck(all(Gi[a][b]-h[a]*h[b]/(M*(1+r0))==G[a][b]
                           for a in range(D) for b in range(D)),"exact_rank_one_inverse")
                ck(D-lam*sum(G[i][i] for i in range(D))==sum(z/(1+z) for z in br),"finite_resolvent_trace")
for d in (2,3,4):
    pts=list(itertools.product((-1,1),repeat=d))
    for M in (1,2,3):
        for policy in (0,1):
            # Also stress unbounded-leading-profile analog g with different magnitudes.
            g=[v[0] if not policy else v[0]+2*v[1] for v in pts]
            Z=[tuple(s*x for x in v) for v,s in zip(pts,g)]
            b=[Q(sum(z[i] for z in Z),len(Z)) for i in range(d)]
            V=[[Q(sum((z[i]-b[i])*(z[j]-b[j]) for z in Z),len(Z)) for j in range(d)] for i in range(d)]
            residual=[]
            for ids in itertools.product(range(len(pts)),repeat=M):
                W=[Z[j] for j in ids];R=[Q(sum(z[k] for z in W),M)-b[k] for k in range(d)]
                residual.append(dot(R,R))
                for i in range(M):
                    v0=pts[ids[i]];g0=g[ids[i]]
                    other=[R[k]-Q(g0*v0[k],M) for k in range(d)]
                    ck(dot(R,v0)-dot(other,v0)==Q(d*g0,M),"exact_leave_one_self")
            avg=sum(residual)/len(residual);var=sum((v-avg)**2 for v in residual)/len(residual)
            trace=sum(V[i][i] for i in range(d)); tracesq=sum(t*t for row in V for t in row)
            flat=[dot([z[i]-b[i] for i in range(d)],[z[i]-b[i] for i in range(d)]) for z in Z]
            var1=sum((z-trace)**2 for z in flat)/len(flat)
            ck(avg==trace/M and var==var1/M**3+2*(M-1)*tracesq/M**3,"exact_signed_residual_variance")
# Casimir metric: full mixed tensor slot speeds equal the invariant quadratic form.
for n in (2,3,4,5):
    for p in (0,1,2,3):
        for q in (0,1,2):
            h=p+q
            if h==0:continue
            for z in (tuple(range(1,n+1)),tuple([0]*(n-1)+[1]),tuple(i*(-1)**i for i in range(n))):
                wt=sum((sum(z[i] for i in I[:p])-sum(z[i] for i in I[p:]))**2 for I in itertools.product(range(n),repeat=h))
                formula=Q(h*dot(z,z),n)+Q(((p-q)**2-h)*sum(z)**2,n*n)
                ck(Q(wt,n**h)==formula,"exact_casimir_orbit_metric")
# Sharpness of iid qualification: complete Hadamard rows are a deterministic
# sample of the Rademacher population achieving every norm's optimum at e_1.
for n in (2,4,8,16,32):
    H=np.array([[(-1)**((i&j).bit_count()) for j in range(n)] for i in range(n)])
    ck(np.array_equal(H@H.T,n*np.eye(n)) and np.array_equal(H[0]@H,n*np.eye(n)[0]),"deterministic_critical_sharp_witness")
# Exact isotropic coordinate-spike countermodel: even with 2D samples a proper
# codimension-one subspace is missed with probability (1-1/D)^(2D), not tiny.
for d in range(2,56):ck(Q(d-1,d)**(2*d)>Q(1,25),"spike_countermodel")
# Actual Haar-U(N) defining mixed dictionary: constant + sqrt(2N) entries, not iid coordinates.
def feature(U):
    n=len(U);return np.r_[1., np.sqrt(2*n)*U.real.ravel(),np.sqrt(2*n)*U.imag.ravel()]
def haar(n):
    z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));q,r=np.linalg.qr(z);d=np.diag(r);return q*(d/abs(d))
record=[]
for n in (3,5,8,12):
    dim=1+2*n*n;v=feature(np.eye(n))/math.sqrt(dim);alpha=2.;M=int(alpha*dim)
    vals=[]; ridge=[]
    for repeat in range(10):
        X=np.array([feature(haar(n)) for i in range(M)]);S=X.T@X/M
        ck(max(abs((X*X).sum(1)-dim))<2e-10,"exact_orbit_norm_diagnostic")
        w=X@np.linalg.solve(S,v)
        ck(np.linalg.norm(X.T@w/M-v)<1e-9 and abs((w@w/M)-v@np.linalg.solve(S,v))<1e-9,"haar_real_pulse_frame")
        vals.append(float(w@w/M))
        G=np.linalg.inv(S+.6*np.eye(dim))
        m=(-(.6+1-.5)+math.sqrt((.6+1-.5)**2+4*.6*.5))/(2*.6*.5)
        ridge.append(abs(G.trace()/dim-m))
        if repeat==0:
            K=dim-5;ck(np.linalg.matrix_rank(np.vstack([X[:K],v]))==K+1,"haar_subcritical_independence")
    record.append({"N":n,"feature_rank":dim,"mean_quadratic_cost_ratio_squared":round(float(np.mean(vals)),4),
                   "mean_trace_regularization_error":round(float(np.mean(ridge)),5)})
    ck(abs(np.mean(vals)-2)<.55 and max(ridge)<.08,"critical_mp_finite_stress")
print(json.dumps({"status":"PASS","checks":dict(sorted(checks.items())),"haar_controls_not_native_asymptotics":record},sort_keys=True))
