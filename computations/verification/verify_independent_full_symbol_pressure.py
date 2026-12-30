#!/usr/bin/env python3
"""Independent full-symbol pressure: separated q/toroidal momentum binomial, SCC pruning, transposed exact inverse certificates."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import os,itertools,math,json
from fractions import Fraction as F
from collections import Counter
import numpy as np
from scipy import sparse
from scipy.sparse.csgraph import connected_components
from scipy.sparse.linalg import gmres
if not __debug__ or os.environ.get('PYTHONOPTIMIZE','') not in ('','0'):
    raise SystemExit('refuses optimization')
def check(v):
    if not v:raise AssertionError('independent full-symbol pressure check failed')
def cm(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def times(P,Q):
    z={}
    for i,a in P.items():
        for j,b in Q.items():
            w,t=cm(a,b);u,v=z.get(i+j,(0,0));z[i+j]=u+w,v+t
    return {i:a for i,a in z.items() if a!=(0,0)}
def scl(k,P):return {j:(k*z[0],k*z[1]) for j,z in P.items()}
def add(*PP):
    V={}
    for T in PP:
        for i,(a,b) in T.items():
            x,y=V.get(i,(0,0));V[i]=(x+a,y+b)
    return {i:z for i,z in V.items() if z!=(0,0)}
def rp(P):return {j:(k,0) for j,k in P.items()}
def two(j,s):return rp({0:2,j:s,-j:s})
Q0=times(two(7,1),two(1,-1));p0=times(two(7,-1),two(1,1))
U=add(rp({0:-80,-7:400,7:400}),scl(20,p0),times(p0,{-1:(0,1),1:(0,-1)}))
def powers(P,n=14):
    out=[{0:(1,0)}]
    for j in range(n):out.append(times(out[-1],P))
    return out
# 4000 g = 5 U(q) + Q0(q) [(-3-4i)e^ip +(-3+4i)e^-ip].
uq,qp,gam=powers(scl(5,U)),powers(Q0),powers({1:(-3,-4),-1:(-3,4)})
gp=[]
for j in range(15):
    poly={}
    for k in range(j+1):
        h=scl(math.comb(j,k),times(uq[j-k],qp[k]))
        for z,a in h.items():
            for y,b in gam[k].items():
                v,w=cm(a,b);x0,y0=poly.get((z,y),(0,0));poly[(z,y)]=x0+v,y0+w
    gp.append({i:x for i,x in poly.items() if x!=(0,0)})
C=Counter();Q=10**9;V=10**10
def coefficient(t):
    m=t.denominator*4000;Y=math.factorial(14)*m**14;fac=math.factorial
    F0=add(*(scl(t.numerator**j*m**(14-j)*(fac(14)//fac(j)),d) for j,d in enumerate(gp)))
    out={};loss=0
    def rnd(v):return (1 if v>=0 else -1)*((2*abs(v)*Q+Y)//(2*Y))
    for (x,y),(u,v) in F0.items():
        a,b=(rnd(u),rnd(v)) if abs(x)<=63 and abs(y)<=3 else (0,0)
        loss+=abs(a*Y-u*Q)+abs(b*Y-v*Q)
        if a or b:out[x,y]=(a,b)
    e=F(loss,Q*Y)+8*(abs(t)*F(11,10))**15/fac(15)
    check(e<F(2,10**6));C['exact_separable_full_symbol_coefficient_arrays']+=1
    return out,e
st=[(i,j) for i in range(-66,67) for j in range(-66,67) if abs(7*i+5*j)<=594 and abs(7*i-5*j)<=132]
ix={u:i for i,u in enumerate(st)};zero=ix[0,0];check(len(st)==4445)
# Independent direct dual predecessor graph u=C^(-1)v-gamma for full rectangular alphabet.
rows=[];cols=[];gs=[]
for i,(x,y) in enumerate(st):
    a=3*x-2*y;b=3*y-4*x
    for v in range(-3,4):
        for u in range(max(-63,a-66),min(63,a+66)+1):
            j=ix.get((a-u,b-v))
            if j is not None:rows.append(i);cols.append(j);gs.append((u,v))
check(len(gs)==685563)
known={F(63,40):(1575637,1575640),F(-63,40):(1634822,1634825),F(13,8):(1617644,1617647),F(-13,8):(1686472,1686475),F(67,40):(1661629,1661632),F(-67,40):(1741404,1741407)}
def rec(t):
    co,E=coefficient(t);g={},{}
    vi=np.array([co.get(k,(0,0)) for k in gs],dtype='int64');rr=np.array(rows);cc=np.array(cols)
    ok=(vi!=0).any(axis=1);rr=rr[ok];cc=cc[ok];vi=vi[ok]; full=sparse.csr_matrix((np.ones(len(rr)),(rr,cc)),shape=(len(st),len(st)))
    count,labels=connected_components(full,directed=True,connection='strong')
    subset=np.flatnonzero(labels==labels[zero]);sel=(labels[rr]==labels[zero])&(labels[cc]==labels[zero])
    trans={int(i):j for j,i in enumerate(subset)};rr=np.fromiter((trans[int(i)] for i in rr[sel]),dtype=int);cc=np.fromiter((trans[int(i)] for i in cc[sel]),dtype=int);vi=vi[sel]
    z=trans[zero];n=len(subset); other=np.array([i for i in range(n) if i!=z]);shift=lambda i:i-(i>z)
    fullr=sparse.csr_matrix((vi[:,0],(rr,cc)),shape=(n,n));fulli=sparse.csr_matrix((vi[:,1],(rr,cc)),shape=(n,n));mag=[]
    for a0,b0 in vi:
        h=int(a0)*int(a0)+int(b0)*int(b0);m=math.isqrt(h);mag.append(m+(m*m<h))
    fullw=sparse.csr_matrix((np.asarray(mag,float),(rr,cc)),shape=(n,n))
    D=(fullr.astype(float)+1j*fulli.astype(float))[other][:,other]/Q;Uw=fullw[other][:,other]/Q;Id=sparse.eye(n-1,format='csr')
    exact=[[] for j in other];B=[];b=[];c=[(0,0)]*(n-1);cw0=np.zeros(n-1,dtype=float);aa=None
    for ii,jj,(ax,by),m0 in zip(rr,cc,vi,mag):
        i=int(ii);j=int(jj);x,y=int(ax),int(by)
        if i==z and j==z:aa=x;check(y==0)
        elif i==z:b.append((shift(j),x,y,m0))
        elif j==z:c[shift(i)]=(x,y);cw0[shift(i)]=m0/Q
        else:exact[shift(i)].append((shift(j),x,y,m0))
    check(aa is not None)
    lo,hi=known[t];ql=lo*1000
    def solve(A,src):
        x,status=gmres(A,src,rtol=3e-13,atol=2e-15,maxiter=300,restart=64);check(status==0);return x
    Bmat=lo/1e6*Id-Uw
    p=[int(round(x*10**5)) for x in solve(Bmat,np.ones(n-1))]
    gaps=[ql*v-sum(m*p[j] for j,_,_,m in rs) for v,rs in zip(p,exact)];gap=min(gaps);check(gap>0 and min(p)>0)
    y1=[int(round(x*V)) for x in solve(Bmat,cw0+0.00001)]
    y2=[int(round(x*V)) for x in solve(Bmat,np.asarray(y1,float)/V+.00001)]
    for i,rs in enumerate(exact):
        ca,cb=c[i];cc2=math.isqrt(ca*ca+cb*cb);cmag=cc2+(cc2**2!=ca*ca+cb*cb)
        check(ql*y1[i]-sum(m*y1[j] for j,_,_,m in rs)>=V*cmag)
        check(ql*y2[i]-sum(m*y2[j] for j,_,_,m in rs)>=Q*y1[i])
    check(min(y1)>=0 and min(y2)>=0)
    deriv=F(sum(m*y2[j] for j,_,_,m in b),Q*V);check(deriv<F(182,1000))
    ccvec=np.array([complex(x,y)/Q for x,y in c]);gr=[]
    for az,sign in ((lo,-1),(hi,1)):
        qq=az*1000; v=solve(az/1e6*Id-D,ccvec);vr=[int(round(z.real*V)) for z in v];vv=[int(round(z.imag*V)) for z in v];err=0
        for i,rs in enumerate(exact):
            er=qq*vr[i]-V*c[i][0];ei=qq*vv[i]-V*c[i][1]
            for j,x,y,_ in rs:er-=x*vr[j]-y*vv[j];ei-=x*vv[j]+y*vr[j]
            err=max(err,abs(er)+abs(ei))
        scale=(qq-aa)*V-sum(x*vr[j]-y*vv[j] for j,x,y,_ in b)
        cost=sum(m*p[j] for j,_,_,m in b)*err; margin=sign*scale*gap-cost;check(margin>0);gr.append(margin)
    C['unbounded_signed_and_positive_inverse_certified_rows']+=5*len(other)
    return dict(t=str(t),origin_SCC=n,reverse_edges=len(vi),positive_gap=gap,derivative_upper_ppm=(deriv.numerator*10**6)//deriv.denominator+1,signed_endpoint_slacks=gr),E
def lg(x):
    # Independent positive integral enclosure via log(x)=2(z+z^3/3+...), with 38 terms and a termwise geometric overbound.
    z=(x-1)/(x+1);j=38;y=sum(2*z**(2*k+1)/(2*k+1) for k in range(j));return y,y+2*z**(2*j+1)/(1-z*z)
tbl=[];rs=[]
for t in (F(63,40),F(13,8),F(67,40)):
    x,e=rec(t);y,f=rec(-t);rs.extend((x,y));err=9*(e+f)+F(1,10**6)*(1+t)
    L=lg(F(known[t][0]*known[-t][0],10**12))[0]-err;U=lg(F(known[t][1]*known[-t][1],10**12))[1]+err
    tbl.append((t,L,U))
bounds={F(63,40):(9461727,9462182),F(13,8):(10035856,10036371),F(67,40):(10624621,10625217)}
for t,l,u in tbl:check(l>=F(bounds[t][0],10**7) and u<=F(bounds[t][1],10**7))
ll=F(582842712474,10**11);lu=ll+F(1,10**11);check((ll-3)**2<8<(lu-3)**2)
for lam,cap,d,e in (((lg(ll)[0],lg(lu)[1]+F(1,10**6)),F(1159,1000),F(1161,1000),F(1,1000)),(lg(F(6)),F(1168,1000),F(1170,1000),F(1,1000))):
    LL=[l+lam[0]/2-cap*t for t,l,u in tbl]; UU=[u+lam[1]/2-cap*t for t,l,u in tbl]
    check(LL[0]>UU[1] and LL[2]>UU[1] and min(LL[1],2*LL[1]-max(UU[0],UU[2]))>0);t,l,u=tbl[1]
    check((u+lam[1]/2)/t<d and 1-2*(t*d-u)/lam[1]<-e and 1-2*(t*F(6,5)-u)/lam[1]<-F(1,20))
    C['global_three_tilt_lower_support_and_upper_canonical_exponents']+=4
print(json.dumps(dict(**C,certificates=rs,status='PASS',scope='Independent full Gaussian-integer coefficients; exact SCC-return, reverse signed transfer endpoint and global convexity certificates. No new physical threshold claim.'),indent=2,sort_keys=True))
