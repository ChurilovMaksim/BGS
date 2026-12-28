#!/usr/bin/env python3
"""Independent exact rational constituent checks for TRACE1598."""
from fractions import Fraction as F
from math import factorial,comb
from itertools import combinations,product
import argparse,json,random
def req(v,msg):
    if not v:raise ArithmeticError(msg)
def det(M):
    M=[list(map(F,row)) for row in M];d=F(1)
    for k in range(len(M)):
        j=next((j for j in range(k,len(M)) if M[j][k]),None)
        if j is None:return F(0)
        if j!=k:M[j],M[k]=M[k],M[j];d=-d
        u=M[k][k];d*=u
        for i in range(k+1,len(M)):
            t=M[i][k]/u
            for j in range(k+1,len(M)):M[i][j]-=t*M[k][j]
            M[i][k]=0
    return d
def hmat(seq,n):return [[seq[i+j] for j in range(n)] for i in range(n)]
def qform(M,v):return sum(u*M[i][j]*w for i,u in enumerate(v) for j,w in enumerate(v))
def main():
    pa=argparse.ArgumentParser();pa.add_argument('--wrong-reference',action='store_true');pa.add_argument('--wrong-witness',action='store_true');a=pa.parse_args()
    # Two independent exact coefficient constructions: differential recurrence vs sin x/(x cos x).
    m=32
    b=[F(1)]
    for n in range(1,m+1):b.append(sum(b[k]*b[n-1-k] for k in range(n))/F(2*n+1))
    independent=[]
    for n in range(m+1):
        sin_over_x=F((-1)**n,factorial(2*n+1))
        independent.append(sin_over_x-sum(F((-1)**k,factorial(2*k))*independent[n-k] for k in range(1,n+1)))
    if a.wrong_reference:b[7]+=F(1,1000)
    req(b==independent,'sin/cos quotient crosscheck')
    c=[F(0)]*(2*m+1)
    for n,x in enumerate(b):c[2*n]=factorial(2*n)*x
    req(c[:9:2]==[1,F(2,3),F(16,5),F(272,7),F(7936,9)],'first reference moments')
    mass=F(39,200)
    at=[mass*(1+(-1)**j) for j in range(len(c))]
    d=[c[j]-sum(comb(j,k)*at[k]*c[j-k] for k in range(j+1)) for j in range(len(c))]
    req(d[:9:2]==[F(61,100),F(1,60),F(1,500),F(97,140),F(16681,900)],'counterexample moments')
    H=hmat(d,4);pm=0
    for size in range(1,5):
        for ix in combinations(range(4),size):req(det([[H[i][j] for j in ix] for i in ix])>0,'low-degree positive principal minor');pm+=1
    v=[0,0,-20,0,1] if not a.wrong_witness else [0,0,0,0,1]
    req(qform(hmat(d,5),v)==F(-52793,6300)<0,'strict quartic witness')
    # Test convolution moment expansion independently for actual rational atomic fixtures.
    rng=random.Random(1598);ncase=0;hcase=0
    for _ in range(80):
        xs=[F(rng.randrange(-7,8),rng.randrange(1,8)) for _ in range(3)]
        ys=[F(rng.randrange(-7,8),rng.randrange(1,8)) for _ in range(4)]
        u=[F(rng.randrange(1,9)) for _ in xs];u=[z/sum(u) for z in u]
        v=[F(rng.randrange(1,9)) for _ in ys];v=[z/(sum(v)+1) for z in v]
        cp=[sum(w*x**j for x,w in zip(xs,u)) for j in range(11)]
        ap=[sum(w*x**j for x,w in zip(ys,v)) for j in range(11)]
        for j in range(11):
            direct=sum(ux*vy*(x+y)**j for (x,ux),(y,vy) in product(zip(xs,u),zip(ys,v)))
            req(direct==sum(comb(j,k)*ap[k]*cp[j-k] for k in range(j+1)),'convolution moment identity');ncase+=1
        H=hmat(cp,6)
        for t in range(16):
            q=[F(rng.randrange(-10,11),rng.randrange(1,6)) for k in range(6)]
            direct=sum(w*sum(z*x**j for j,z in enumerate(q))**2 for x,w in zip(xs,u))
            req(qform(H,q)==direct>=0,'positive moment Gram form');hcase+=1
    print(json.dumps({'status':'PASS','recurrence_vs_quotient':m+1,'low_degree_strict_principal_minors':pm,'quartic_value':str(F(-52793,6300)),'rational_convolution_cases':ncase,'positive_gram_cases':hcase,'scope':'finite exact arithmetic only; analytic completeness independently reviewed'},sort_keys=True))
if __name__=='__main__':main()
