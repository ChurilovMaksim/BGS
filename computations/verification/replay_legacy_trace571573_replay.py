if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as Q
from itertools import product
from decimal import Decimal as D, localcontext
L=((3,-4),(-2,3))
def f(x):return tuple(sum(a*b for a,b in zip(row,x))%1 for row in L)
Y=set(product((Q(0),Q(1,2)),map(lambda x:Q(x,8),range(8))))
assert len(Y)==16 and {f(x) for x in Y}==Y and all(f(f(x))==x for x in Y)
assert sum(f(x)==x for x in Y)==4
# det(I+LL^T)=40, det(I-L²)=-32.
A=[[sum(L[i][k]*L[j][k] for k in range(2))+(i==j) for j in range(2)]for i in range(2)]
assert A[0][0]*A[1][1]-A[0][1]*A[1][0]==40
assert (1-17)**2-24*12==-32
assert Q(358,100)**4>160
with localcontext() as c:
 c.prec=60
 p=D('.031'); H=-p*p.ln()-(1-p)*(1-p).ln()
 assert H+p*D(4096).ln()<D('.401')
 assert (D('5.80')/D('3.60')).ln()>D('.45')
assert 2*(Q(45,100)-Q(401,1000))>Q(1,12)
print('Y invariance, fixed points/2-cycles, bare Gaussian determinants and strict entropy exponent checks PASS')
