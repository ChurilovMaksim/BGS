"""Finite exact collar occupancy adversaries and algebraic crossing degrees."""
if not __debug__:raise RuntimeError('optimized Python prohibited')
import sympy as sp
from itertools import product
from fractions import Fraction as Q
from collections import Counter
import json
C=Counter()
def ck(k,t):
 if not t: raise ArithmeticError(k)
 C[k]+=1
# δ=1, origin near either cell wall; original labels include both tied threshold and jittered exterior labels.
for b,o,dx in product((31,32,Q(133,4)),(Q(0),Q(1,11),Q(99,100)),(Q(-1,11),Q(0),Q(1,11))):
 X=[Q(-2),o-Q(1,99),o,o,o+Q(1,100),Q(3),Q(4),o+b-Q(1,100),o+b,o+b,o+b+Q(1,99),o+b+2]
 for lc,rc in product([False,True],repeat=2):
  selected=[i for i,x in enumerate(X) if (x>o or (lc and x==o)) and (x<o+b or (rc and x==o+b))]
  Y=[v+dx for v in X]; sel=[Y[i] for i in selected]; whole=Counter(q//1 for q in Y);picked=Counter(q//1 for q in sel)
  inner=[c for c in whole if c>=2 and c+1<=b-2];ck('all interior counts forced through boundary ties',all(whole[t]==picked[t] for t in inner))
  ck('bounded collar cell count regardless ties',len({q//1 for q in sel}-set(inner))<=16)
  cc=sorted(max(Q(0),min(b,(w//1)+Q(1,2))) for w in sel); orig=sorted(X[i]-o for i in selected);ck('sorted clamped cover error incl changing origins',len(cc)==len(orig) and all(abs(x-y)<=2 for x,y in zip(cc,orig)))
a,b,c,d,z,x,y=sp.symbols('a b c d z x y');I=sp.I
U=sp.Matrix([[0,1,0],[0,0,I],[1,0,0]]); A=sp.Matrix([[a,b+I*c,0],[b-I*c,d,0],[0,0,0]])
f=sp.Poly((z*(sp.eye(3)-I*A)-(sp.eye(3)+I*A)*U).det(),a,b,c,d)
ck('full noncommutative rank-two port total degree',f.total_degree()==2)
def R(v,w):return sp.eye(3)+(w-1)*v*v.T/(v.T*v)[0]
w=sp.symbols('w0:3');v=[sp.Matrix([1,1,0]),sp.Matrix([0,1,1]),sp.Matrix([1,0,1])]
B=U
for vv,ww in zip(v,w):B=B*R(vv,ww)*U
f=sp.Poly((z*sp.eye(3)-B).det(),*w);ck('noncommuting interspersed rank-one list multiaffinity',all(max(m[t] for m,_ in f.terms())==1 for t in range(3)))
print(json.dumps(dict(C),sort_keys=True))
