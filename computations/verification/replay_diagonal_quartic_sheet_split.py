#!/usr/bin/env python3
"""All-mode HJ Taylor recursion versus independent top harmonic Bell expansion. Complex rational results, no continuum sampling."""
from replay_four_sheet_coordinate_exact import *
def sc(q,D):return {h:times(q,v) for h,v in D.items() if v!=z}
def vertical4(D):return {h:v for h,v in D.items() if h[1]%4==0}
def projneg(D):return {h:v for h,v in D.items() if 2*h[0]==h[1] and h[1]}
def sumq(D):return sum(v[0] for v in D.values()),sum(v[1] for v in D.values())
def allmode():
 g=base();E={l:[{(0,0):(Q(1),0)}] for l in [-1,0,1]};R=[{}];W=[{}];D=[{}];G=[{}]
 for n in range(1,5):
  rn=sc(Q(1,n),addpoly(*(conv({h:v for h,v in g.items() if h[1]==l},E[l][n-1]) for l in [-1,0,1])));R.append(rn)
  w={h:times(-(h[0]-Q(3,4)*h[1])*Q(h[1],4),v) for h,v in rn.items() if h[1]};W.append(w);D.append(sc(4,vertical4(w)))
  G.append(addpoly(sc(Q(7,2),D[n]),*(sc(2,conv(D[j],D[n-j])) for j in range(1,n)),*(sc(-4,vertical4(conv(W[j],W[n-j]))) for j in range(1,n))))
  for l in E:
   A=addpoly(*(conv({h:times(-l*j*(h[0]-Q(3,4)*h[1]),v) for h,v in R[j].items()},E[l][n-j]) for j in range(1,n+1)))
   E[l].append(sc(Q(1,n),A))
 return R,W,D,G
def toponly():
 # Bell-polynomial derivatives E1=v1; E2=v2+v1²/2; E3=v3+v1v2+v1³/6.
 g={h:v for h,v in base().items() if h[1]==1};d=lambda D:{h:times(-h[0]+Q(3,4)*h[1],v) for h,v in D.items()}
 a1=g;v1=d(a1);a2=sc(Q(1,2),conv(g,v1));v2=d(a2);a3=sc(Q(1,3),conv(g,addpoly(v2,sc(Q(1,2),conv(v1,v1)))));v3=d(a3)
 a4=sc(Q(1,4),conv(g,addpoly(v3,conv(v1,v2),sc(Q(1,6),conv(v1,conv(v1,v1))))));return [a1,a2,a3,a4]
def main():
 R,W,D,G=allmode();b=toponly()
 for n in range(1,5):
  ck({h:v for h,v in R[n].items() if h[1]==n}==b[n-1],'independent top Bell recursion vs full signed action coefficients')
  ck(all(abs(l)<=n for _,l in R[n]),'exact vertical support')
  if n<4:ck(not projneg(D[n]) and not projneg(G[n]),'no difference along diagonal up to cubic')
 a=times(16,sumq(projneg(D[4])));f=times(16,sumq(projneg(G[4])));ck(a==(Q(-25823,4800000000000),0) and f==(Q(19665133061,3072000000000000),0),'old diagonal intensity and new fourth-split coefficients')
 fam=times(32,G[4][2,4]);ck(fam[0]==f[0],'parallel-line harmonic real coefficient at b=0');g=base();c0=g[9,0];ck(c0!=z and R[1].get((27,36),z)==z and R[2].get((22,29),z)==z,'transposed side absent at observed jets')
 q=lambda U:[str(v) for v in U]
 return dict(scope='full complex rational physical HJ jets through degree four plus independently derived top Bell coefficients; no spectral claim',numbers_of_nonzero_action_monomials=[len(r) for r in R[1:]],native_highest_horizontal_g90=q(c0),old_diagonal_mean_quartic_over_pi4=q(a),new_actual_diagonal_minus_bulk_fourth_over_pi4=q(f),whole_parallel_diagonal_harmonic_over_pi4_real_part_of_coefficient_times_e_b=q(fam))
if __name__=='__main__':print(json.dumps(main(),indent=2))
