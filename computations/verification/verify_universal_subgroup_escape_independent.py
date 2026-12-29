#!/usr/bin/env python3
"""Independent exact finite subgroup, torsion, and digit geometry for e579cbc0."""
import os,sys
if sys.flags.optimize or os.environ.get("PYTHONOPTIMIZE","") not in ("","0"):
    raise SystemExit("REFUSED: optimized interpreter")
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import random,json,hashlib,itertools
import numpy as np
from scipy.linalg import schur
SHA="e579cbc09b7673b8fb7da47f94256e2f5019c47aea06177edaacd7b4935382fd"
def ck(q,m):
    if not q:raise RuntimeError(m)
def torsion():
    rng=random.Random(1878125)
    L=((3,-4),(-2,3))
    def add(a,b,q):return ((a[0]+b[0])%q,(a[1]+b[1])%q)
    def group(q,gens):
        G={(0,0)};todo=[(0,0)]
        while todo:
            x=todo.pop()
            for g in gens:
                y=add(x,g,q)
                if y not in G:G.add(y);todo.append(y)
        return G
    def dist(x,q):return max(min(t,q-t) for t in x)
    n=0;odd=0;even=0;active=0;maxshort=0.
    for q in (2,3,4,5,7,9,11,13,16,19,23,25,31,37,41,81):
      for _ in range(24):
        G=group(q,[(rng.randrange(q),rng.randrange(q)) for j in range(rng.choice((1,2)))])
        if len(G)==1:continue
        for J in (1,7,19):
            hit=0
            dates=[0]*J
            for z in G:
                x=z;good=0
                for j in range(J):
                    a=int(10*dist(x,q)>=q);good+=a;dates[j]+=a
                    x=tuple(sum(L[i][r]*x[r] for r in range(2))%q for i in range(2))
                hit=max(hit,good)
            ck(all(2*z>=len(G) for z in dates),"every transformed finite group has active mass >=1/2")
            ck(4*hit>=J,"some actual active torsion point")
            active+=1
        if len(G)%2:
            x=min(G-{(0,0)},key=lambda a:dist(a,q));sx=dist(x,q)
            pre=[y for y in G if ((2*y[0])%q,(2*y[1])%q)==x]
            ck(len(pre)==1,"odd subgroup doubling bijection")
            y=pre[0]
            # Half-lattice distance to y; exact doubled denominator arithmetic.
            vals=[]
            for a,b in itertools.product((0,1),repeat=2):
                ds=[]
                for T,k in zip(y,(a,b)):
                    v=(2*T-q*k)%(2*q);ds.append(min(v,2*q-v))
                vals.append((max(ds),(a,b)))
            best=min(vals)
            ck(best[0]==sx and best[1]!=(0,0),"shortest nonzero half-preimage near nonzero half-period")
            ck(sx*sx*len(G)<=4*q*q,"box shortest-element bound")
            maxshort=max(maxshort,float(sx*sx*len(G)/F(q*q)));odd+=1
        else:
            ck(any(x!=(0,0) and all(2*t%q==0 for t in x) for x in G),"even group nonzero half-period")
            even+=1
        n+=1
    return dict(subgroups=n,odd_half_preimages=odd,even_half_periods=even,active_checks=active,shortest_pigeonhole_bound=4)
# Exact quadratic rationals, using integer sqrt for floor.
class Q:
    def __init__(self,a=0,b=0):self.a=F(a);self.b=F(b)
    def __add__(self,x):
        if not isinstance(x,Q):x=Q(x)
        return Q(self.a+x.a,self.b+x.b)
    __radd__=__add__
    def __neg__(self):return Q(-self.a,-self.b)
    def __sub__(self,x):return self+-x if isinstance(x,Q) else self+Q(-x)
    def __rsub__(self,x):return -self+x
    def __mul__(self,x):
        if not isinstance(x,Q):x=Q(x)
        return Q(self.a*x.a+2*self.b*x.b,self.a*x.b+self.b*x.a)
    __rmul__=__mul__
    def round(self):
        a=self.a+F(1,2);b=self.b;d=a.denominator*b.denominator;aa=int(a*d);bb=int(b*d)
        s=isqrt(2*bb*bb);s=-s-1 if bb<0 else s
        return (aa+s)//d
