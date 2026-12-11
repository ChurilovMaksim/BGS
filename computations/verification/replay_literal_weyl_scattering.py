#!/usr/bin/env python3
"""Direct native propagator on centered-label paths; independently complex midpoint Weyl chars."""
from replay_weyl_dirichlet_scattering import seq,ct,raw_t,ck
from itertools import product
from fractions import Fraction as F
from functools import lru_cache
import mpmath as mp,json

def R(x):return mp.mpf(x.numerator)/x.denominator if isinstance(x,F) else mp.mpf(x)
def ee(q):return mp.expjpi(2*R(q))
def nmax(A):return max(abs(q) for q in A)
def fmt(v):return mp.nstr(v,13) if v>mp.mpf('1e-140') else '<1e-140'
def phase_model(n,t):
    tau=mp.mpf(t);M=mp.matrix([[ee(F((-pow(8,-1,n)*(3*x*x-2*x*y+3*y*y))%n,n))/mp.sqrt(n) for y in range(n)] for x in range(n)])
    @lru_cache(None)
    def V(q0,p0):
        if not tau:return M
        q=R(q0);p=R(p0);A=mp.zeros(n);r=lambda z:(1-mp.cospi(14*z))*(1+mp.cospi(2*z))
        for x in range(n):
            v=(x+q)/n;A[x,x]=mp.cospi(14*v)+r(v)/10+r(v)*mp.sinpi(2*v)/100-mp.mpf('.1');w=mp.mpc(-3,-4)/1000*r(v+mp.mpf('.5')+mp.mpf(1)/(2*n))*mp.expjpi(2*p/n);A[x,(x+1)%n]+=w;A[(x+1)%n,x]+=mp.conj(w)
        return mp.expm(1j*n*tau*A)*M
    return V

def selected(n,l,t):
    # N=5, l=3: k=1 -> k'=-1, z'=z=0, unique bare t=7/35.
    U=phase_model(n,t)(0,0);vals=range(n);u=seq(l)[l];roots=[ee(F(i,n)) for i in vals];base=list(product(vals,repeat=l-1));amp=mp.zeros(u,1)
    for X,Y in product(vals,repeat=2): # both diagonal endpoints, initial X, final Y
        paths=[(X,)+b+(Y,) for b in base];a=[mp.fprod(U[x[j+1],x[j]] for j in range(l)) for x in paths];w=roots[(X+Y)%n]/n
        for i,x in enumerate(paths):
            for j,y in enumerate(paths):amp[raw_t(n,l,x,y)]+=w*a[i]*mp.conj(a[j])
    UU=U**l;exact=mp.fsum(roots[(X+Y)%n]*abs(UU[Y,X])**2 for X,Y in product(vals,repeat=2))/n
    ck(abs(exact-sum(amp))<mp.mpf('1e-130'),'all nonprincipal physical centered arc partition reconstructs actual original transition')
    if t=='0':ck(abs(amp[7]-1)<mp.mpf('1e-130') and sum(abs(amp[j]) for j in range(u) if j!=7)<mp.mpf('1e-130'),'unique genuinely nonprincipal bare transport')
    return dict(N=n,ell=l,tau=t,full_unchanged_weyl_amplitude=mp.nstr(exact,15),geometric_t7_amplitude=mp.nstr(amp[7],15),
        signed_other_cells_absolute=fmt(abs(exact-amp[7])),square_power_outside_t7=fmt(sum(abs(amp[j])**2 for j in range(u) if j!=7)),energy_check=fmt(abs(exact-sum(amp))))

