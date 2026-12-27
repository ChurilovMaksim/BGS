if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
import sympy as s
from itertools import product
from fractions import Fraction as F
q,p=s.symbols('q p',real=True)
r=lambda x:(1-s.cos(14*s.pi*x))*(1+s.cos(2*s.pi*x))
g=s.cos(14*s.pi*q)+r(q)/10+r(q)*s.sin(2*s.pi*q)/100+r(q+s.Rational(1,2))*(-s.Rational(3,5)*s.cos(2*s.pi*p)+s.Rational(4,5)*s.sin(2*s.pi*p))/100-s.Rational(1,10)
B=s.Matrix([-s.diff(g,p),s.diff(g,q)])/(2*s.pi)
L=s.Matrix([[3,-4],[-2,3]])
d=s.Matrix([s.Rational(1,3),0]); b=s.Matrix([0,s.Rational(1,3)])
def evalB(v): return B.subs({q:v[0]%1,p:v[1]%1}).applyfunc(s.simplify)
db=[]
for j in range(4):
    z=L**j*d;t=L**j*b
    db.append((evalB(z)+evalB(t)-evalB(z+t)-evalB(s.zeros(2,1))).applyfunc(s.simplify))
sqrt3=s.sqrt(3)
R=s.Rational
expected=[[-R(9,1000)+R(9,4000)*sqrt3,R(3,50)+R(9,200)*sqrt3],[-R(9,1000)+R(9,4000)*sqrt3,-R(3,50)-R(9,200)*sqrt3],[-R(9,1000)-R(9,4000)*sqrt3,R(3,50)-R(9,200)*sqrt3],[-R(9,1000)-R(9,4000)*sqrt3,-R(3,50)+R(9,200)*sqrt3]]
assert all((x-s.Matrix(y)).applyfunc(s.simplify)==s.zeros(2,1) for x,y in zip(db,expected))
inv=(s.eye(2)-L**4).inv()
assert inv==s.Matrix([[R(1,2),R(17,24)],[R(17,48),R(1,2)]])
z0=inv*sum((L**(3-k)*db[(k+1)%4] for k in range(4)),s.zeros(2,1))
zs=[z0.applyfunc(s.simplify)]
for j in range(1,5):zs.append((L*zs[-1]+db[j%4]).applyfunc(s.simplify))
assert zs[-1]==zs[0]
expected=[[R(51,2000)+R(123,4000)*sqrt3]*2,[-R(69,2000)-R(57,2000)*sqrt3,-R(69,2000)-R(57,4000)*sqrt3],[R(51,2000)-R(123,4000)*sqrt3]*2,[-R(69,2000)+R(57,2000)*sqrt3,-R(69,2000)+R(57,4000)*sqrt3]]
assert all((x-s.Matrix(y)).applyfunc(s.simplify)==s.zeros(2,1) for x,y in zip(zs[:4],expected))
print('1286 period-four exact surds and recurrence PASS')
# 1289 first order exclusion and 1287 alternate fifth mixed frequency exclusion.
A=L.T; S=A.inv(); v=s.Matrix([-1,-2]); u=s.Matrix([1,-2])
assert A*v==u
c=0
# integer powers via recurrence, exact fixed finite constituent of all-time proofs
vminus=[v];vplus=[v]
for j in range(80): vminus.append(S*vminus[-1]);vplus.append(A*vplus[-1])
for m in range(2,41):
    for j in range(m):
        k=m-j;l=vminus[j]-vplus[k]
        assert abs(l[0])>9 or abs(l[1])>1
        c+=1
print('1289 first-order excluded frequencies (analytic growth in repair)',c)
assert vminus[2]==s.Matrix([-41,-58]) and vplus[3]==s.Matrix([41,-58])
count=0
kstar=s.Matrix([15,2])
for i in range(1,14):
    for j in range(i):
        for lq,lp in product(range(-9,10),range(-1,2)):
            k=S**(i-j)*(S**j*kstar-s.Matrix([lq,lp]))
            assert k[1]>1
            count+=1
print('1287 second-order mixed alternate harmonic exclusions',count)
# 1290 doubled-phase mass constants, independent exact arithmetic.
assert (F(1,4)-F(1,8))/(2-F(1,8))>F(1,16)
assert F(1,16)*(1-F(1,4))==F(3,64)
assert F(3,64)/5==F(3,320)
# 1285 cyclic fully-detected return, exact rational determinant check in two orthogonal blocks.
z=s.symbols('z')
Q=s.Matrix([[R(3,5),R(-4,5),0],[R(4,5),R(3,5),0],[0,0,1]])
Q=Q[:2,:2]; C=Q[0,0]; Bmat=Q[0,1]; Amat=Q[1,0]; Fmat=Q[1,1]
Rz=z*C+z*z*Bmat*Amat/(1-z*Fmat)
assert s.cancel(Rz-(-1)*Q.det()*z*(z-Fmat)/(1-z*Fmat))==0
assert s.cancel((1-z*Fmat)*(1-Rz)-(s.eye(2)-z*Q).det())==0
# scalar first-return probabilities with geometric tail
x=F(3,5)**2; y=F(4,5)**2
assert x+y*y/(1-x)==1
assert x+y*y*(2/(1-x)+x/(1-x)**2)==2
print('1285 unitary return determinant, energy and first-moment exact PASS')
# 1291 companion identity exact on finite order roots, modular recurrence at exact primitive complex rationals
I=s.I
count=0
for a,b in product((1,-1,I,-I),repeat=2):
    T=s.Matrix([[a+b,-a*b],[1,0]])
    for m in range(-7,8):
        P=T**m
        A_m=s.simplify(m*a**(m-1) if a==b else (a**m-b**m)/(a-b))
        B_m=s.simplify(a**m-A_m*a)
        assert (P-A_m*T-B_m*s.eye(2)).applyfunc(s.simplify)==s.zeros(2,2)
        count+=1
print('1291 signed companion identity',count)
