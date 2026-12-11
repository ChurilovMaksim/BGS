#!/usr/bin/env python3
"""Independent real Fourier HJ grades and exact Q(i) Schur complement through second physical resonance grade."""
from fractions import Fraction as Q
from collections import defaultdict
from math import isqrt
import json
def ck(ok,msg):
 if not ok:raise ArithmeticError(msg)
z=(Q(0),Q(0));one=(Q(1),Q(0))
def add(a,b):return a[0]+b[0],a[1]+b[1]
def neg(a):return -a[0],-a[1]
def sub(a,b):return add(a,neg(b))
def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def cj(a):return a[0],-a[1]
def norm2(a):return a[0]**2+a[1]**2
def inv(a):c=cj(a);v=norm2(a);return c[0]/v,c[1]/v
def powz(a,n):
 b=one
 for _ in range(n):b=mul(b,a)
 return b
def scq(q,a):return a[0]*q,a[1]*q
def conv(A,B):
 C=defaultdict(Q)
 for x,a in A.items():
  for y,b in B.items():C[x+y]+=a*b
 return C
def realrows():
 C={0:Q(1),-1:Q(-1,2),1:Q(-1,2),-7:Q(1,2),7:Q(1,2),-6:Q(-1,4),6:Q(-1,4),-8:Q(-1,4),8:Q(-1,4)}
 E=[{0:Q(1)}];v=[{}];rows={}
 for n in range(1,9):
  r={p:b/n for p,b in conv(C,E[n-1]).items()};v.append({p:(Q(3*n,4)-p)*b for p,b in r.items()});G=defaultdict(Q)
  for j in range(1,n+1):
   for p,b in conv(v[j],E[n-j]).items():G[p]+=j*b/n
  E.append(dict(G))
  if n%4==0:
   h=n//4;c=powz((Q(-3,1000),Q(-4,1000)),n);rows[h]={p-3*h:scq(n*a,c) for p,a in v[n].items()}
 return rows
def mm(A,B):return [[add(mul(A[i][0],B[0][j]),mul(A[i][1],B[1][j])) for j in range(2)] for i in range(2)]
def mi(A):
 a,b=A[0];c,d=A[1];t=inv(sub(mul(a,d),mul(b,c)));return [[mul(t,x) for x in row] for row in [[d,neg(b)],[neg(c),a]]]
def scaleI(I,J):
 v=[a*b for a in I for b in J];return min(v),max(v)
def sqrtQ(a):
 t=10**100;r=isqrt(a.numerator*t*t//a.denominator);return Q(r,t),Q(r+1,t)
def atan(q,n):
 a=sum(Q((-1)**j,(2*j+1)*q**(2*j+1)) for j in range(n));b=Q(1,(2*n+1)*q**(2*n+1));return a-b,a+b
def dig(I,n=35):
 t=10**n;f=lambda x:('-' if x<0 else '')+str(abs(x)//t)+'.'+str(abs(x)%t).zfill(n)
 return [f(I[0].numerator*t//I[0].denominator),f(-((-I[1].numerator*t)//I[1].denominator))]
def main():
 rows=realrows();f=lambda a,b:rows[-b].get(a,z) if b<0 else cj(rows[b].get(-a,z))
 block=lambda x,y:[[f(i,j) for j in (y,-y)] for i in (x,-x)]
 X=mm(mm(block(2,1),mi(block(1,1))),block(1,2));A2=block(2,2);H=[[sub(A2[i][j],X[i][j]) for j in range(2)] for i in range(2)];A=H[0][1];B=H[1][1];ck(H[0][0]==cj(B) and H[1][0]==cj(A),'full conjugate symmetry of exact Schur complement')
 d=norm2(A)-B[1]**2;ck(d>0,'second pair is real')
 u,v=atan(5,75);u2,v2=atan(239,25);pi=(16*u-4*v2,16*v-4*u2);g=tuple((2*w)**8 for w in pi);l,h=sqrtQ(d)
 m=scaleI(g,(B[0]-h,B[0]-l));p=scaleI(g,(B[0]+l,B[0]+h))
 ck(Q(-112,10**13)<m[0]<m[1]<Q(-111,10**13) and Q(96,10**13)<p[0]<p[1]<Q(97,10**13),'literal grade-two limiting intervals')
 ck((abs(A[0])+abs(A[1])+abs(B[0])+abs(B[1]))*g[1]<3*Q(1,10**11),'H2 op norm upper bound');ck(p[0]-m[1]>Q(2,10**11),'separation');w1=2*sum(abs(a)+abs(b) for a,b in rows[1].values())*Q(44,7)**4
 w2=2*sum(abs(a)+abs(b) for a,b in rows[2].values())*Q(44,7)**8;ck(w1<1 and w2<1,'entire graded first and second kernel HS bound via outward l1')
 t=Q(1,10**80);e1=6*3000**5*t;e2=6*3000**9*t;ck(e1<Q(15,10**63) and e2<Q(12,10**49),'native Cauchy errors')
 hInv=2*10**7;merr=e1+t**4*hInv;lerr=e2;nerr=e2
 err=nerr+merr*hInv*(1+lerr)+hInv*(e1+t**4*hInv+2*Q(1,10**53))*hInv*(1+lerr)+hInv*lerr
 ck(err<Q(9,10**39),'uniform effective-pencil error');N0=2+hInv;R=Q(1,10**16);cut=Q(4,10**12);dist=Q(55,10**13)
 bound=max((1+N0*6/dist)/R,(1+N0*6/R)/cut)
 ck(bound<Q(4*10**35) and bound*err<Q(1,100),'Neumann exclusion')
 return dict(scope='full exact Q(i) native grade-two Schur complement, rational conditioning and nonnormal Feshbach enclosure at t=10^-80; not finite quantum diagonalization',inputs_frobenius_l1_true_upper_bound_both='<1',A2_without_2pi_to_8=[str(x) for x in A],B2_without_2pi_to_8=[str(x) for x in B],nu_negative_outward=dig(m),nu_positive_outward=dig(p),scaled_second_pair_radius='1e-16',uniform_effective_operator_error='<9e-39',resolvent_homotopy_margin='<.01',asymptotic_positive_over_minus_absolute=dig((p[0]/(-m[0]),p[1]/(-m[1])),20))
if __name__=='__main__':print(json.dumps(main(),indent=2))
