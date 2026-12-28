#!/usr/bin/env python3
"""Independent full finite histogram and nontrivial chronological return checks for aba15889."""
import os,sys
if sys.flags.optimize or os.environ.get("PYTHONOPTIMIZE","") not in ("","0"):
    raise SystemExit("REFUSED: optimized interpreter")
from fractions import Fraction as F
from collections import defaultdict
from pathlib import Path
import itertools,hashlib,json
import numpy as np
SHA="aba15889016159733382371943b6e59c945ebe29f1fd2595ba6cdd3654fb6e5f"
def ck(q,m):
    if not q:raise RuntimeError(m)
def poly_mul(a,b,K):
    c=defaultdict(F)
    for (i,j),x in a.items():
      for (k,l),y in b.items():
        if i+k<=K:c[i+k,j+l]+=x*y
    return {i:x for i,x in c.items() if x}
def fred_poly(eigen,K):
    a={(0,0):F(1)}
    for lam in eigen:
        z={(0,0):F(1)}
        for k in range(1,K+1):
            z[k,0]=lam**k;z[k,1]=-lam**k
        a=poly_mul(a,z,K)
    return a
def hist_add(H,key):
    if key is None:return H
    d=dict(H);d[key]=d.get(key,0)+1
    return tuple(sorted(d.items()))
