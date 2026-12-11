#!/usr/bin/env python3
"""Integer support, half-Weyl reduction signs, safe diagonal harmonics and actual quarter histories."""
from fractions import Fraction as F
import random,json

def ck(ok,ctx):
    if not ok:raise ArithmeticError(ctx)
def seq(l):
    u=[0,1]
    for _ in range(l):u.append(6*u[-1]-u[-2]);
    return u
def cd(v,n):return min(v%n,(-v)%n)
def near(k,alpha,N):return min(abs(4*k-alpha*N-4*N*j) for j in range(-2,3))
def trial(n,l,J,rg,diag):
    u=seq(l);aa=rg.randrange(4);a=[aa]
    for j in range(l):a.append(3*a[-1]%4)
    d=[rg.randint(-J//40,J//40) for _ in range(l+1)];d[0]=0 if diag!='output' else rg.randint(-J//40,J//40);d[-1]=0 if diag!='input' else rg.randint(-J//40,J//40)
    K4=[4*rg.randint(-J//40,J//40)+z for z in a];v=[(k,-b) for k,b in zip(K4,d)];h=[]
    for i in range(l):
        x,y=v[i];X,Y=v[i+1];tt=X-3*x-8*y;ck(tt%4==0,'same exact residue class');h.append((tt//4,Y-x-3*y))
    H=[0]+[4*h[i-1][0]-3*h[i-1][1]+h[i][1] for i in range(1,l)]+[0];res=[(z+n*((-z*pow(n,-1,4))%4))//4%n for z in K4]
    ck(all((4*r-z)%n==0 for r,z in zip(res,K4)),'true physical k carrier')
    for i,((k,c),(p,w)) in enumerate(zip(v,h)):
        ck((res[i+1]-(3*res[i]+2*c+p))%n==0 and (4*res[i]+3*c+w+d[i+1])%n==0,'actual finite T plus native-shaped integer jumps')
    Q=u[l];Z=u[l-1]*d[0]+d[-1]+sum(u[l-i]*H[i] for i in range(1,l));ck(d[1]*Q==Z,'exact arbitrary forced shooting')
    ck(all(K4[i]%4==a[i] for i in range(l+1)) and (3*d[0]-d[1]-h[0][1])%4==aa,'register coprojection')
    J0=max([1]+[max(abs(p),abs(q)) for p,q in h]);r=3*J0*4+F(n,Q)
    if aa and d[0]==0:ck(min(near(res[0],x,n) for x in (1,2,3))<=r,'safe input harmonic exclusion')
    if aa and d[-1]==0:ck(min(near(res[-1],x,n) for x in (1,2,3))<=r,'safe output harmonic exclusion')
    # Ordinary midpoint boundary coefficient and Weyl reduction change by identical signs.
    s=rg.randrange(n);C=-d[0];k=res[0];shift=rg.randint(-8,8)
    ck(((k+n*shift)*(2*s+C)-k*(2*s+C)-n*C*shift)%(2*n)==0,'half-shift input/output phase integer lift')
    return aa

def special(n,l):
    k=pow(4,-1,n);p0=k
    for i in range(1,l+1):
        s=-1 if i%2 else 1;Knew=(3*k+s)%n;Cnew=(4*k+s)%n;ck(Cnew==0 and Knew==(-k)%n,'actual native alternating quarter carrier')
        omg=s*(4*k)-s*(3*k);ck(omg%n!=0,'nonzero Moyal sine in every exact native insertion');k=Knew
    return p0
if __name__=='__main__':
    rng=random.Random(2302011);ns=[3,5,9,47,257,1009,65537,1000000007];counts=[0]*4;w=0;ss=0
    for n in ns:
        for l in [2,3,7,13,35,97]:
            for i in range(130):counts[trial(n,l,rng.randint(80,4000),rng,['input','output','both'][i%3])]+=1;w+=l
            special(n,l);ss+=l
    print(json.dumps(dict(scope='integer quarter-carrier geometry (arbitrary forced paths) and a separate nonzero actual native alternating Lie history',cases=sum(counts),flight_checks=w,sheet_distribution=counts,special_physical_nonzero_steps=ss,native_dimensions=ns),indent=2))