def full(n,l,t):
    V=phase_model(n,t);U=V(0,0);u0=seq(l);u=u0[l];a=[F(0)]+[F(u0[l-i],u) for i in range(1,l)]+[F(0)];m=n*n;states=list(product(range(n),repeat=2));wlist=[(ct(k,n),ct(z,n)) for k,z in states];B=mp.zeros(m);wmat=[]
    for i,(k,z) in enumerate(wlist):
        W=mp.zeros(n)
        for x in range(n):
            y=(x+z)%n;val=ee(F(k*(2*x+z),2*n));W[x,y]=val;B[x*n+y,i]=val/mp.sqrt(n)
        wmat.append(W)
    ps=[];wunit=0
    for c in range(u):
        T=mp.eye(n)
        for i in range(1,l+1):
            T=V(-4*c*a[i],c*(3*a[i]-a[i-1]))*T
            if i==1:T=mp.diag([ee(F(c*x,n)) for x in range(n)])*T
        G=mp.zeros(m)
        for i,(_,z) in enumerate(wlist):
            Y=T*wmat[i]*T.H
            for j,(k,Z) in enumerate(wlist):
                f=mp.fsum(mp.conj(wmat[j][x,(x+Z)%n])*Y[x,(x+Z)%n] for x in range(n))/n
                G[j,i]=f*ee(F(c,n)*(a[1]*z+F(Z,u)))
        wunit=max(wunit,nmax(G.H*G-mp.eye(m)));ps.append(G)
    roots=[ee(F(j,u)) for j in range(u)];H=[]
    for t0 in range(u):H.append(mp.matrix([[mp.fsum(roots[(-t0*c)%u]*ps[c][i,j] for c in range(u))/u for j in range(m)] for i in range(m)]))
    paths=list(product(range(n),repeat=l+1));amps=[mp.fprod(U[x[i+1],x[i]] for i in range(l)) for x in paths];Z=[mp.zeros(m) for _ in range(u)]
    for i,x in enumerate(paths):
        for j,y in enumerate(paths):Z[raw_t(n,l,x,y)][x[-1]*n+y[-1],x[0]*n+y[0]]+=amps[i]*mp.conj(amps[j])
    Z=[B.H*X*B for X in Z];unit0=nmax(sum(Z,mp.zeros(m))-ps[0]);ck(unit0<mp.mpf('1e-130'),'true full centered path transfer')
    E=lambda v:mp.fsum(abs(q)**2 for X in v for q in X)/m
    Er=E(Z);Eh=E(H);rawgap=max(nmax(x-y) for x,y in zip(Z,H));row=mp.zeros(m);col=mp.zeros(m);cv=mp.zeros(m)
    for t0,F0 in enumerate(H):row+=F0*F0.H;col+=F0.H*F0;cv+=F0.H*H[(t0+1)%u]
    proj=max(nmax(row-mp.eye(m)),nmax(col-mp.eye(m)),nmax(cv));ck(max(abs(Eh-1),proj,wunit)<mp.mpf('1e-130'),'exact positive row/column normalized Parseval and nonzero cyclic shift')
    I=[i for i in range(u) if F(1,8)<=F(i,u)<=F(3,8)];si=[abs(x) for x in mp.svd(sum([Z[i] for i in I],mp.zeros(m)),compute_uv=False)]
    if t=='0':ck(rawgap<mp.mpf('1e-130') and max(min(abs(x),abs(x-1)) for x in si)<mp.mpf('1e-130'),'bare all subsets partial isometries')
    return dict(N=n,ell=l,tau=t,precision=mp.mp.dps,dual_character_count=u,doubled_spatial_words=len(paths)**2,
        independent_HS_unitarity_and_shift_convolution_error=fmt(max(wunit,proj)),original_full_channel_recovered_max_entry=fmt(unit0),
        centered_raw_vs_unwrapped_max_cell=fmt(rawgap),true_raw_total_squared_energy_deviation=fmt(abs(Er-1)),
        singular_values_actual_geometry_interval=[fmt(x) for x in si],bounded_geometry_interval=I)
if __name__=='__main__':
    mp.mp.dps=165
    rows=[full(3,3,t) for t in ['0','1e-80','0.037']];sample=[selected(5,3,t) for t in ['0','1e-80','0.037']]
    print(json.dumps(dict(scope='centered HS Schur endpoint gauge, complete physical finite Weyl transitions/positive power and filter singular values; stress coupling intentionally not the literal model',dense=rows,nonprincipal=sample),indent=2))
