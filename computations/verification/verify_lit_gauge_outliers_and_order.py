#!/usr/bin/env python3
"""Independent exact rational path enumeration and real polynomial bracket certificate."""
from fractions import Fraction as F
from itertools import product
from math import pi
import sympy as sp

def need(a,m):
 if not a: raise RuntimeError(m)
def paths(k,l,b):
 # Enumeration by length-4 WORDS rather than dynamic recurrence.
 R={0:F(1),-1:-F(1,2),1:-F(1,2),-7:F(1,2),7:F(1,2),-6:-F(1,4),6:-F(1,4),-8:-F(1,4),8:-F(1,4)}
 out={}
 for aa in product(R,repeat=4):
  K=k;L=l;z=F(1)
  for a in aa:z*=R[a]*(L*a-K*b);K+=a;L+=b
  out[K]=out.get(K,0)+z
 return out
def main():
 d=paths(-3,-4,1); q=sp.Rational; ph=((-3-4*sp.I)/5)**4;V=sp.zeros(71,2);E=sp.zeros(71,2);E[34,0]=E[36,1]=1
 for k,v in d.items():
  V[35+k,0]=q(v)*ph;V[35-k,1]=q(v)*sp.conjugate(ph)
 need(d[-35]==F(35**4,256) and d[29]!=0,'isolated endpoint')
 for h,one,two in [(-1,F(245,32),F(153125,32)),(1,-F(189,128),-F(453789,128))]:
  need(paths(-1,0,h)[3*h]==one and d[-6-h]==two,'eight propagator brackets')
 B=(E.H*V).applyfunc(sp.simplify);W=(V.H*V).applyfunc(sp.simplify)
 M=B.H.row_join(W).col_join(sp.eye(2).row_join(B))/2
 p=sp.Poly(M.charpoly('x').as_expr().expand(),sp.Symbol('x'),domain=sp.QQ)
 intervals=[(-1041900,-1041890),(-687770,-687760),(687755,687765),(1041885,1041895)]
 for a,b in intervals: need(p.eval(a)*p.eval(b)<0,'exact opposite determinant signs')
 f=(2*pi)**4/(24*200**4)
 for I in intervals:
  for v in I:
   need(F(26,1000)<abs(v)*(2*F(333,106))**4/(24*200**4) and abs(v)*(2*F(22,7))**4/(24*200**4)<F(44,1000),'rigorous physical scale brackets')
 for k,native,bcap,target in [(8,F(418,10**6),F(1754,10000),F(82,100)),(4,F(8634,10**5),F(2137,10**4),F(43,100))]:
  from math import sqrt
  H=41**5/5;R=1024;sumgap=sum(F(k-j,j) for j in range(1,k)); sine=2**(1-k)+2*k*.00553+2*sqrt(8*R*float(sumgap)/(pi*(H-4*R)))
  need(sine<float(bcap) and 1-k*native-bcap>target,'multilag fair-bit discrepancy')
 t=F(1,10**80);s=2000*t
 need(2*s**4<F(1,10**304) and 2560*s**24<10**86*t**24 and 10**86*t**24<F(1,8*10**24)*t**16,'literal harmonic derivative guards')
 print('PASS 3*9^4 directed physical four-bracket words; 4 exact opposite-sign characteristic polynomial intervals:',intervals)
 print('PASS leading enhanced eigenrates:',[(round(a*f,9),round(b*f,9)) for a,b in intervals],'; 2 multilag coupling threshold checks; exact literal tau tail guards.')
if __name__=='__main__':main()
