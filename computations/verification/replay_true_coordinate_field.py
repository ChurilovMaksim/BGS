#!/usr/bin/env python3
"""Finite actual original coordinate matrices and mixed offset mass identities. Literal small grids remain in the bare plateau."""
import numpy as np,json
from math import pi
from replay_four_sheet_coordinate_exact import ck
def main():
 rows=[]
 for n in [7,11,25,41,65,101]:
  x=np.arange(n);i,j=np.meshgrid(x,x,indexing='ij');P=(3*i*i-2*i*j+3*j*j)%n;M=np.exp(2j*pi*((-pow(8,-1,n)*P)%n)/n)/np.sqrt(n)
  q=x/n;r=lambda q:(1-np.cos(14*pi*q))*(1+np.cos(2*pi*q));V=np.cos(14*pi*q)+r(q)*(.1+np.sin(2*pi*q)/100)-.1
  A=np.diag(V.astype(complex));a=(-3-4j)/1000*r(q+(1+1/n)/2);A[x,(x+1)%n]+=a;A[(x+1)%n,x]+=a.conjugate()
  d,v=np.linalg.eigh(A)
  for t in (1e-80,.031):
   U=(v*np.exp(1j*n*t*d))@v.conj().T@M
   err=np.max(abs(U.conj().T@U-np.eye(n)));ck(err<2e-13,'finite actual unitary');I=n*abs(U)**2;fourth=float((I**2).mean());T=[]
   for cp,c in [(0,0),(-4,-4),(2,-3)]:
    B=U*np.roll(U.conjugate(),(-cp,-c),axis=(0,1));si=np.linalg.svd(B,compute_uv=False);hs=float(np.sum(si*si));intensity=float(np.mean(I*np.roll(I,(-cp,-c),axis=(0,1))));ck(abs(hs-intensity)<2e-13 and si[0]<1+2e-13,'true finite shared offset identity and contraction')
    if t<1e-20:ck(abs(fourth-1)<2e-13 and abs(si[0]-1)<2e-13 and abs(hs-1)<2e-13,'correct bare small-N plateau at literal pin')
    T.append([cp,c,round(hs,10),round(float(si[0]),10)])
   rows.append(dict(N=n,t=t,unitarity_residual=float(f'{err:.3g}'),unmodified_coordinate_fourth=round(fourth,10),offset_HS_squared_and_max_sv=T))
 return dict(scope='True native dense matrix and squared offset-mass identities at literal small dimensions (bare plateau) and a deliberately enlarged stress coupling. No finite empirical onset for the literal four-Haar law follows.',cases=rows)
if __name__=='__main__':print(json.dumps(main(),indent=2))
