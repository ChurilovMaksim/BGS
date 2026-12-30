#!/usr/bin/env python3
"""Directed integer certificate for the exact signed two-dimensional full-symbol toral pressure; floating point only proposes test vectors. No fitted physical data."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import sys,math,json,os
if not __debug__ or os.environ.get("PYTHONOPTIMIZE","") not in ("","0"):raise SystemExit("refuses disabled assertions")
from fractions import Fraction as F
import numpy as np
from scipy.sparse import csr_matrix
from collections import Counter
import itertools
C=Counter();K=14;H=63;P=3;G0=4000;Q=10**9;V=3*10**7
def add(*Ps):
    A={}
    for T in Ps:
        for i,(r,s) in T.items():
            a,b=A.get(i,(0,0));A[i]=(a+r,b+s)
    return {i:a for i,a in A.items() if a!=(0,0)}
def scale(k,T):return {j:(a*k,b*k) for j,(a,b) in T.items()}
def mul(P0,P1):
    A={}
    for (i,j),(a,b) in P0.items():
        for (u,v),(x,y) in P1.items():
            h=(i+u,j+v);r,s=A.get(h,(0,0));A[h]=r+a*x-b*y,s+a*y+b*x
    return {i:a for i,a in A.items() if a!=(0,0)}
def co(i,j):return {(i,j):(F(1,2),0),(-i,-j):(F(1,2),0)}
def sn(i,j):return {(i,j):(0,F(-1,2)),(-i,-j):(0,F(1,2))}
I={(0,0):(1,0)};c7=co(7,0);c1=co(1,0);s1=sn(1,0)
t0=add(c7,scale(F(-1,10),I),mul(mul(add(I,scale(-1,c7)),add(I,c1)),add(scale(F(1,10),I),scale(F(1,100),s1))))
kick=add(t0,scale(F(1,100),mul(mul(add(I,c7),add(I,scale(-1,c1))),add(scale(F(-3,5),co(0,1)),scale(F(4,5),sn(0,1))))))
raw=scale(G0,kick); assert all(F(a).denominator==F(b).denominator==1 for a,b in raw.values())
g={j:(int(a),int(b)) for j,(a,b) in raw.items()}
# Full Fourier powers are exact Gaussian integers, including all p-dependent signs.
gp=[I]
for j in range(K):gp.append(mul(gp[-1],g))
def ci(n,d):return (n+d-1)//d
def denround(a,D):return (2*a+D)//(2*D) if a>=0 else -((-2*a+D)//(2*D))
def coeff(t):
    m=t.denominator*G0;fac=math.factorial(K);D=fac*m**K
    f=add(*(scale(t.numerator**j*m**(K-j)*(fac//math.factorial(j)),gp[j]) for j in range(K+1)))
    out={};err=0
    for (i,j),(a,b) in f.items():
        aa,bb=(denround(Q*a,D),denround(Q*b,D)) if abs(i)<=H and abs(j)<=P else (0,0)
        err+=abs(a*Q-aa*D)+abs(b*Q-bb*D)
        if aa or bb:out[(i,j)]=(aa,bb)
    E=F(err,Q*D)+8*(abs(t)*F(11,10))**(K+1)/math.factorial(K+1)
    assert 8*E<F(1,20)
    assert all(out.get((-i,-j),(0,0))==(a,-b) for (i,j),(a,b) in out.items())
    # exp(-2)>1/8; pointwise e^(-9E) f <= exp(tg) <= e^(9E) f.
    return out,E
B=H+P
states=[(r,s) for r in range(-B,B+1) for s in range(-B,B+1) if abs(7*r+5*s)<=9*B and abs(7*r-5*s)<=2*B]
X=np.array(states);ii={s:j for j,s in enumerate(states)};I0=ii[(0,0)];idx=np.full((2*B+1,2*B+1),-1,dtype='int64');idx[X[:,0]+B,X[:,1]+B]=np.arange(len(X));mask=np.nonzero(np.arange(len(X))!=I0)[0]; kk=[];rows=[];cols=[]
for k in range(-H,H+1):
 for l in range(-P,P+1):
    a=3*(X[:,0]+k)+2*(X[:,1]+l);b=4*(X[:,0]+k)+3*(X[:,1]+l)
    i=np.where((abs(a)<=B)&(abs(b)<=B))[0];j=idx[a[i]+B,b[i]+B];sel=(j>=0)
    rows.extend(i[sel]);cols.extend(j[sel]);kk.extend([(k+H)*(2*P+1)+l+P]*int(np.sum(sel)))
rows=np.array(rows);cols=np.array(cols);kk=np.array(kk)
def maxabs(x):return max(abs(int(np.min(x,initial=0))),abs(int(np.max(x,initial=0))))
lim=2**63-1
def dot1(a,b):
    # one sparse row, with both signs.
    assert sum(abs(int(i)) for i in a)*maxabs(b)<lim
    return int(a@b)
def pack(t):
    co,E=coeff(t);L=[co.get((k,l),(0,0)) for k in range(-H,H+1) for l in range(-P,P+1)]; Lr=np.array([i for i,j in L],dtype='int64');Li=np.array([j for i,j in L],dtype='int64')
    def cceil(a,b):
        n=a*a+b*b;r=math.isqrt(n);return r+int(r*r!=n)
    Lw=np.array([cceil(a,b) for a,b in L]);shape=(len(X),)*2
    Tr=csr_matrix((Lr[kk],(rows,cols)),shape=shape);Ti=csr_matrix((Li[kk],(rows,cols)),shape=shape);U=csr_matrix((Lw[kk],(rows,cols)),shape=shape)
    Dr=Tr[mask][:,mask].tocsr();Di=Ti[mask][:,mask].tocsr();Uw=U[mask][:,mask].tocsr()
    ar=int(Tr[I0,I0]);assert int(Ti[I0,I0])==0
    br=Tr[I0,mask].toarray().ravel();bi=Ti[I0,mask].toarray().ravel();bw=U[I0,mask].toarray().ravel();cr=Tr[mask,I0].toarray().ravel();cc=Ti[mask,I0].toarray().ravel();cw=U[mask,I0].toarray().ravel()
    rownorm=int(np.max(U@np.ones(len(X),dtype='int64')));assert rownorm<50*Q
    def ip(A,v):
        assert rownorm*maxabs(v)<lim//3
        return A@v
    D=(Dr.astype(float)+1j*Di.astype(float))/Q;dw=Uw.astype(float)/Q;bb=(br.astype(float)+1j*bi)/Q;c=(cr.astype(float)+1j*cc)/Q
    # Proposal only. Certify sign later for both endpoints and derivative sign on the whole half-line.
    V0=np.zeros(len(X),dtype=complex);V0[I0]=1;T=(Tr.astype(float)+1j*Ti.astype(float))/Q
    for j in range(150):
        V0=T@V0;approx=V0[I0].real;V0/=approx
    denom=10**6;rt=[F(math.floor(approx*denom)-1,denom),F(math.ceil(approx*denom)+1,denom)]
    rlo=rt[0];r=float(rlo)
    def fixed(w):
        x=np.zeros(len(mask))
        for _ in range(270):x=(w+dw@x)/r
        return x
    # Positive arbitrary rational certificate of strict contraction and two-resolvent derivative bound.
    p=np.ceil(10**5*fixed(np.ones(len(mask)))).astype('int64');assert min(p)>0
    g=int(rlo*Q);assert F(g,Q)==rlo
    assert g*maxabs(p)<lim//3
    assert (g+rownorm)*maxabs(p)<lim
    gap=int(np.min(g*p-ip(Uw,p)));assert gap>0
    v1=np.ceil(V*fixed(cw/Q+1e-4)).astype('int64');v2=np.ceil(V*fixed(v1/V+1e-4)).astype('int64')
    assert V*maxabs(cw)<lim//4 and Q*maxabs(v1)<lim//4
    for u,v in ((v1,V*cw),(v2,Q*v1)):
        assert (g+rownorm)*maxabs(u)+maxabs(v)<lim
        assert g*maxabs(u)<lim//3 and np.min(g*u-ip(Uw,u)-v)>=0
    deriv=dot1(bw,v2);assert deriv<Q*V and deriv>=0
    out=[]
    for rtest in rt:
        aq=int(rtest*Q);assert F(aq,Q)==rtest
        z=c*0
        for j in range(200):z=(c+D@z)/float(rtest)
        vr=np.rint(V*z.real).astype('int64');vi=np.rint(V*z.imag).astype('int64')
        assert aq*max(maxabs(vr),maxabs(vi))<lim//4 and Q*V<lim//4
        assert (aq+2*rownorm)*(maxabs(vr)+maxabs(vi))+V*(maxabs(cr)+maxabs(cc))<lim
        er=aq*vr-ip(Dr,vr)+ip(Di,vi)-V*cr
        ei=aq*vi-ip(Dr,vi)-ip(Di,vr)-V*cc
        e=int(np.max(abs(er)+abs(ei)))   # vector infinity scalar residual, abs1 dominates abs2
        ss=(aq-ar)*V-dot1(br,vr)+dot1(bi,vi)
        cost=dot1(bw,p)*e
        assert (ss*gap < -cost) if rtest==rt[0] else (ss*gap > cost)
        out.append((str(rtest),int(np.sign(ss)),int(abs(ss)*gap-cost)))
    C['signed_resolvent_rows_checked']+=2*len(mask);C['positive_derivative_and_contraction_rows']+=3*len(mask)
    return rt,E,dict(t=str(t),error_upper_in_millionths=ci(E.numerator*10**6,E.denominator),radii=out,derivative_upper_thousandths=ci(deriv*1000,Q*V),min_positive_contraction_gap=gap)
# Log enclosures: expand 2*atanh((x-1)/(x+1)), with positive geometric remainder.
def logi(x):
    z=(x-1)/(x+1);assert 0<=z<1
    n=72;l=2*sum(z**(2*j+1)/(2*j+1) for j in range(n))
    return l,l+2*z**(2*n+1)/((2*n+1)*(1-z*z))
tabs=[];out=[]
for t in [F(63,40),F(13,8),F(67,40)]:
    A,E,p=pack(t);B0,F0,m=pack(-t)
    error=9*(E+F0)+F(1,10**6)*(1+t);l=logi(A[0]*B0[0])[0]-error;u=logi(A[1]*B0[1])[1]+error
    # one-dimensional outward rational rounding suffices for all downstream operations.
    sm=10**7;low=F((sm*l.numerator)//l.denominator,sm);up=F(ci(sm*u.numerator,u.denominator),sm)
    tabs.append((t,low,up));out.extend((p,m))
    print("tilt",t,str(low),str(up),file=sys.stderr,flush=True)
lm=F(582842712474,10**11);lp=lm+F(1,10**11)
assert (lm-3)**2<8<(lp-3)**2
h=[logi(lm)[0],logi(lp)[1]];H6=logi(F(6))
def floor_n(x,n=10**10):return F(x.numerator*n//x.denominator,n)
def ceil_n(x,n=10**10):return F(ci(x.numerator*n,x.denominator),n)
h=list(map(lambda a:floor_n(a[0]) if a[1]==0 else ceil_n(a[0]),zip(h,[0,1])))
H6=[floor_n(H6[0]),ceil_n(H6[1])]
conv=[]
for name,la,c,d in [('sharp_geometric', [h[0],h[1]+F(1,10**6)],F(1159,1000),F(1161,1000)),('conservative_log_6',H6,F(1168,1000),F(117,100))]:
    L=[l+la[0]/2-c*t for t,l,u in tabs];U=[u+la[1]/2-c*t for t,l,u in tabs]
    assert L[0]>U[1] and L[2]>U[1] and 2*L[1]>max(U[0],U[2]) and L[1]>0
    assert (tabs[1][2]+la[1]/2)/tabs[1][0]<d
    conv.append(dict(name=name,diameter_bracket=[str(c),str(d)],lower_convex_guard=[str(min(L[0]-U[1],L[2]-U[1])),str(2*L[1]-max(U[0],U[2]))]))
t,l,u=tabs[1]
for d,alpha,lam in [(F(117,100),F(1,1000),H6[1]),(F(6,5),F(1,20),H6[1]),(F(1161,1000),F(1,1000),h[1]+F(1,10**6))]:
    assert 1-2*(t*d-u)/lam < -alpha;C['strict_actual_normalized_canonical_exponents']+=1
# Direct bivariate zero-sum controls, independent of graph assembly.
digits=[(0,0),(1,0),(-1,0),(0,1),(0,-1),(2,1),(-2,-1)]
for n in range(1,7):
 for w in itertools.product(digits,repeat=n):
    a,b=1,0;c,d0=0,1;f0=f1=0;x=y=0
    for k,j in w:
        f0+=a*k+b*j;f1+=c*k+d0*j
        a,b,c,d0=3*a-4*b,-2*a+3*b,3*c-4*d0,-2*c+3*d0
        x,y=3*(x+k)+2*(y+j),4*(x+k)+3*(y+j)
    assert (f0==f1==0)==(x==y==0);C['direct_bivariate_toral_words']+=1
print(json.dumps(dict(states=len(X),edges=len(kk),counts=dict(C),pressure_interval=[[str(a),str(b),str(c)] for a,b,c in tabs],convex_checks=conv,verified_resolvents=out,scope="Full ordinary symbol. Rigorous pressure enclosure for the signed-path entropy upper exponent, not an actual path-law rate or scalar BGS value."),indent=2,sort_keys=True))