def local(d,eigs,low,K,Dcut,ref):
    f=fred_poly(eigs,K//d);z={}
    for (k,r),a in f.items():
      for (l,s),b in f.items():
        j=k-l
        base=(k*d,l*d,r*d,s*d)
        if j==0:opts=[(None,F(1))]
        elif ref and abs(j)==1 and d>Dcut:opts=[((j,d,1),low),((j,d,2),1-low)]
        else:opts=[((j,d,0),F(1))]
        for key,w in opts:z[(*base,hist_add((),key))]=a*b*w
    return {k:x for k,x in z.items() if x}
def mul(A,B,K):
    C=defaultdict(F)
    for (a,b,r,s,H),v in A.items():
      for (c,d,t,u,G),w in B.items():
        if a+c<=K and b+d<=K:
            h=dict(H)
            for key,n in G:h[key]=h.get(key,0)+n
            C[a+c,b+d,r+t,s+u,tuple(sorted(h.items()))]+=v*w
    return {k:x for k,x in C.items() if x}
def divide_R(A,K):
    # R^-1=(1-x)(1-xTT') / ((1-xT)(1-xT')); exact finite power series, center only.
    G=defaultdict(F)
    for p in range(K+1):
      for q in range(K+1-p):
        for a,b in itertools.product((0,1),repeat=2):
          h=p+q+a+b
          if h<=K:G[h,p+b,q+b]+=(-1)**(a+b)
    G={k:v for k,v in G.items() if v}
    E=defaultdict(F)
    for (a,b,r,s,H),v in A.items():
        if a!=b:continue
        for (h,t,u),w in G.items():
            if a+h<=K:E[a+h,r+t,s+u,H]+=v*w
    return {k:v for k,v in E.items() if v}
def collapse(H):
    d=defaultdict(int)
    for (j,p,b),n in H:d[j,p,0]+=n
    return tuple(sorted(d.items()))
def complete_histogram_checks():
    total=0;margins=0;hist=0;soft=0;response=0
    cases=[
      (5,0,[(1,[F(2,7),F(-1,5)],F(3,10)),(2,[F(-2,9)],F(1,7)),(2,[F(1,6)],F(4,9))]),
      (6,1,[(1,[F(-1,4)],F(2,5)),(2,[F(3,13),F(-1,11)],F(0)),(2,[F(1,6)],F(5,8)),(3,[F(-1,7)],F(1))]),
      (5,0,[(1,[F(1,3)],F(1,4)),(1,[F(-1,6)],F(4,5)),(2,[F(1,9)],F(1,8))])]
    for K,cut,roots in cases:
        out=[]
        for refined in (False,True):
            A={(0,0,0,0,()):F(1)}
            for d,e,lo in roots:A=mul(A,local(d,e,lo,K,cut,refined),K)
            out.append(divide_R(A,K))
        ordinary,refined=out
        collapsed=defaultdict(F);row=defaultdict(F);col=defaultdict(F)
        HS=set();R1=defaultdict(F);R2=defaultdict(F)
        for (p,r,s,H),v in refined.items():
            H0=collapse(H);collapsed[p,r,s,H0]+=v
            if H:
                hp=sum(j*d*n for (j,d,b),n in H if j>0)
                hn=sum(-j*d*n for (j,d,b),n in H if j<0)
                lk=sum(d*n for (j,d,b),n in H if b==1)
                hk=sum(d*n for (j,d,b),n in H if b==2)
                ck(hp==hn and hp<=p and r<=p and s<=p and lk+hk<=2*p,"complete refined physical support")
                row[p,r,H]+=v;col[p,s,H]+=v;HS.add(H)
                if lk and hk:soft+=1
                for m in range(3,8):
                    N=3
                    if p<=m:
                        f=max(r+s-N,0)-max(N+p-r-s-m,0)+r*s*(int(r+s==N)+int(p==m and r+s<N))
                        R1[m,H0]+=f*v
            total+=1
        ck({k:v for k,v in collapsed.items() if v}==ordinary,"full marked-to-unmarked ratio, not just local terms")
        ck(all(not x for x in row.values()) and all(not x for x in col.values()),"every nonzero refined histogram has both zero margins")
        for (p,r,s,H),v in ordinary.items():
            if H:
              for m in range(3,8):
                if p<=m:
                    N=3;f=max(r+s-N,0)-max(N+p-r-s-m,0)+r*s*(int(r+s==N)+int(p==m and r+s<N))
                    R2[m,H]+=f*v
        ck(R1==R2,"actual centered shell response preserved by summing all soft refinements")
        margins+=len(row)+len(col);hist+=len(HS);response+=len(R1)
    ck(soft>0,"some complete histograms use both marker bins")
    return dict(full_refined_rational_coefficients=total,zero_margins=margins,histograms=hist,nontrivial_two_bin_coefficients=soft,collapsed_shell_responses=response)
def chronological_checks():
    rng=np.random.default_rng(81425)
    norm=lambda z:np.linalg.norm(z,2)
    def rand(a,b):return rng.normal(size=(a,b))+1j*rng.normal(size=(a,b))
    def block(a,b,v):
        x=rand(a,b);return v*x/max(norm(x),1e-30)
    dim=8;P=np.diag([1,1,0,0,0,0,0,0]);Q=np.eye(dim)-P
    parity=np.diag([1,1,1,1,1,1,-1,-1])
    maxprod=0.;maxtel=0.;nreturns=0;maxret=0.;nproducts=0
    for seed in range(8):
        A0=[];A1=[];A2=[];rot=[]
        for j in range(73):rot.append(np.linalg.qr(rand(2,2))[0])
        for j in range(72):
            A=np.zeros((dim,dim),complex)
            A[:2,:2]=rot[j+1]@np.diag([1,.47] if j%2==0 else [.47,1])@rot[j].conj().T
            # Both P→R and S→P are nonzero, but R is an invariant inner
            # subspace, so every zero-order connected return vanishes.
            A[2:4,:2]=block(2,2,.13);A[:2,4:6]=block(2,2,.11)
            A[2:4,2:4]=block(2,2,.23);A[4:6,4:6]=block(2,2,.24)
            A[2:4,4:6]=block(2,2,.06);A[6:8,6:8]=block(2,2,.27)
            R=rand(dim,dim);R=(R-parity@R@parity)/2;R*=.07/norm(R)
            A0.append(A);A1.append(R);A2.append(block(dim,dim,.04))
        ck(all(norm(A0[j][:2,:2]@A0[j-1][:2,:2])<.48 for j in range(1,len(A0))),"two-date vacuum damping despite one-date norm one")
        def ret(A,i,j):
            x=Q@A[i]@P
            for k in range(i+1,j):x=Q@A[k]@x
            return P@A[j]@x
        for i,j in [(0,1),(3,5),(11,19),(30,45),(55,68)]:
            ck(norm(ret(A0,i,j))<1e-13,"nontrivial zero-order connectivity")
            first=np.zeros((dim,dim),complex)
            for k in range(i,j+1):
                aa=A0[:];aa[k]=A1[k];first+=ret(aa,i,j)
            ck(norm(first)<1e-13,"first-order odd parity")
            for N in (41,41**2,41**3):
                aa=[x+y/np.sqrt(N)+z/N for x,y,z in zip(A0,A1,A2)]
                s=N*norm(ret(aa,i,j))/((j-i+1)**2*.4**max(j-i-3,0))
                ck(s<1,"geometric connected return weighted tariff")
                maxret=max(maxret,float(s));nreturns+=1
        for N in (41,41**2,41**3):
            A=[x+y/np.sqrt(N)+z/N for x,y,z in zip(A0,A1,A2)]
            x=np.eye(dim,dtype=complex);pv=[P.copy()];q0=Q.copy()
            for v,a in enumerate(A,1):
                x=a@x;p=P@x
                rec=P@a@P@pv[-1]
                for i in range(v-1):rec+=ret(A,i,v-1)@pv[i]
                ini=q0.copy()
                for j in range(v-1):ini=Q@A[j]@ini
                rec+=P@a@ini
                err=norm(p-rec);maxtel=max(maxtel,float(err));ck(err<2e-12,"full chronological Volterra identity")
                pv.append(p)
                val=norm(x)/.83**v;maxprod=max(maxprod,float(val));ck(val<3,"damped whole word")
                nproducts+=1
        # A wrong order-zero path R→S, keeping both endpoints live, creates a return.
        wrong=A0[:];wrong[1]=wrong[1].copy();wrong[1][4:6,2:4]=np.eye(2)*.2
        ck(norm(ret(wrong,0,2))>1e-5,"actual connectivity negative control")
    return dict(whole_chronological_checks=nproducts,connected_return_checks=nreturns,max_volterra_identity_error=maxtel,max_geometric_return_tariff=maxret,max_damped_product_ratio=maxprod)
def main():
    for path in (Path(__file__).with_name("native_exact_w6_analytic_low_hit_shore_deletion_v2.md"),Path(__file__).parent.parent/"inverse"/"native_exact_w6_analytic_low_hit_shore_deletion_v2.md"):
        if path.is_file():ck(hashlib.sha256(path.read_bytes()).hexdigest()==SHA,"wrong present source")
    return dict(status="PASS",source_sha256=SHA,scope="independent full multi-orbit true formal Fredholm histogram/zero margins/centered shell response and nontrivial clock-by-clock Volterra/connected damping, not hard-hole/pin",histograms=complete_histogram_checks(),chronology=chronological_checks())
if __name__=="__main__":print(json.dumps(main(),indent=2,sort_keys=True))
