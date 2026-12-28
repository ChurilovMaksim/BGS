#!/usr/bin/env python3
from decimal import Decimal as D,getcontext
import numpy as np
from scipy.linalg import expm
from scipy.optimize import linear_sum_assignment
getcontext().prec=60
def need(p,msg):
 if not p:raise RuntimeError(msg)
def guard(n,den):
 N=41**n;T=5*N//41;s=D(N)*D('1e-80');a=D('1.151');rho=D('.001');B=2*(1+D(T).ln());c=s*s*a*a*N/(4*(1-rho)**2);d=D(1)/den
 b=c/9*(1/d+B/(1-d))**2;v=2*d*(D(41)/5+2*b)+2*c/9*(1/d-2+2*B*((1-d)/d).ln()+B*B*(2-1/(1-d)))
 need((a*s)**3*T/(3*d)<rho,'uncertified cubic');return v
def numeric():
 rng=np.random.default_rng(413);q=0
 for n in (3,5,7,9):
  for j in range(5):
   a=np.sort(rng.choice(np.arange(9),size=n,replace=True))*2*np.pi/9+.137;M=np.diag(np.exp(1j*a));H=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));H=(H+H.conj().T)/15;U=np.linalg.solve(np.eye(n)-1j*H,(np.eye(n)+1j*H)@M);b=np.angle(np.linalg.eigvals(U))%(2*np.pi)
   ang=sorted(set(np.r_[0,a%(2*np.pi),(a+np.pi)%(2*np.pi),b,2*np.pi]));sumabs=0;zlist=[]
   for lo,hi in zip(ang,ang[1:]):
    if hi-lo<2e-11:continue
    t=(hi+lo)/2;v=np.tan((a-t)/2);xi=np.sum(np.linalg.eigvalsh(np.diag(v)+H)<0)-np.sum(v<0);legacy=np.sum(b<t)-np.sum((a%(2*np.pi))<t);zlist.append(xi-legacy)
    vu=np.exp(1j*t);Dop=np.diag(v);need(np.linalg.norm((np.eye(n)-1j*H)@(U-vu*np.eye(n))-1j*(Dop+H)@(M+vu*np.eye(n)))<2e-10,'Cayley order');sumabs+=(hi-lo)*abs(xi)/(2*np.pi)
   need(max(zlist)==min(zlist),'wrong sign or uncompensated pole in staircase')
   ds=np.angle(np.exp(1j*(a[:,None]-b[None,:])));row,col=linear_sum_assignment(abs(ds));w1=np.sum(abs(ds[row,col]))/(2*np.pi)
   need(w1<=sumabs+1e-10,'understated unfolded W1')
   q+=1
 return q
if __name__=='__main__':
 v32=max(guard(i,3000) for i in range(1,33));v31=max(guard(i,10**6) for i in range(1,32));need(v32<D('.043') and v31<D('.000039'),'claimed constants');print(f'PASS 63 finite physical integrated parameter guards, maximum W1 upper {v32:.10f}/{v31:.11f}; {numeric()} independent finite noncommuting Cayley staircases with repeated bare angles, all poles/crossings and optimal matrix transports.')
