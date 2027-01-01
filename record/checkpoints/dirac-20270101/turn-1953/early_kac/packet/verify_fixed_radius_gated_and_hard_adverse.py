"""Finite hard-boundary obstruction and smooth gate commutator diagnostics."""
if not __debug__:
 raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from math import pi
import numpy as np
import json
from verify_signed_rough_gram_and_diameter import rough_q_phi,k0vec

def main():
 hard=[];smooth=[];adverse=0
 # Flat hard stable interval J=[0,1] exact kernel; fixed radial pulse with support away from equal positions.
 x=np.linspace(0,1,16384,endpoint=False)+1/32768;P=k0vec(5.5*x)-k0vec(x); # translated pulse on u-v for I=[0,1]
 keep=P>0;d=x[keep];w=2*(1-d)*P[keep]/d**2;target=2*np.trapezoid(w,d)
 for K in (16,32,64,128,256,512,1024,2048):
  val=np.trapezoid(w*(2-2*np.cos(K*d)),d);hard.append(float(val));adverse+=1
 assert target>0 and abs(hard[-1]-target)<.01
 # Smooth stable gate vanishes at fixed boundary; nonflat rough density from previous test, actual no phase smoothing.
 for K in (32,64,128,256,512):
  n=max(320,int(2*K));u=np.linspace(-1,1,n,endpoint=False)+1/n;s=u.copy();q,ph,xi=rough_q_phi(u,s);h=2/n
  gate=np.where(abs(s)<.8,np.exp(-1/np.maximum(1e-14,.8**2-s*s)),0.);gate/=np.max(gate)
  T=np.sqrt(K)*h*np.sqrt(q)*np.exp(1j*K*ph)*gate[None,:];A=T@T.conj().T
  C=(u[:,None]-u[None,:])*A;cn=np.linalg.norm(C,'fro');# anchor weight independent of other row endpoint
  P=(1+0.12*np.cos(2*u[:,None]))*(1+0.1*np.sin(2*s[None,:]));AP=T@(T*P).conj().T
  wn=np.linalg.norm((u[:,None]-u[None,:])*AP,'fro');smooth.append((float(K),float(cn),float(wn)))
 assert smooth[-1][1]<smooth[0][1] and smooth[-1][2]<smooth[0][2]
 print(json.dumps(dict(HardStableFlatPositiveLoopLimit=float(target),hard_actual_loop_values=hard,smooth_gated_nonflat_coordinate_commutators=smooth,hard_adverse_scales=adverse,gated_scales=len(smooth)),sort_keys=True))
if __name__=='__main__':main()
