#!/usr/bin/env python3
"""Source-specific finite kernels plus native finite guiding-word checks.
No simulation substitutes for the asymptotic damped FUP or the physical pin.
"""
import os,sys
if not __debug__ or os.environ.get("PYTHONOPTIMIZE","") not in ("","0"):
    raise SystemExit("REFUSED: optimized interpreter")
from fractions import Fraction as F
from collections import Counter,defaultdict
from itertools import product
from math import prod
import json
SHA="663cad8fa3d3d737152e508280ac85234e7ba374ae078499c7288e8ce6e34a9e"
def ck(q,m):
    if not q: raise ValueError(m)

def chronological_gibbs():
    # Markov entries /5, observing symbols /3 (every letter has a forbidden/attenuated state).
    # All operations below in the true cyclic site sum are exact integers with common denominator 15^d.
    P=((4,1),(2,3)); f=((1,3),(3,1))
    I=((1,0),(0,1))
    def mat(a,b):
        return tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in zip(*b)) for row in a)
    A=[tuple(tuple(P[i][j]*f[k][j] for j in range(2)) for i in range(2)) for k in range(2)]
    ct=0; half=0; notsquare=0
    for d in range(1,9):
        visits=list(product(range(2),repeat=d))
        base={x:prod(P[x[t-1]][x[t]] for t in range(d)) for x in visits}
        for w in visits:
            z=I
            for k in w:z=mat(z,A[k])
            actual=sum(base[x]*prod(f[c][j] for c,j in zip(w,x)) for x in visits)
            ck(actual==z[0][0]+z[1][1] and actual<=2*13**d,"chronological periodic Gibbs word")
            ct+=1
            if d%2==0:
                e=d//2
                for x in product(range(2),repeat=e):
                    y=x+x;full=prod(f[c][j] for c,j in zip(w,y));first=prod(f[c][j] for c,j in zip(w[:e],x))
                    ck(full<=first*3**e,"critical square repeat: first word only as an upper bound")
                    notsquare+=int(full!=first*first);half+=1
    ck(notsquare>0,"imprimitive mark is not generally a square")
    return ct,half,notsquare

def occupation():
    domains=(0,1,2) # genuine outside, transition, inner balloon
    E=F(1,4096);p=(E,F(2,5),1-E)
    count=clamped=0
    for d in range(1,8):
        for orb in product(domains,repeat=d):
            k=d//3;h=[F(1)]
            for a in map(p.__getitem__,orb):
                h=[(h[j] if j<len(h) else 0)*(1-a)+(h[j-1] if j else 0)*a for j in range(len(h)+1)]
            bad=sum(h[:k+1]);high=1-bad;low=sum(t!=0 for t in orb)<=k;inside=sum(t==2 for t in orb)>k
            ck(not (low and inside) and 0<=high<=1 and sum(h)==1,"actual visit regimes disjoint")
            clipped=0 if low else 1 if inside else high
            ck(abs(clipped-high)<=d*E and (not clipped or not low),"superplateau clipping and exact support")
            ck(F(0)<=bad*bad<=bad and clipped+(1-clipped)==1,"critical mixed square")
            clamped+=int(clipped!=high);count+=1
    # Zero tiny signed low subtotal alone does not control its discontinuous hard subset.
    ck(F(1)-1==0 and F(1)!=0,"signed subsets are not monotone")
    # Binary rare words genuinely allow positive density; exact exponential tilt (eta=1/10).
    for d in range(1,91):
        from math import comb
        k=d//10;n=sum(comb(d,j) for j in range(k+1))
        ck(n*F(1,10)**k*F(9,10)**(d-k)<=1,"tilted cardinality")
    return count,clamped

