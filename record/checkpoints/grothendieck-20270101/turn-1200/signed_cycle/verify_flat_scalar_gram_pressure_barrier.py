#!/usr/bin/env python3
if not __debug__:
 raise SystemExit('Refuse optimized mode')
import numpy as np
def check(N,M):
 D=M*M; j=np.arange(D); z,w=np.meshgrid(j,j,indexing='ij')
 e=lambda x:np.exp(2j*np.pi*x/D)
 c=e(j*j); Z=1+N/D+2*np.sqrt(N)/D**1.5
 A=(e(z*w)/D+np.sqrt(N)/D**1.5*c[None,:])/np.sqrt(Z)
 T=np.fft.ifft2(A)*D*D
 assert abs(np.linalg.norm(A)**2-1)<1e-10
 assert np.max(abs(T))<=1+np.sqrt(N)+1e-10
 assert np.max(abs(abs(T[1:,:])**2-1/Z))<1e-9
 G=A@A.conj().T
 mask=~np.eye(D,dtype=bool)
 assert np.max(abs(G[mask]))<=(N+2*np.sqrt(N))/(Z*D**2)+1e-12
 H=np.sum(abs(A.sum(axis=0))**2); expected=(1+N+2*np.sqrt(N/D))/Z
 assert abs(H-expected)<1e-9
 for v in (1,2,D//2):
  r=np.sum(np.roll(A,-v,axis=0)*np.conj(A))
  assert abs(r-(N/D+2*np.sqrt(N)/D**1.5)/Z)<1e-9
 # Sparse subgroup has exactly M minimum centered l∞ spacing.
 t=np.arange(1,D); x=((M*t+D//2)%D)-D//2;y=((t+D//2)%D)-D//2
 assert np.min(np.maximum(abs(x),abs(y)))==M
 return D,H/N,np.max(abs(T))
if __name__=='__main__':
 for N,M in ((5,11),(7,21),(11,31)):
  print('D,Half/N,max |T|',check(N,M))
 print('PASS exact finite full Fourier, positive Gram/correlation and sparse-node controls')
