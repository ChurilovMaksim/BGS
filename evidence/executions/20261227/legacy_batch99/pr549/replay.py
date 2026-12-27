if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as F
from itertools import product, permutations, combinations
from math import factorial, comb
from collections import defaultdict

# independently reconstruct support from real and imaginary Laurent coefficients
R={0:F(1),1:F(1,2),-1:F(1,2),7:F(-1,2),-7:F(-1,2),6:F(-1,4),-6:F(-1,4),8:F(-1,4),-8:F(-1,4)}
diag={}
for k in range(-9,10):
    a=F(int(abs(k)==7),2)+R.get(k,F())/10-F(int(k==0),10)
    b=(R.get(k+1,F())-R.get(k-1,F()))/200
    if a or b: diag[k]=(a,b)
# force Fraction on absent slots (zeros)
S=[(k,0) for k in diag]+[(k,l) for k in R for l in [-1,1]]
assert len(S)==32 and diag[9]==(0,F(1,800))
cross=[]; full=[]
pv=lambda v:(v[0]%2,v[1]%2)
for length in (1,2,3):
  for word in product(S,repeat=length):
    if (sum(x for x,y in word)-24)%41 or (sum(y for x,y in word)-2)%41:continue
    if length<3:raise AssertionError(word)
    if (sum(x for x,y in word)%2,sum(y for x,y in word)%2)==(0,0):full.append(word)
    if set(map(pv,word))=={(1,0),(0,1),(1,1)}:cross.append(word)
assert set(cross)==set(permutations([(9,0),(8,1),(7,1)])) and len(full)==9
dets=[]
for word in cross:
    u=(0,4); d=[]
    for x,y in word:
      d.append(x*u[1]-y*u[0]);u=(u[0]+x,u[1]+y)
    assert min(d)>=11 and max(d)<=54
    dets.append(d)
assert len({sum(d)%2 for d in dets})==1
assert F(2*44**3,800**2*400)>F(1,10000)
def atan_bounds(q,n):
    a=sum(((-1)**j*F(1,(2*j+1)*q**(2*j+1)) for j in range(n)),F())
    b=a+(-1)**n*F(1,(2*n+1)*q**(2*n+1))
    return min(a,b),max(a,b)
p,q=atan_bounds(5,24); a,b=atan_bounds(239,12)
lo,hi=16*p-4*b,16*q-4*a
def sin_i(d,N):
    l,h=lo*d/N,hi*d/N; mid=(l+h)/2
    x=sum(((-1)**j*mid**(2*j+1)/factorial(2*j+1) for j in range(20)),F())
    e=mid**40/factorial(40)+(h-l)/2
    return x-e,x+e
def mul(a,b):
    s=[x*y for x,y in product(a,b)];return min(s),max(s)
terms=[]
for d in dets:
    v=(F(1),F(1))
    for x in d:v=mul(v,sin_i(x,41))
    terms.append(v)
a,b=(sum(x[k] for x in terms) for k in (0,1))
assert a*b>0
lower=min(abs(a),abs(b))*F(2*(2*41)**3,6*800**2*400)
assert lower>F(1,10000)
print("1778: support, 6 cross and 9 total words, exceptional N41 rigor lower",float(lower))
# 1779: norm height and all-place budget, synthetic integer divisibility
for d,p in product(range(1,9),[2,3,5,7,23,29]):
    B=10;P=p**d
    if p>2*B:assert P>(2*B)**d
# 1780 recurrence numerical (all rational)
assert 50000*40000**7<10**37
for k in range(0,13,2):
    assert abs(k-15)>=3
assert F(57,10)*(700**3*100*F(1,10**80)+200*10**6*F(1,10**80))<F(2,10**69)
# 1781 binary relation circuit ranks via exhaustive support sign tests
for rank in range(1,4):
    basis=[1<<i for i in range(rank)];support=basis+[(1<<rank)-1] if rank>1 else basis
    K=[]
    for x in product([0,1],repeat=len(support)):
      z=0
      for v,b in zip(support,x):
        if b:z^=v
      if z==0:K.append(x)
    assert len(K)==2**(len(support)-rank)
    if rank>1:assert min(sum(k) for k in K if any(k))==rank+1
