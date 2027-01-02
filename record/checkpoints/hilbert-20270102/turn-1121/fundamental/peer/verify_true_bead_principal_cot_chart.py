"""Exact rational independent reviewer check, including the singular full chamber."""
import itertools, json, random, sys
from fractions import Fraction as Q
if not __debug__: raise RuntimeError("run without -O/-OO")
def require(c):
    if not c: raise ArithmeticError("exact replay failed")
def det(A):
    a=[r[:] for r in A]; n=len(a); d=Q(1)
    for i in range(n):
        j=next((j for j in range(i,n) if a[j][i]),None)
        if j is None: return Q(0)
        if i!=j: a[i],a[j]=a[j],a[i];d=-d
        u=a[i][i]; d*=u
        for j in range(i+1,n):
            v=a[j][i]/u
            for k in range(i+1,n): a[j][k]-=v*a[i][k]
    return d
def cot(a,b): return (1+a*b)/(a-b)
rng=random.Random(137156)
count=charts=complete=residuals=0
for n in range(2,9):
    for trial in range(17):
        z=sorted(rng.sample(range(3,1100),2*n))
        x=[Q(z[i],4000) for i in range(0,2*n,2)]
        y=[Q(z[i],4000) for i in range(1,2*n,2)]
        h=cot(y[0],x[0])
        for i in range(1,n): 
            b=cot(y[i],x[i]);h=(h*b-1)/(h+b)
        C=[[cot(yi,xj)-h for xj in x] for yi in y]
        require(det(C)==0);complete+=1
        # Left-to-right interlacing is genuine: the normalized null vector is positive.
        cof=[(-1)**j*det([[C[i][k] for k in range(n) if k!=j] for i in range(n-1)]) for j in range(n)]
        w=[c/sum(cof) for c in cof]
        require(min(w)>0 and sum(w)==1)
        for row in C: require(sum(a*b for a,b in zip(row,w))==0);residuals+=1
        for k in range(1,n):
            for S in itertools.combinations(range(n),k):
                require(det([[C[i][j] for j in S] for i in S]) != 0);charts+=1
        count+=1
print(json.dumps({"arithmetic":"exact fractions, tangent-half-angle chart","finite_valid_unitary_apertures":count,"proper_chart_determinants":charts,"singular_full_charts":complete,"positive_dirichlet_weight_field_equalities":residuals,"seed":137156},sort_keys=True))
