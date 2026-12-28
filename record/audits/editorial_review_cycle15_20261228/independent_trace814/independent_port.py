#!/usr/bin/env python3
"""TRACE814 finite N=41² isolated port and all primitive residue incidence census.
Whole exact quantum block in cyclotomic tensor basis, no long-time numerical approximation."""
from collections import defaultdict,Counter
from fractions import Fraction as Q
import argparse,json,hashlib
P=41; N=P**2; T=5*P; D=5*N; R=31
def check(x,msg):
    if not x:raise ArithmeticError(msg)
rho=next(x for x in range(17,N,P) if x*x%N==2); lam=(3+2*rho)%N
check(pow(lam,T,N)==1 and pow(lam,T//P,N)!=1 and pow(lam,T//5,N)!=1,'exact primitive order')
e=(pow(lam,5,N)-1)//P;check(e==2,'principal digit')
H={pow(lam,j,P) for j in range(5)};left=set(range(1,P));cosets=[];port={}
while left:
    x=min(left);s={x*h%P for h in H};i=len(cosets);cosets.append(x)
    port.update({a:i for a in s});left-=s
check(len(cosets)==8 and len(port)==40,'all primitive cosets')
raw=[]
r={0:4,1:2,-1:2,6:-1,-6:-1,7:-2,-7:-2,8:-1,-8:-1}
for l in (-1,0,1):
    for b in range(-9,10):
        z=r.get(b,0)
        cr=(2000*(abs(b)==7)+100*z-400*(b==0)) if l==0 else -3*z
        ci=5*(r.get(b+1,0)-r.get(b-1,0)) if l==0 else -4*l*z
        if cr or ci:
            u=(-l-rho*b)%N;v=(rho*b-l)*pow(2*rho,-1,N)%N
            raw.append((u,v,cr,ci))
check(len(raw)==32 and all(u%P and v%P for u,v,c,d in raw),'native support units')
coord={}
for i,c in enumerate(cosets):
    for j in range(T):
        x=c*pow(lam,j,N)%N
        check(x not in coord,'disjoint primitive orbits')
        coord[x]=(i,j)
check(len(coord)==P*(P-1),'all unit space positions')
# Enumerate stationarity by solving uniquely for r (because u is a unit), instead of testing r.
grids=defaultdict(lambda:defaultdict(list))
for u,v,c,d in raw:
    for x in range(1,P):
        y=(x+u)%P
        if y==0:continue
        for j in range(P):
            rr=(e*v*x*y+j*x)*pow(u,-1,P)%P
            if not rr or not (rr+j)%P:continue
            dis=((v*u+j*pow(e,-1,P))**2+4*v*rr*u*pow(e,-1,P))%P
            grids[rr,j][port[x],port[y]].append((u%P,v%P,c,d,dis,x,y))
check(len(grids)>0,'incidence grid')
isolated=[]
for rr in range(1,P):
    for j in range(P):
        if not j or not (rr+j)%P:continue
        G=grids[rr,j]
        for (a,b),z in G.items():
            if len(z)!=1 or not z[0][4]:continue
            if len({(x,y) for x,y in G if x==a or y==b})!=1:continue
            pureA=all(a not in (x,y) or (x,y)==(a,a) for x,y in grids[rr,0])
            pureB=all(b not in (x,y) or (x,y)==(b,b) for x,y in grids[(rr+j)%P,0])
            check(not(pureA and pureB),'no simultaneous on-site diagonal admissions')
            isolated.append((rr,j,a,b,*z[0]))
check(len(isolated)==96,'isolated off-zero census')
# Full primitive E_(R+J) A E_R kernel directly from raw coordinates.
# e_D^t=e_5^(t*N^{-1}) e_N^(t*5^{-1}), cyclotomic tensor basis Φ5 × Φ_(41²).
# For any k≥phi5 reduce k=4 by 1+z+...+z⁴=0;
# for exponent r+P*(P−1), reduce to negative sum of all other P-1 lifts.
def red(t):
    a=t*pow(N,-1,5)%5; b=t*pow(5,-1,N)%N
    aa=[(a,1)] if a<4 else [(z,-1) for z in range(4)]
    bb=[(b,1)] if b<P*(P-1) else [(b%P+P*z,-1) for z in range(P-1)]
    return [(a,b,x*y) for a,x in aa for b,y in bb]
def addhist(poly,t,c,d):
    for a,b,s in red(t):
        old=poly.get((a,b),(0,0));new=(old[0]+s*c,old[1]+s*d)
        if new==(0,0):poly.pop((a,b),None)
        else:poly[a,b]=new
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--shift',type=int,default=1);args=ap.parse_args();J=args.shift
    G=grids[R,J]
    fixture={(a,b):z for (a,b),z in G.items() if a==1 or b==2}
    check(fixture=={(1,2):[(38,11,6,-8,25,32,29)]},'actual isolated port census')
    mat=defaultdict(dict); anchors=Counter();top=defaultdict(list);nv=0
    for u,v,c,d in raw:
        for x,(a,l) in coord.items():
            y=(x+u)%N
            if y not in coord:continue
            b,k=coord[y]
            t=(5*v*(x+u*pow(2,-1,N))+P*((R+J)*k-R*l))%D
            addhist(mat[b,a],t,c,d);nv+=1
            if a==1 and b==2:top[(u,v,c,d,x%P)].append(t)
    # Every other entry in selected row or column is exactly zero in cyclotomic tensor basis.
    check(all(not val for (b,a),val in mat.items() if (a==1 or b==2) and (b,a)!=(2,1)),'exact full block isolation')
    survivors=[];cancel=0
    for key,values in sorted(top.items()):
        check(len(values)==P,'complete spatial top family')
        pol={}
        for t in values:addhist(pol,t,key[2],key[3])
        if not pol:cancel+=1
        else:
            check(len(set(values))==1,'stationary monomial')
            survivors.append((key,values[0]))
    check(len(survivors)==1 and cancel==21,'sole stationary and canceled families')
    k,t=survivors[0];check((k[0]%P,k[1]%P,*k[2:])==(38,11,6,-8,32),'native stationary branch')
    expected={};addhist(expected,t,P*k[2],P*k[3])
    check(mat[2,1]==expected,'all raw primitive terms match exact isolated monomial')
    mag2=Q(P*P*(k[2]**2+k[3]**2),4000**2*T*T)
    check(mag2==Q(N,400**2*T*T),'exact squared singular value')
    rowcol_zero=sum(not val for (b,a),val in mat.items() if (a==1 or b==2) and (b,a)!=(2,1))
    print(json.dumps(dict(scope='finite literal N=41² whole primitive block, finite all mod-41 incidence census; no higher-n asymptotic computation',modulus=N,raw_terms=nv,primitive_matrix_cells=len(mat),isolated_residue_ports=len(isolated),isolated_port=[1,2],row_or_column_exact_zero=rowcol_zero,top_families_canceled=cancel,stationary=[*k,t],singular_value_squared=str(mag2),full_sparse_block_sha256=hashlib.sha256(repr(sorted((key,sorted(v.items())) for key,v in mat.items())).encode()).hexdigest(),census_sha256=hashlib.sha256(repr(sorted(isolated)).encode()).hexdigest()),sort_keys=True))
if __name__=='__main__':main()
