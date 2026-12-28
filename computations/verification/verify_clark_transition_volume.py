#!/usr/bin/env python3
"""Independent exact volume by differentiating ordinary rank-one residues, not the cofactor formula."""
import json
import math
import random
from fractions import Fraction as F
import numpy as np


def must(x,s):
    if not x: raise RuntimeError(s)


def det(M):
    M=[a[:] for a in M];d=F(1);n=len(M)
    for i in range(n):
        k=next((k for k in range(i,n) if M[k][i]),None)
        if k is None:return F(0)
        if k!=i:M[i],M[k]=M[k],M[i];d=-d
        a=M[i][i];d*=a
        for j in range(i+1,n):
            rat=M[j][i]/a
            for l in range(i+1,n):M[j][l]-=rat*M[i][l]
    return d


def solve(M,b):
    M=[a[:]+[x] for a,x in zip(M,b)];n=len(b)
    for i in range(n):
        k=next(k for k in range(i,n) if M[k][i]);M[i],M[k]=M[k],M[i]
        a=M[i][i];M[i]=[x/a for x in M[i]]
        for j in range(n):
            if j!=i:
                a=M[j][i]; M[j]=[x-a*y for x,y in zip(M[j],M[i])]
    return [m[-1] for m in M]


def run():
  R=random.Random(598); cases=0
  for n in range(2,10):
    for trial in range(3):
      g=sorted(R.sample(range(-24,25),2*n)); u=[F(x,7) for x in g[::2]]; v=[F(x,7) for x in g[1::2]]
      C=[[(1+a*b)/(b-a) for b in v] for a in u]
      # Compute common c via direct solution of forward zero-differences and normalization.
      p=solve([[row[k]-row[0] for row in C] for k in range(1,n)]+[[F(1)]*n],[F(0)]*(n-1)+[F(1)])
      c=sum(p[i]*C[i][0] for i in range(n)); s2=1/(1+c*c)
      q=solve([[a-b for a,b in zip(C[k],C[0])] for k in range(1,n)]+[[F(1)]*n],[F(0)]*(n-1)+[F(1)])
      must(min(p+q)>0,"strict physical masses")
      # Differentiate the simple forward rational secular equation and then log of reverse residues.
      Y=[[p[i]*(1+C[i][k]**2)/sum(p[j]*(1+C[j][k]**2) for j in range(n)) for i in range(n)] for k in range(n)]
      V=[[F(0) if k==l else (1+v[k]*v[l])/(v[k]-v[l]) for l in range(n)] for k in range(n)]
      D=[]
      for k in range(n):
        rr=[]
        for i in range(n):
          dydx=Y[k][i]
          first=sum(C[j][k]*(dydx-int(j==i)) for j in range(n))
          second=sum(V[k][j]*(dydx-Y[j][i]) for j in range(n))
          rr.append(q[k]*(first-second)/2)
        D.append(rr)
      must(all(sum(D[k][j] for k in range(n))==0 for j in range(n)),"normalization differential")
      J=abs(det([row[1:] for row in D[1:]]));must(J>0,"nondegenerate direct Jacobian")
      T=[[s2*p[i]*q[k]*(1+C[i][k]**2) for k in range(n)] for i in range(n)]
      L=[[int(i==j)-sum(T[i][k]*T[j][k] for k in range(n)) for j in range(n)] for i in range(n)]
      detplus=n*det([row[1:] for row in L[1:]])
      must(J**2 * n*n * (4*s2)**(n-1)*math.prod(p)==detplus**2*math.prod(q),"volume determinant")
      for i in range(n):
        for j in range(n):
          # (I-TT^T)dx = -2 s² Dp C dq, any individual original angle change.
          must(L[i][j]==-2*s2*p[i]*sum(C[i][k]*D[k][j] for k in range(n)),"transition differential")
      cases+=1
  modes=0
  for n in range(2,32):
   for phi in [.2,1.3,math.pi,5.1]:
    j=np.arange(n);s=np.sin(phi/2)
    T=(s/(n*np.sin((2*np.pi*j+phi)/(2*n))))**2
    q=np.fft.fft(T)
    for k in range(1,n):
     must(abs(1-abs(q[k])**2-4*s*s*k*(n-k)/n**2)<4e-13,"clock Fourier multiplier"); modes+=1
  print(json.dumps(dict(exact_rational_residue_differential_cases=cases,clock_modes=modes),sort_keys=True))


if __name__=="__main__":run()
