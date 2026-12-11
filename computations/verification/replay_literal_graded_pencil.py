#!/usr/bin/env python3
"""Independent 460-decimal diagonalization at the literal scale of the 4x4 *graded classical coefficient pencil*, not the finite quantum unitary."""
from replay_subleading_graded_eigenpair import realrows,ck
import json,mpmath as mp
def main():
 mp.mp.dps=460;rows=realrows();labs=(1,-1,2,-2);t=mp.mpf('1e-80');r=t**4
 def e(i,j):
  h=abs(j);a,b=(rows[h].get(-i,(0,0)) if j>0 else rows[h].get(i,(0,0)));v=lambda q:mp.mpf(q.numerator)/q.denominator
  return (2*mp.pi)**(4*h)*mp.mpc(v(a),(-1 if j>0 else 1)*v(b))
 by=mp.matrix([[e(i,j) for j in labs] for i in labs]);M=mp.matrix([[by[i,j]*(1 if j<2 else r) for j in range(4)] for i in range(4)])
 eig=sorted(mp.eig(M,left=False,right=False),key=abs,reverse=True);real=sorted([x/r for x in eig[2:]],key=lambda x:x.real)
 H=by[:2,:2];L=by[:2,2:4];A=by[2:4,:2];B=by[2:4,2:4];schur=sorted(mp.eig(B-A*H**-1*L,left=False,right=False),key=lambda x:x.real)
 errs=[abs(x-y) for x,y in zip(real,schur)];ck(max(errs)<mp.mpf('1e-115') and all(abs(x.imag)<mp.mpf('1e-115') for x in real),'literal pencil tiny real eigenvalues agree with projected eighth-order effective matrix at high precision')
 G=A*H**-1;U=mp.matrix(4);Ui=mp.matrix(4);C=mp.matrix(4);T=mp.matrix(4)
 for A0 in (U,Ui):
  for i in range(4):A0[i,i]=1
 U[2:4,0:2]=G;Ui[2:4,0:2]=-G;T[:2,:2]=H;T[:2,2:4]=r*L;T[2:4,2:4]=r*(B-A*H**-1*L)
 C[:2,:2]=H-r*L*G;C[2:4,:2]=A-r*B*G;C[:2,2:4]=r*L;C[2:4,2:4]=r*B
 ck(mp.norm(U*T*Ui-C)<mp.mpf('1e-450'),'literal finite triangular comparator signs/noncommutative products')
 return dict(scope='high-precision independent diagonalization of the four-mode graded native CLASSICAL pencil at t=10^-80; not finite quantum diagonalization or standalone proof of analytic tails',decimal_precision=mp.mp.dps,small_pair_scaled_by_t8=[mp.nstr(x.real,45) for x in real],max_absolute_discrepancy_to_native_Schur_centers=mp.nstr(max(errs),12),first_pair_scaled_by_t4=[[mp.nstr(x.real,26),mp.nstr(x.imag,26)] for x in eig[:2]])
if __name__=='__main__':print(json.dumps(main(),indent=2))