B=((3,2),(4,3));Bi=((3,-2),(-4,3));I=((1,0),(0,1))
def mm(a,b):return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def mv(A,x):return tuple(sum(a*b for a,b in zip(row,x)) for row in A)
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def size(a):return sum(map(abs,a))
def digit_checks():
    rng=random.Random(12532129);n=0;stepcount=0;maxratio=F(0);maxdigit=0
    for exponent in (1,2,7,19,41,80,151):
        R=41**exponent
        for m in range(30):
            h=(rng.randrange(-R,R+1),rng.randrange(-R,R+1));x,y=h
            st=(Q(F(x,2),-F(y,4)),Q(F(y,2),-F(x,2)))
            un=sub(tuple(Q(v) for v in h),st)
            u0=tuple(a.round() for a in un);s0=tuple(a.round() for a in st)
            path=[];rem=sub(sub(h,u0),s0)
            for i,v in enumerate(rem):path.extend([(i,0,1 if v>0 else -1)]*abs(v))
            for vec,C,D,sign in ((un,Bi,B,1),(st,B,Bi,-1)):
                for j in range(500):
                    a=tuple(z.round() for z in vec);nv=mv(C,vec);b=tuple(z.round() for z in nv)
                    d=sub(a,mv(D,b));maxdigit=max(maxdigit,size(d))
                    ck(size(d)<=12,"bounded signed lattice digits")
                    for i,v in enumerate(d):path.extend([(i,j*sign,1 if v>0 else -1)]*abs(v))
                    vec=nv
                    if a==b==(0,0):break
                else:raise RuntimeError("no digit termination")
            cache={0:I}
            def power(j):
                if j not in cache:
                    C=B if j>0 else Bi;z=I;k=abs(j)
                    while k:
                        if k&1:z=mm(z,C)
                        C=mm(C,C);k//=2
                    cache[j]=z
                return cache[j]
            pos=(0,0);total=0
            for i,j,sgn in path:
                p=power(j);d=tuple(sgn*p[r][i] for r in range(2));comp=tuple(p[r][1-i] for r in range(2))
                total+=size(d)+size(comp);pos=add(pos,d)
            ck(pos==h,"exact signed boosted digit sum")
            ck(total<=400*R,"whole path including companion length")
            ck(len(path)<=30*(R.bit_length()+2),"logarithmic path count")
            maxratio=max(maxratio,F(total,R));n+=1;stepcount+=len(path)
    return dict(signed_paths=n,all_edges=stepcount,digit_size_upper_bound=12,path_and_companion_upper_bound=400)
def paired_spectral():
    rng=np.random.default_rng(15221878);n=0;zeros=0;maxerr=0.
    op=lambda a:np.linalg.norm(a,2)
    for shape in ((2,3),(3,3),(1,5),(4,7)):
      a,b=shape;k=a*b;d=2
      pts=list(itertools.product(range(a),range(b)));idx={v:i for i,v in enumerate(pts)}
      sig=[idx[((x+1)%a,y)] for x,y in pts];pi=[idx[(x,(y+1)%b)] for x,y in pts]
      for seed in range(4):
        def unitary():
            Z=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d));return np.linalg.qr(Z)[0]
        M=[]
        for perm in (sig,pi):
            U=np.zeros((k*d,k*d),complex)
            for j,p in enumerate(perm):U[p*d:(p+1)*d,j*d:(j+1)*d]=unitary()
            M.append(U)
        U,V=M
        tu,qu=schur(U,output="complex");tv,qv=schur(V,output="complex")
        eu=np.diag(tu);ev=np.diag(tv);w=abs(qu.conj().T@qv)**2/(k*d)
        ck(abs(w.sum()-1)<1e-12 and w.min()>=0,"positive joint spectral law")
        for p,q in itertools.product(range(-5,6),repeat=2):
            direct=np.trace(np.linalg.matrix_power(U,p)@np.linalg.matrix_power(V,q))/(k*d)
            joint=np.sum(w*(eu**p)[:,None]*(ev**q)[None,:])
            er=abs(direct-joint);maxerr=max(maxerr,float(er));ck(er<2e-12,"ordered signed spectral law")
            if p%a or q%b:
                ck(abs(direct)<1e-12,"exact block permutation annihilator")
                zeros+=1
            n+=1
        ck(op(U@V-V@U)>1e-4,"internal matrices need not commute")
    return dict(ordered_mixed_moments=n,annihilator_zero_moments=zeros,mixed_error_upper_bound=2e-12)
def main():
    for path in (Path(__file__).with_name("native_inverse_polylogarithmic_escape_from_every_proper_closed_projective_subgroup.md"),Path(__file__).parent.parent/"coherent"/"native_inverse_polylogarithmic_escape_from_every_proper_closed_projective_subgroup.md"):
        if path.is_file():ck(hashlib.sha256(path.read_bytes()).hexdigest()==SHA,"wrong present source")
    return dict(status="PASS",source_sha256=SHA,torsion=torsion(),digits=digit_checks(),ordered_spectral=paired_spectral(),scope="independent exact finite torsion active/half-preimage and signed huge lattice digits, noncommuting represented block pair positive eigenprojection moments; no full balanced stabilizer rigidity")
if __name__=="__main__":print(json.dumps(main(),indent=2,sort_keys=True))
