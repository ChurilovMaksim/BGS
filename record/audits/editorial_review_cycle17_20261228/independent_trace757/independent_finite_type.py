#!/usr/bin/env python3
"""TRACE757 independent exact continuum finite-type rank check of the source trigonometric rows.
Univariate rational polynomial Bernstein certificate; does not prove actual phase-map error or long-time trace."""
from fractions import Fraction as Q
from math import comb
import argparse,json,hashlib
def need(x,msg):
    if not x:raise ArithmeticError(msg)
def trim(a):
    while len(a)>1 and a[-1]==0:a.pop()
    return a
def add(a,b):return trim([(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(max(len(a),len(b)))])
def scale(a,c):return trim([Q(c)*x for x in a])
def sub(a,b):return add(a,scale(b,-1))
def mul(a,b):
    c=[Q(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    return trim(c)
def sq(a):return mul(a,a)
def deriv(a):return trim([i*a[i] for i in range(1,len(a))] or [Q(0)])
def ev(a,x):
    r=Q(0)
    for t in reversed(a):r=r*x+t
    return r
one=[Q(1)];X=[Q(0),Q(1)];S2=[Q(1),Q(0),Q(-1)];k=Q(3,4)
# Independent Chebyshev T7: cos(7 theta)=T7(cos theta).
T0,T1=one,X
for j in range(2,8):T0,T1=T1,sub(scale(mul(X,T1),2),T0)
R=mul(add(one,T1),sub(one,X));U=scale(deriv(R),-1)
V=sub(mul(X,U),mul(S2,deriv(U)));W=scale(deriv(V),-1)
A2=sub(V,scale(R,k*k));A3=sub(W,scale(U,3*k*k));B3=sub(scale(R,k**3),scale(V,3*k))
M12=add(scale(mul(S2,sq(U)),-2*k),scale(mul(R,A2),k))
M13=add(mul(U,B3),scale(mul(R,A3),k))
M23=add(mul(A2,B3),scale(mul(S2,mul(U,A3)),2*k))
det=add(add(sq(M12),mul(S2,sq(M13))),sq(M23))
tr=add(add(mul(S2,scale(sq(U),1+4*k*k)),scale(sq(R),k*k)),add(sq(A2),add(mul(S2,sq(A3)),sq(B3))))
# Direct exact trigonometric checks at rational Pythagorean points.
def cross(a,b):return a[0]*b[0]-a[1]*b[1]
def complex_mul(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def direct(c,s):
    C,S=Q(1),Q(0)
    for _ in range(7):C,S=complex_mul((C,S),(c,s))
    r=(1+C)*(1-c);d=-7*S*(1-c)+(1+C)*s
    d2=-49*C*(1-c)-14*S*s+(1+C)*c
    d3=343*S*(1-c)-147*C*s-21*S*c-(1+C)*s
    rows=[(d,-k*r),(d2-k*k*r,-2*k*d),(d3-3*k*k*d,k**3*r-3*k*d2)]
    g=sum(a*a+b*b for a,b in rows);dd=sum((a*d-b*c)**2 for i,(a,b) in enumerate(rows) for c,d in rows[i+1:])
    return dd,g
def to_bern(a):
    # x=-1+2t, expand into power basis in t, then Bernstein coefficients.
    d=len(a)-1;z=[sum(a[j]*comb(j,i)*(-1)**(j-i)*2**i for j in range(i,d+1)) for i in range(d+1)]
    return [sum(z[j]*Q(comb(i,j),comb(d,j)) for j in range(i+1)) for i in range(d+1)]
def half(b):
    rows=[b]
    while len(rows[-1])>1:rows.append([(x+y)/2 for x,y in zip(rows[-1],rows[-1][1:])])
    return [r[0] for r in rows],[r[-1] for r in reversed(rows)]
def certify(a):
    stack=[(Q(-1),Q(1),0,to_bern(a))];leaves=[];nodes=0
    while stack:
        l,r,dep,b=stack.pop();nodes+=1
        need(b[0]>0 and b[-1]>0,'actual rational endpoint disproves proposed bound')
        if min(b)>0:
            leaves.append((l,r,dep,min(b)));continue
        need(dep<30,'Bernstein subdivision budget')
        left,right=half(b);m=(l+r)/2
        need(left[-1]==right[0]==ev(a,m),'exact midpoint correspondence')
        need(left[-1]>0,'actual rational midpoint disproves proposed bound')
        stack.append((m,r,dep+1,right));stack.append((l,m,dep+1,left))
    leaves.sort();need(leaves[0][0]==-1 and leaves[-1][1]==1 and all(a[1]==b[0] for a,b in zip(leaves,leaves[1:])),'complete interval cover')
    return leaves,nodes
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--bad-threshold',action='store_true');args=ap.parse_args()
    pts=[(Q(1),Q(0)),(Q(-1),Q(0)),(Q(0),Q(1)),(Q(3,5),Q(4,5)),(Q(-3,5),Q(4,5)),(Q(5,13),Q(12,13)),(Q(-5,13),Q(-12,13))]
    for x,y in pts:
        need(x*x+y*y==1,'rational trigonometric sample')
        dd,g=direct(x,y);need(dd==ev(det,x) and g==ev(tr,x),'direct Gram polynomial check')
    # Gram lambda_min >= det/trace. Verify the previously sampled finite-type
    # threshold globally, independent of grid sampling and source log-derivative proof.
    threshold=Q(1,10**4) if not args.bad_threshold else Q(1)
    poly=sub(det,scale(tr,threshold**2));leaves,nodes=certify(poly)
    digest=hashlib.sha256(repr(leaves).encode()).hexdigest()
    print(json.dumps(dict(scope='independent exact continuum rank of unperturbed R(theta)e^(3i theta/4) derivative rows; source D4 phase-map error and full D3/trace theorem remain analytic inputs; no BGS promotion',threshold=str(threshold),polynomial_degree=len(poly)-1,rational_trig_checks=len(pts),nodes=nodes,leaves=len(leaves),max_depth=max(z[2]for z in leaves),strict_polynomial_floor=str(min(z[3]for z in leaves)),certificate_sha256=digest,leaf_intervals=[[str(x),str(y),d,str(w)] for x,y,d,w in leaves]),sort_keys=True))
if __name__=='__main__':main()