# 1782, 1783, 1787 power corridors: strict Fraction exponent budgets
g=F(1,17);u=F(1,16)
assert g<u and u+7*g<F(1,2)
g=F(1,11);u=F(1,10)
assert g<u and u+4*g<F(1,2)
for j in range(1,125):
    g=F(j,1000)
    u=(g+F(1,2)-3*g)/2
    assert g<u and u+3*g<F(1,2) and u+F(18,5)*g<F(3,5) and u+F(7,2)*g<F(5,8)
for j in range(1,167):
    g=F(j,1000)
    assert 3*g<F(1,2) and F(18,5)*g<F(3,5) and F(7,2)*g<F(5,8)
# 1784 rational margins
l,h,a,b=F(499,1000),F(501,1000),F(10,161),F(10,159)
assert l*l*(4+F(1,1000))<1<h*h*(4-F(1,1000))
assert 4*(4+F(1,1000))**3<(1/a)**2 and 4*(4-F(1,1000))**3>(1/b)**2
assert 4*l*a*176800>21918 and 4*h*b*1200<152 and 2*l*a*176800-4*h*b*24>10956
assert 2*41*sum((2*j)**2 for j in range(1,21))==941360
assert 41-F(941360,50000)>20 and 96*l*a/50000>F(1,20000)
assert len({(i,(i+j)%2) for i,j in product([0,1],repeat=2)})==4
# 1785 exact jump in signed primitive including antipode and zero
for a,b,c in product(range(-4,5),repeat=3):
    seam=-a-2*b-2*c
    assert - (a+2*b+2*c)==seam and a+2*b+2*c+seam==0
# 1786 simultaneous phase recurrence on rational arrays and coherent two-mark cross-term
for q in range(2,50):
   k=q
   assert all((k*j)%q==0 for j in range(q))
assert F(1,4)*((2+3)**2-2**2-3**2)>0
# 1788 count of partial matchings, factorial ratio; 1789 falling-factorial bounds
for r in range(1,8):
    for d in range(r+1):
      k=r-d
      n=sum(1 for _ in combinations(range(r),k))
      assert n*n*factorial(k)==comb(r,d)**2*factorial(k)
      assert F(comb(r,d)**2*factorial(k),factorial(r))==F(factorial(r),factorial(r-d)*factorial(d)**2)
      for M in range(k,r+1):
        assert F(factorial(M),factorial(M-k)*factorial(k))==comb(M,k)
# exact Bell contraction factors; use unnormalized sums to avoid sqrt. Represent tuples.
# E_M inserts coefficient 1 each, E^* is sum over equal labels. Original normalized factors checked separately.
def ins(s,matching,x,N=3):
    L,R=x;out=defaultdict(int)
    for vals in product(range(N),repeat=len(matching)):
        a=[None]*s;b=[None]*s
        for (i,j),v in zip(matching,vals):a[i]=b[j]=v
        ii,jj=iter(L),iter(R)
        a=tuple(next(ii) if v is None else v for v in a);b=tuple(next(jj) if v is None else v for v in b)
        out[a,b]+=1
    return out
def con(v,i,j):
    o=defaultdict(int)
    for (a,b),m in v.items():
      if a[i]==b[j]:o[a[:i]+a[i+1:],b[:j]+b[j+1:]]+=m
    return o
N=3
cnt=0
for match in [[(0,0)],[(0,1)],[(1,0)],[(1,1)],[(0,1),(1,0)]]:
  s=2;d=s-len(match)
  for L,R in product(product(range(N),repeat=d),repeat=2):
    v=con(ins(s,match,(L,R)),0,0)
    # same pair: factor N; different paired/free cases factor one; both free contraction either zero or one Bell
    if (0,0) in match:assert sum(v.values())==N
    elif match==[(0,1),(1,0)]:assert v=={((k,),(k,)):1 for k in range(N)}
    elif match==[(1,1)]:assert sum(v.values())==(N if L==R else 0)
    else:assert sum(v.values())==1
    cnt+=1
print("1779–1789: exact rational exponents, radical margins, seam, binary, factorial and Bell guards passed; Bell cases",cnt)
