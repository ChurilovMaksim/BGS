#!/usr/bin/env python3
'''Finite spectral-matrix checks; no use of sampled data as asymptotic evidence.'''
from fractions import Fraction as F
import math, numpy as np
import scipy.linalg as la
from verify_positive_weyl_full_pin_frame import weyl, make_native

def need(x,s):
 if not x: raise ArithmeticError(s)
def run(n,p,Q,U):
 vals,V=la.schur(U,output='complex');z=np.diag(vals);idx=np.arange(n);W=[weyl(n,a,b) for a in range(n) for b in range(n)];K=[a*n+b for a in range(n) for b in range(n) if (a*Q)%n==0 and (b*Q)%n==0];Lp=int(round(p**(int(round(math.log(n,p)))//2)));A=(np.abs(V.conj().T@W[0]@V)**2);need(np.linalg.norm(A-np.eye(n))<1e-10,'unitary eigenbasis');
 # P_K(E_j) by the complementary symplectic-annihilator CP channel.
 C=[a*n+b for a in range(n) for b in range(n) if a%Q==0 and b%Q==0];D=sum(abs(V.conj().T@W[c]@V)**2 for c in C)/len(C);need(np.max(np.abs(D-D.T))<1e-11 and np.max(np.abs(D.sum(1)-1))<1e-11 and D.min()>-1e-14,'symmetric stochastic D');
 # Separate linear normalized Weyl projection of each eigenprojector, rather than recoding CP coefficients.
 E=[np.outer(V[:,j],V[:,j].conjugate()) for j in idx];Ksum=np.array([[sum((np.vdot(W[k],E[i]).conjugate()*np.vdot(W[k],E[j]))/n for k in K) for j in idx] for i in idx]);need(np.max(np.abs(Ksum-D))<5e-11,'dual completeness');
 if Q==Lp:
  # Character projectors directly by averaging commuting Weyls, rank r can exceed 1.
  r=n//(Q*Q);blocks=[]
  for a in range(Q):
   for b in range(Q):
    P=sum(np.exp(2j*np.pi*((a*x+b*y)%Q)/Q)*W[(n//Q*x)*n+n//Q*y] for x in range(Q) for y in range(Q))/(Q*Q);need(np.linalg.norm(P@P-P)<1e-10 and abs(np.trace(P)-r)<1e-10,'rank block');blocks.append(np.real_if_close(np.diag(V.conj().T@P@V)))
  B=np.array(blocks);need(np.max(abs(B.T@B/r-D))<1e-10,'explicit Gram D');
 beta=1+n/Q**2*(np.eye(n)-D);need(beta.min()>-1e-10,'measured positive weights');weights=[(.5,0),(.9,1),(.4,3),(.72,n+3),(.31,n+11)];T=0;Dc=0;V0=0;ne=0
 # Include zero and high clocks to check diagonal normalization independently.
 for w,h in weights:
  Z=z**h;P=np.outer(Z,Z.conjugate());v=np.linalg.matrix_power(U,h);u=np.array([np.vdot(Y,v)/n for Y in W]);nu=sum(abs(u[k])**2 for k in K);need(abs(np.sum(D*P)/n-nu)<9e-10,'positive entire temporal coefficient');ne+=w*nu;T+=w*np.sum(beta*P)/(n*n);Dc+=w*np.trace(beta)/(n*n);V0+=w*abs(np.trace(v)/n)**2
 need(abs(T-V0-(sum(w for w,h in weights)-ne)/Q**2)<1e-10,'full signed readout');need(abs(Dc-(sum(w for w,h in weights)/n)*(1+n/Q**2-np.trace(D)/Q**2))<5e-11,'diagonal independently weighted');
 # Raw local arc mass and full signed difference, excluding any reliance on positive Khat.
 xx=np.mod((np.angle(z)[:,None]-np.angle(z)[None,:])/(2*np.pi),1);xx[xx>1-1e-11]=0;checks=0
 for left in [0,.061,.32,.71,.99]:
  for width in [.017,.11,.5,.71,1.]:
   on=np.mod(xx-left,1)<width;delta=float(np.mod(-left,1)<width);ordinary=on.sum()/n;measured=beta[on].sum()/n;prob=D[on].sum()/n;need(abs((measured-ordinary)-n/Q**2*(delta-prob))<2e-10,'arbitrary wrapped Borel arc');checks+=1
 return n*n,checks

def main():
 rng=np.random.default_rng(20261230);entry=arc=0
 for p,n,Q in [(3,9,3),(3,27,3),(3,27,9),(5,25,5),(5,25,1)]:
  A=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));U=np.linalg.qr(A)[0];x,y=run(n,p,Q,U);entry+=x;arc+=y
 # Raw physical family in one actual dimension, Q=1 only; isolated finite audit, not a local-law test.
 x,y=run(41,41,1,make_native(41));entry+=x;arc+=y
 print('PASS: independent CP/normalized-Weyl/actual spectral-block identities in',entry,'matrix slots,',arc,'wrapped pair windows, noncommutative K above Planck, parity and physical U41 guards')
if __name__=='__main__':main()
