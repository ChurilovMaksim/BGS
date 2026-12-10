#!/usr/bin/env python3
"""Finite checks for the dephasing step, distinguishable from the actual asymptotic proof."""
from fractions import Fraction as Q
import hashlib,json,random,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1] / 'marked_energy_20261210'))
from replay_marked_energy_finite_all_time import native

def need(ok):
    if not ok:raise ArithmeticError("finite check failed")

def finite_exact():
    # Finite shift formula on fourth roots (exact Gaussian integers).
    root=((1,0),(0,1),(-1,0),(0,-1)); z=(0,0)
    def add(a,b):return a[0]+b[0],a[1]+b[1]
    def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
    def conj(a):return a[0],-a[1]
    def sm(g):
        a=z
        for b in g:a=add(a,b)
        return a
    rng=random.Random(274660);cnt=0;packs=0
    for _ in range(100):
        inds=rng.sample(range(4),rng.randint(2,4));w=[(rng.randint(1,5),rng.randint(-2,2)) for k in inds]
        for d in (0,1,3,7):
            M=rng.randint(0,49);T=rng.randint(2,40)
            S=lambda m:sm(mul(a,root[(m*k)%4]) for a,k in zip(w,inds))
            direct=sm(mul(S(m+d),conj(S(m))) for m in range(M+1,M+T+1))
            diag=sm(mul(mul(a,conj(a)),root[(d*k)%4]) for a,k in zip(w,inds))
            off=sm(mul(mul(mul(w[i],conj(w[j])),root[(d*k)%4]),
                       sm(root[(m*(k-l))%4] for m in range(M+1,M+T+1)))
                   for i,k in enumerate(inds) for j,l in enumerate(inds) if i!=j)
            need(direct==add(mul((T,0),diag),off))
            if T%4==0:need(off==z)
            cnt+=1
        P=rng.randint(11,99);n=rng.randint(2,min(22,P));ss=sorted(rng.sample(range(P),n))
        gap=lambda k,l:Q(min((k-l)%P,(l-k)%P),P)
        delta=min(gap(k,l) for k in ss for l in ss if k!=l)
        H=sum(Q(1,j) for j in range(1,n))
        for k in ss:need(sum(1/gap(k,l) for l in ss if k!=l)<=2*H/delta);packs+=1
    return cnt,packs

def actual_rows():
    import mpmath as mp
    mp.mp.dps=95; q=lambda a:mp.mpf(a.numerator)/a.denominator
    e=lambda x:mp.exp(2j*mp.pi*x);g=native();rows=[]
    for N in [3,5]:
        rt=[e(mp.mpf(h)/N) for h in range(N)]
        M=mp.matrix(N);inv8=pow(8,-1,N);inv2=pow(2,-1,N)
        for x in range(N):
            for y in range(N):M[x,y]=rt[-inv8*(3*x*x-2*x*y+3*y*y)%N]/mp.sqrt(N)
        def A(dx,dy):
            a=mp.matrix(N)
            for (k,l),(r,i) in g.items():
                ww=(q(r)+1j*q(i))*e((k*dx+l*dy)/N)*(-1 if k*l%2 else 1)
                for x in range(N):a[x,(x+l)%N]+=ww*rt[k*(x+inv2*l)%N]
            return a
        for tau_str in ['1e-80','0.001']:
            tau=mp.mpf(tau_str);K=mp.expm(1j*N*tau*A(0,0));U=K*M
            inv=U.H;rr=mp.sqrt(2);la=3+2*rr;R=5
            E=[]
            for j in [1,-1]:
                early=mp.eye(N);late=mp.eye(N)
                for t in range(R):
                    u=j*la**(-t)/2;s=-j*la**(-t-1)/2
                    De=mp.expm(1j*N*tau*A(u,-u/rr))*K.H
                    Dl=mp.expm(1j*N*tau*A(s,s/rr))*K.H
                    early=early*((U**t)*De*(inv**t))
                    late=((inv**(t+1))*Dl*(U**(t+1)))*late
                E.append(late*early)
            edge=(E[0]+E[1])/2
            ev,V=mp.eig(U);Vinv=mp.inverse(V);ae=Vinv*edge*V;w=[ae[i,i] for i in range(N)]
            f=lambda j:sum(wi*vi**j for wi,vi in zip(w,ev))
            # Direct finite matrix powers vs diagonalized decomposition, not an
            # enormous physical Bloch orbit and not the full (infinite) edge.
            for j in (1,N,2*N+3):
                u=(U**j)*edge;need(abs(sum(u[a,a] for a in range(N))-f(j))<mp.mpf('1e-75'))
            M0=2*N;T=31;errs=[]
            for d in [0,1,N]:
                direct=sum(f(m+d)*mp.conj(f(m)) for m in range(M0+1,M0+T+1))/(N*T)
                diag=sum(abs(w[k])**2*ev[k]**d for k in range(N))/N
                off=sum(w[k]*mp.conj(w[l])*ev[k]**d*(ev[k]*mp.conj(ev[l]))**(M0+1)
                        *(1-(ev[k]*mp.conj(ev[l]))**T)/(1-ev[k]*mp.conj(ev[l]))/(N*T)
                        for k in range(N) for l in range(N) if k!=l)
                errs.append(abs(direct-diag-off));need(errs[-1]<mp.mpf('1e-75'))
            rows.append(dict(N=N,tau=tau_str,R=R,window=T,mpmath_dps=mp.mp.dps,
                             max_geometric_identity_error=mp.nstr(max(errs),3)))
    return rows

if __name__=="__main__":
    exact,packing=finite_exact()
    print(json.dumps(dict(exact_gaussian_shift_cases=exact,exact_harmonic_packing_rows=packing,
          synthetic_seed=274660,physical_reduced_finite_edge_rows=actual_rows(),
          self_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
          exclusions=["R=5 finite edge only","stress coupling not BGS","no numerical limit proof"]),sort_keys=True))