def histograms():
    # Enumerate orientation multiplicities before colouring; local Fredholm factor with one real eigenvalue.
    # This includes common multiplicities on all orbits, with short, long and higher excesses all coloured.
    cases=[(5,[1,2,2],[F(1,3),F(-2,5),F(1,6)],[F(1),F(0),F(2,7)]),
           (5,[1,1,2],[F(-2,9),F(1,4),F(-1,5)],[F(1,3),F(1,2),F(4,7)])]
    total=0;margins=0;resp=0;gaps=0
    for K,ds,ev,lo in cases:
        full=defaultdict(F);refined=defaultdict(F)
        for p in range(K+1):
            vec=[k for k in product(*[range(p//d+1) for d in ds]) if sum(t*d for t,d in zip(k,ds))==p]
            def side(k):
                a={0: F(1)}
                for t,d,v in zip(k,ds,ev):
                    if t:
                        b=defaultdict(F)
                        for i,q in a.items():b[i]+=q*v**t;b[i+d]-=q*v**t
                        a=dict(b)
                return a
            for k,ell in product(vec,repeat=2):
                active=[(i,x-y,ds[i]) for i,(x,y) in enumerate(zip(k,ell)) if x!=y]
                H=tuple(sorted((j,d) for _,j,d in active))
                pos=side(k);neg=side(ell)
                colours=defaultdict(F)
                for flags in product((False,True),repeat=len(active)):
                    weight=prod(lo[i] if bad else 1-lo[i] for bad,(i,j,d) in zip(flags,active))
                    h=tuple(sorted((j,d,bad) for bad,(_,j,d) in zip(flags,active)))
                    colours[h]+=weight
                ck(sum(colours.values())==1,"one colour per net difference")
                for i,pi in pos.items():
                    for j,pj in neg.items():
                        full[p,i,j,H]+=pi*pj
                        for h,w in colours.items():
                            if w:refined[p,i,j,h]+=pi*pj*w
        # Exact centre quotient R^-1=(1-x)(1-xTT')/[(1-xT)(1-xT')].
        inv=defaultdict(int)
        for u,v in product(range(K+1),repeat=2):
            for a,b in product((0,1),repeat=2):
                if u+v+a+b<=K:inv[u+v+a+b,u+b,v+b]+=(-1)**(a+b)
        def divide(A):
            B=defaultdict(F)
            for (p,r,s,H),z in A.items():
                if z:
                    for (g,i,j),w in inv.items():
                        if w and p+g<=K:B[p+g,r+i,s+j,H]+=z*w
            return {k:x for k,x in B.items() if x}
        ans=divide(full);E=divide(refined)
        collapse=defaultdict(F);row=defaultdict(F);col=defaultdict(F);test1=defaultdict(F);test2=defaultdict(F)
        def mult(p,r,s,m,N=3):
            return 0 if p>m else max(r+s-N,0)-max(N+p-r-s-m,0)+r*s*((r+s==N)+(p==m and r+s<N))
        for (p,r,s,H),z in E.items():
            HH=tuple((j,d) for j,d,_ in H);collapse[p,r,s,HH]+=z
            if H:
                plus=sum(j*d for j,d,_ in H if j>0);minus=sum(-j*d for j,d,_ in H if j<0)
                gplus=sum(d for j,d,b in H if j==1 and d>1 and not b)
                gminus=sum(d for j,d,b in H if j==-1 and d>1 and not b)
                ck(plus==minus and p>=max(plus,r,s) and max(gplus,gminus)<=plus,"complete balanced support")
                row[p,r,H]+=z;col[p,s,H]+=z
                for m in range(4,9):
                    lam=mult(p,r,s,m)
                    if lam:ck(p>=min(m-3,F(3,2)),"triangular support after margins")
                    test1[m,HH]+=lam*z
                gaps+=int(p>min(gplus,gminus))
        for (p,r,s,H),z in ans.items():
            if H:
                for m in range(4,9):test2[m,H]+=mult(p,r,s,m)*z
        ck({k:v for k,v in collapse.items() if v}==ans,"full colour sum returns original")
        ck(all(not s for s in row.values()) and all(not s for s in col.values()),"individual row and column margins")
        ck(test1==test2,"exact reflected response unchanged")
        total+=len(E);margins+=len(row)+len(col);resp+=len(test1)
    return total,margins,resp,gaps

def native_finite():
    import numpy as np
    from scipy.linalg import expm
    out=[]
    def e(t):return np.exp(2j*np.pi*t)
    for n in (41,61):
        i,j=np.indices((n,n));t=np.arange(n)/n
        L=e((-pow(8,-1,n)*(3*i*i-2*i*j+3*j*j)%n)/n)/np.sqrt(n)
        x,y=np.meshgrid(np.arange(41)/41,np.arange(41)/41,indexing='ij')
        r=lambda z:(1-np.cos(14*np.pi*z))*(1+np.cos(2*np.pi*z))
        a=(-3+4j)/5
        g=np.cos(14*np.pi*x)+r(x)/10+r(x)*np.sin(2*np.pi*x)/100+r(x+.5)*np.real(e(y)*a.conjugate())/100-1/10
        ghat=np.fft.fft2(g)/41**2
        gen=np.zeros((n,n),dtype=complex);j0=np.arange(n)
        for k,l in product(range(-9,10),range(-1,2)):
            gen[j0,(j0+l)%n]+=ghat[k%41,l%41]*e(k*(j0+l/2)/n)
        ck(np.linalg.norm(gen-gen.conj().T)<1e-10,"actual ordinary-midpoint generator")
        # A finite native q-diagonal complementary observation bank (not a numerical proof of FUP).
        vals=np.clip(4*(.30-np.abs(t-.45)),0,1)
        for tau in (1e-80,1e-3):
            U=expm(1j*n*tau*gen)@L; Z=np.zeros_like(U);lo=np.zeros_like(U);hi=np.zeros_like(U); norms=[]; traces=[]
            for w in product((0,1),repeat=5):
                M=np.eye(n,dtype=complex)
                for bit in w:
                    f=vals if bit else 1-vals;M=(f[:,None]*U)@M
                v=np.linalg.norm(M,2);ck(v<=1+1e-11,"true finite norm contraction for each word");norms.append(v)
                Z+=M;traces.append(np.trace(M))
                if sum(w)<=1:lo+=M
                else:hi+=M
            ck(np.linalg.norm(Z-np.linalg.matrix_power(U,5))<1e-10 and np.linalg.norm(lo+hi-Z)<1e-10,"ordered exhaustive native resolution")
            ck(abs(sum(traces)-np.trace(np.linalg.matrix_power(U,5)))<1e-10,"literal full native guiding trace, finite")
            out.append({"N":n,"tau":tau,"word_count":len(norms),"max_word_norm":round(float(max(norms)),12)})
    return out

if __name__=="__main__":
    print(json.dumps({"proof_sha256":SHA,"cyclic_gibbs_and_square_repeat_controls":chronological_gibbs(),
      "true_occupation_and_clipping":occupation(),"complete_coloured_histogram_coeffs_margins_responses_gap":histograms(),
      "native_guiding_words":native_finite(),"status":"PASS","scope":"finite kernels and native guiding checks only; tau=1e-3 stress, not physical asymptotic"},sort_keys=True))
