#!/usr/bin/env python3
"""Independent exact toral register, finite-family, and physical finite coefficient controls."""
from collections import deque,Counter,defaultdict
from itertools import product
import random,json

def ck(ok,ctx):
    if not ok: raise ArithmeticError(ctx)
def center(x,D):
    x%=D;return x-D if 2*x>=D else x
def mm(A,B):return tuple(tuple(sum(u*v for u,v in zip(row,col)) for col in zip(*B)) for row in A)
def mv(A,z):return tuple(sum(u*v for u,v in zip(row,z)) for row in A)
L=((3,-4),(-2,3));B=((0,1),(-1,6));I=((1,0),(0,1))
def pw(A,m):
    v=I
    while m:
        if m&1:v=mm(v,A)
        A=mm(A,A);m//=2
    return v
def fix(A,m):
    (a,b),(c,d)=pw(A,m);a-=1;d-=1;G=abs(a*d-b*c);pts={(0,0)};tt=deque(pts)
    while tt:
        x,y=tt.popleft()
        for h,k in ((d,-c),(-b,a)):
            v=((x+h)%G,(y+k)%G)
            if v not in pts:pts.add(v);tt.append(v)
    ck(len(pts)==G,'full kernel cardinality');return G,pts
def digits(Q,G):
    tt=[6*x-Q[j-1]-Q[(j+1)%len(Q)] for j,x in enumerate(Q)]
    ck(all(x%G==0 for x in tt),'integral position word')
    return tuple(x//G for x in tt)
def register(w,k):
    t=k;kk=[]
    for i in range(len(w)):
        kk.append(t);t=(3*t-w[(i+1)%len(w)])%4
    return kk if t==k else []
def planar(Q,G,ks):
    m=len(Q);return [(4*q,center(3*q-Q[(j+1)%m]+ks[j]*G,4*G)) for j,q in enumerate(Q)]
def inspect(A,D):
    m=len(A);Q=[x for x,p in A];w=digits(Q,D);bb=[]
    for j,(q,p) in enumerate(A):
        x,y=A[(j+1)%m];u=x-(3*q-4*p);v=y-(-2*q+3*p)
        ck(u%D==v%D==0,'actual coordinate lifting, including ties')
        bb.append((u//D,v//D))
    kk=[u%4 for u,v in bb];ck(kk==register(w,kk[0]),'mod-four recurrence')
    s=sum(x!=0 for x in w);ds=sum(k!=0 for k in kk);a=sum(z!=(0,0) for z in bb)
    ck(2*a>=s and a>=ds and all(abs(u)<4 for u,v in bb),'word/active-state support')
    z0=z1=0
    for j,(u,v) in enumerate(bb):
        h=(j+1)%m;ck(w[h]==3*u+4*v-bb[h][0],'exact signed integer digit law')
        if w[h]==0:
            ck((bb[j]==(0,0))==(kk[j]==0)==(kk[h]==0),'exact zero-run dichotomy')
            if kk[j]:z1+=1
            else:z0+=1
    regs=[v for k in range(4) if (v:=register(w,k))];d=min(sum(z!=0 for z in v) for v in regs)
    if m%2==0:
        t=0;ss=[t]
        for i in range(1,m):t=(t+(-1)**i*w[i])%4;ss.append(t)
        ck(d==m-max(Counter(ss).values()),'even cumulative local-time formula')
    return w,bb,kk,z0,z1

def recover(w):
    m=len(w);H=pw(B,m);(a,b),(c,d)=H;a=1-a;b=-b;c=-c;d=1-d;det=a*d-b*c;G=abs(det);x=y=0
    for j in range(m):x,y=y,-x+6*y-w[(j+1)%m]
    rr=(1 if det>0 else -1);q=(rr*(d*x-b*y),rr*(-c*x+a*y));orig=q;Q=[]
    for j in range(m):
        Q.append(q[0]);q=q[1],6*q[1]-q[0]-G*w[(j+1)%m]
    ck(q==orig and digits(Q,G)==tuple(w),'unique real solution to arbitrary period');return G,Q

def finite(m):
    G,aa=fix(L,m);zero=active=case=ties=0;words={};low=high=0
    for aa0 in aa:
        A=[];v=aa0
        for _ in range(m):
            v=tuple(center(x,G) for x in v);A.append(v);v=mv(L,v)
        w,bb,kk,z0,z1=inspect(A,G);zero+=z0;active+=z1;case+=m;ties+=sum(2*abs(v)==G for q in A for v in q)
        words[w]=1+words.get(w,0)
        if kk[0]==0 and max(abs(y) for yy in A for y in yy)==0:low+=1
        if not any(w) and any(kk):high+=1
    n=2 if m%2 else 4;ck(set(words.values())=={n} and low==1 and high==n-1,'complete coverage of all actual lifts and nonprincipal zero-code lifts')
    return dict(m=m,planar_points=G,distinct_liftable_centers=len(words),digit_identities=case,zero_register_blank_edges=zero,nonzero_register_wrap_edges=active,centered_half_boundary_coordinates=ties)

def paired(m):
    g=m//2;rows=rr=0;admissible=set();N=17
    for u in product((0,1),repeat=g):
        w=tuple(z for v in u for z in (v,v))+(tuple([0]) if m%2 else ())
        G,Q=recover(w);ck(min(Q)>=0 and max(4*z for z in Q)<=G,'positive small Green inverse')
        ks=[v for k in range(4) if (v:=register(w,k))];ck(ks,'all tested pair words genuinely liftable')
        for k in ks:inspect(planar(Q,G,k),4*G);rr+=1
        D=[(2*N*x+G)//(2*G) for x in Q];r=[6*x-D[i-1]-D[(i+1)%m]-N*w[i] for i,x in enumerate(D)]
        ck(all(abs(v)<=4 and v==center(v,N) for v in r),'finite grid realization with bounded representative')
        rem=[G*d-N*q for d,q in zip(D,Q)]
        ck(all((6*z-rem[i-1]-rem[(i+1)%m])==G*r[i] for i,z in enumerate(rem)),'exact shadow after rounding')
        admissible.add(tuple(Q));rows+=1
    ck(len(admissible)==2**g,'distinct realized words, no loss to circular shifts')
    return dict(m=m,binary_pair_words=rows,planar_lifts=rr,finite_grid=N)

def templates(m,cycles,seed):
    rg=random.Random(m+seed);n=zero=active=nz=bound=0;maxP=0
    for _ in range(cycles):
        r=rg.randint(1,6);cuts=[0]+sorted(rg.sample(range(1,m),r-1))+[m];w=[];parts=[];P=rg.randint(2,7);maxP=max(P,maxP)
        for x,y in zip(cuts,cuts[1:]):
            t=rg.randint(1,P);pat=tuple(rg.choice((0,1,-1)) for j in range(t)) if rg.randrange(2) else (0,)
            w.extend(pat[j%len(pat)] for j in range(y-x));parts.append((x,y,any(pat)))
        tot=sum(y-x for x,y,b in parts if b);s=sum(t!=0 for t in w);ck(P*(s+r)>=tot,'nonzero template activity bound')
        G,Q=recover(w);ck(max(abs(4*q) for q in Q)<=G,'centered arbitrary block word')
        for k in range(4):
            ks=register(w,k)
            if not ks:continue
            _,bb,kk,_,_=inspect(planar(Q,G,ks),4*G);n+=1;sig=sum(z!=(0,0) for z in bb)
            for x,y,nw in parts:
                if nw:nz+=1;continue
                st=[kk[(j-1)%m]!=0 for j in range(x,y)];bbz=[bb[(j-1)%m]!=(0,0) for j in range(x,y)]
                ck(len(set(st))==1 and st==bbz,'entire zero-template piece is genuinely monochromatic')
                if st[0]:active+=1
                else:zero+=1
            if tot>=m/4:ck(8*P*sig+4*r*P>=m,'actual lift wraps on nonzero template sector');bound+=1
    return dict(clock=m,input_words=cycles,decks=n,zero_template_blank_pieces=zero,zero_template_nonzero_deck_pieces=active,nonzero_template_pieces=nz,positive_coverage_bound=bound,maxP=maxP)

if __name__=='__main__':
    f=[finite(m) for m in range(1,7)];pp=[paired(m) for m in [2,3,7,10,13,16,19]];tt=[templates(m,65,21) for m in (23,54,93,207)]
    print(json.dumps(dict(scope='exact integer digit transducer on entire winding groups; rational paired-word lifts/rounding; stress on multi-template splices. Analytic affinities are not approximated numerically',
        winding_digit_identities=sum(z['digit_identities'] for z in f),whole_groups=f,
        independent_paired_words=sum(z['binary_pair_words'] for z in pp),paired_pp=pp,
        template_words=sum(z['input_words'] for z in tt),template_controls=tt),indent=2))
