#!/usr/bin/env python3
"""Integer quadratic strip, cyclic neighborhoods and additive orbit covers. No asymptotic inference."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

import itertools as it,math,random,json
from collections import defaultdict, Counter
def mv(T,v): return (T[0]*v[0]+T[1]*v[1],T[2]*v[0]+T[3]*v[1])
def mul(T,S):return (T[0]*S[0]+T[1]*S[2],T[0]*S[1]+T[1]*S[3],T[2]*S[0]+T[3]*S[2],T[2]*S[1]+T[3]*S[3])
def mp(T,j):
    if j<0:T=(T[3],-T[1],-T[2],T[0]);j=-j
    A=(1,0,0,1)
    while j:
        if j&1:A=mul(A,T)
        T=mul(T,T);j//=2
    return A
def rownorm(T):return max(abs(T[0])+abs(T[1]),abs(T[2])+abs(T[3]))
def norm(v):return max(map(abs,v))
def cent(x,N):return (x+N//2)%N-N//2
def center(v,N):return (cent(v[0],N),cent(v[1],N))
def sign(a,b,D):
    if a==0:return (b>0)-(b<0)
    if b==0:return (a>0)-(a<0)
    if (a>0)==(b>0):return 1 if a>0 else -1
    t=a*a-D*b*b
    return ((t>0)-(t<0))*(1 if a>0 else -1)
def qfloor(a,b,D,q):
    # floor((a+b sqrt(D))/q), odd/even denominators and negative coefficients.
    assert q>0
    f=math.isqrt(D*b*b)
    if b<0:f=-f-(f*f!=D*b*b)
    return (a+f)//q
class Slope:
    def __init__(self,T):
        t=T[0]+T[3];self.T=T
        u,v,q=t-2*T[3],1 if t>0 else -1,2*T[2]
        if q<0:u,v,q=-u,-v,-q
        self.u,self.v,self.q,self.D=u,v,q,t*t-4
        self.C=abs(t)+abs(T[2])+1
        self.absbound=2+abs(qfloor(u,v,self.D,q))
        self.lam=(abs(t)+math.sqrt(self.D))/2
    def close(self,x,y,W): # |x-alpha*y|<=W, exact
        a=self.q*x-self.u*y;b=-self.v*y
        return sign(a-self.q*W,b,self.D)<=0 and sign(-a-self.q*W,-b,self.D)<=0
    def near(self,h): return qfloor(2*self.u*h+self.q,2*self.v*h,self.D,2*self.q)
    def dioph(self,h):
        h=abs(h);assert h
        p=self.near(h)
        a=self.u*h-self.q*p;b=self.v*h;s=sign(a,b,self.D)
        assert s!=0 and sign(2*s*a-self.q,2*s*b,self.D)<=0 # actual nearest
        assert sign(self.C*h*s*a-self.q,self.C*h*s*b,self.D)>=0
def strips():
    rng=random.Random(9952317)
    cases=[((2,1,1,1),10007,61),((-2,-1,-1,-1),5005,43),((3,2,4,3),16383,72),((6,-1,7,-1),12285,66),((-15,8,28,-15),65535,61),((3,1,5,2),45045,97)]
    stats=[]
    for T,N,r in cases:
        S=Slope(T);J=round(math.log(N)/math.log(S.lam));tot=intervals=certsites=certcells=wrap=inside=multi=maxh=0
        highh=set(range(1,151))|{10**60+rng.randrange(10**12) for _ in range(90)}
        for j in (J-1,J,J+1):
            P=mp(T,j);rows=defaultdict(lambda:defaultdict(set));seen=set()
            for v in it.product(range(-r,r+1),repeat=2):
                xx,yy=mv(P,v);x,y=center((xx,yy),N);h=(yy-y)//N
                assert (yy-y)%N==0 and S.close(xx,yy,S.absbound)
                assert (x,y) not in seen;seen.add((x,y));tot+=1
                rows[y][h].add(x%N)
                if h or xx!=x:wrap+=1
            for y,cl in rows.items():
                intervals+=len(cl);multi+=len(cl)>=2
                hs=sorted(cl);extent=hs[-1]-hs[0];maxh=max(maxh,extent)
                if extent:highh.add(extent)
                for h,cc in cl.items():
                    # Center rounded only after periodization has been mathematically identified.
                    p=S.near(y+h*N)%N
                    assert len(cc)<=2*S.absbound+1
                    assert all(abs(cent(x-p,N))<=S.absbound+1 for x in cc)
                if extent==0:continue
                gap=N//(S.C*extent); half=gap//4
                if half<S.absbound+1:continue
                centers=sorted(S.near(y+h*N)%N for h in hs)
                gaps=[(centers[(i+1)%len(centers)]-x)%N for i,x in enumerate(centers)]
                assert min(gaps)>=gap-1 and min(gaps)>2*half
                for h,cc in cl.items():
                    p=S.near(y+h*N)%N
                    assert all(abs(cent(x-p,N))<=half for x in cc)
                    inside+=int(p-half<0 or p+half>=N)
                    certcells+=1;certsites+=len(cc)
        for h in highh:S.dioph(h)
        stats.append(dict(T=T,N=N,r=r,J=J,integer_centered_input_instances=tot,actually_wrapped=wrap,native_rows_with_multiple_occupied_lifts=multi,occupied_lift_clusters=intervals,cyclic_disjoint_cluster_neighborhoods=certcells,observed_sites_certified_in_disjoint_neighborhoods=certsites,certified_cells_crossing_seam=inside,diophantine_offsets_exact=len(highh),largest_observed_row_lift_difference=maxh))
    return stats
def coverings():
    mats=[(2,1,1,1),(-2,-1,-1,-1),(3,2,4,3),(6,-1,7,-1),(-15,8,28,-15)]
    out=[]
    for T in mats:
        S=Slope(T)
        ntest=points=midct=evt=exits=cyclic=surv=weights_checked=0;worst=0
        for N in (105,315,945,2205,4095,8191,16065):
            # For these finite sizes use conservative safe X; no use of asymptotic rate constants.
            X=max(1,N//(8*max(rownorm(T),rownorm(mp(T,-1)))))
            j0=math.ceil(math.log(N,S.lam));C0=4*(2+rownorm(T))
            R2=1 # twice the previous radius; starts at 1/2
            def wt(v):
                if v==(0,0):return 0
                x,y=v;xx,yy=mv(T,v)
                return 1+((x*yy-y*xx)%N)%7 # exact invariant integer mass in every finite orbit
            while R2<2*X:
                r2=min(2*R2,2*X);r=r2//2;rr=R2//2
                J=max(0,math.ceil(math.log(2*C0*X/R2,S.lam)))
                jj=[j0]+[j0+i for i in range(-J,J+1) if i];P={j:mp(T,j) for j in jj}
                muR=sum(wt(v) for v in it.product(range(-rr,rr+1),repeat=2))
                mur=first=exterior=0
                for v in it.product(range(-r,r+1),repeat=2):
                    w=wt(v);mur+=w;points+=1
                    a=center(mv(P[j0],v),N);assert wt(a)==w;weights_checked+=1
                    if norm(a)<=rr:
                        first+=w;midct+=1;continue
                    found=False
                    for j in jj:
                        y=mv(P[j],v);b=center(y,N)
                        assert wt(b)==w;weights_checked+=1
                        if norm(b)>X:
                            if not found:exterior+=w;evt+=1;cyclic+=b!=y
                            found=True
                    assert found
                assert first<=muR and mur==first+exterior and mur<=muR+exterior
                # One copy of muR suffices, not one copy per signed escape time.
                worst=max(worst,len(jj));R2=r2;ntest+=1
        out.append(dict(T=T,dyadic_stages=ntest,tested_weighted_starts=points,midpoint_exception=midct,assigned_one_exterior_event=evt,assigned_target_had_wrapped=cyclic,exact_invariance_checks=weights_checked,max_candidate_signed_times=worst))
    return out
def main():
    a=strips();b=coverings()
    rep=dict(scope='Exact finite controls: integer quadratic signs/rounding; actual occupied modular lifts and disjoint cyclic cells; exact integer D-invariant weights proving one-midpoint additive coverings on each finite data set. They do not prove the uniform theorem.',clusters=a,covers=b)
    print(json.dumps(rep,indent=2,sort_keys=True))
if __name__=='__main__':main()
