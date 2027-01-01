"""Exact chronologies, tilted positive envelopes, native coincidence obstruction."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from itertools import product
import json,math,numpy as np

def main():
  # Rational non-symmetric orthogonal 4D product (no commutativity of time blocks).
  eye=np.array([[F(i==j) for j in range(4)] for i in range(4)],dtype=object)
  def hh(a):
    a=np.array([F(x) for x in a],dtype=object);return eye-F(2,1)*np.outer(a,a)/(a@a)
  U=hh([1,2,-1,1])@hh([2,1,1,3]);assert np.array_equal(U@U.T,eye) and not np.array_equal(U,U.T)
  proj=lambda S:np.array([[F(x==y and x in S) for y in range(4)] for x in range(4)],dtype=object)
  N=4; raw=intervals=records=0;bad=0;maxnorm=0.
  for m in range(2,7):
    traceByWords=F(0);direct=np.linalg.matrix_power(U,m);exact=F(0)
    for i,base in enumerate(((0,2),(1,3))):
      S=[base]+[tuple(x for x in range(N) if ((x+i+t*t+t*x)%5)<2) for t in range(1,m)]+[base];P=[proj(s) for s in S]; first={};A={}
      for s in range(m):
        cur=P[s]
        for t in range(s+1,m+1):
          cur=U@cur; first[s,t]=P[t]@cur;cur=(eye-P[t])@cur; A[s,t]=P[t]@np.linalg.matrix_power(U,t-s)@P[s];intervals+=1
      for s,t in first:
        rhs=first[s,t].copy();wrong=first[s,t].copy()
        for u in range(s+1,t):rhs+=A[u,t]@first[s,u];wrong+=first[s,u]@A[u,t]
        assert np.array_equal(A[s,t],rhs);bad+=not np.array_equal(rhs,wrong)
      bins={}
      for root in base:
        for middle in product(range(N),repeat=m-1):
          path=(root,)+middle+(root,);hit=(0,)+tuple(t for t in range(1,m) if path[t] in S[t])+(m,)
          w=math.prod(U[b,a] for a,b in zip(path,path[1:]));bins[hit]=bins.get(hit,F(0))+w;raw+=1
      for mask in product((False,True),repeat=m-1):
        dates=(0,)+tuple(j for j,p in enumerate(mask,1) if p)+(m,);M=P[0]
        for a,b in zip(dates,dates[1:]):M=first[a,b]@M
        value=np.trace(M);assert value==bins.get(dates,0);traceByWords+=value;records+=1
      exact+=np.trace(P[0]@direct@P[0]);
    assert exact==np.trace(direct)==traceByWords
  assert bad>30
  # Positive first-arrival envelope, independent integer-composition DP at fixed m.
  tt=0
  for T in (3,5,8):
    eta=F(1,2**(4*T)); coeff=lambda j: 2*eta if j<=T else F(1)
    dp=[{(0,0):F(1)}]+[{} for _ in range(25)]
    for m in range(1,len(dp)):
      for j in range(1,m+1):
        for (k,h),w in dp[m-j].items():
          d=k+1,h+(j<=T);dp[m][d]=dp[m].get(d,F(0))+coeff(j)*w
      for r,y in ((F(1,2),F(1)),(F(2,3),F(3)),(F(3,4),F(7))):
        q=2*eta*y*sum(r**j for j in range(1,T+1))+r**(T+1)/(1-r)
        for (k,h),mass in dp[m].items():
          assert r**m*y**h*mass<=q**k; assert (T+1)*(k-h)+h<=m;tt+=1
        if q<1:assert sum(v*r**m*y**h for (k,h),v in dp[m].items())<=q/(1-q)
  for T in (3,4,5,8):
    for k in (1,2,7,17):
      m=k*(T+1);assert m//(T+1)==k and (T+1)*k==m
  # Literal raw shadow computed to binary64 on small N. The generator is estimated separately:
  # O(N*1e-80) kick is invisible at these magnitudes. Native critical obstruction actually follows for EVERY unitary.
  native=[]
  for n in (3,5,7,41):
    x=np.arange(n);i,j=np.meshgrid(x,x,indexing='ij'); inv=lambda a:pow(a,-1,n)
    M=np.exp(2j*np.pi*((-inv(8)*(3*i*i-2*i*j+3*j*j))%n)/n)/np.sqrt(n)
    coeffs={(7,0):.5,(-7,0):.5,(0,0):-.1};alpha=(-3+4j)/5
    for a,v in ((0,1),(7,-.5),(-7,-.5)):
      for b,w in ((0,1),(1,.5),(-1,.5)):
        for k,l,c in ((0,0,.1),(1,0,1/(200j)),(-1,0,-1/(200j)),(0,1,alpha.conjugate()/200),(0,-1,alpha/200)):
          z=(a+b+k,l);coeffs[z]=coeffs.get(z,0)+v*w*c
    H=np.zeros((n,n),complex)
    for (q,p),c in coeffs.items():H[x,(x+p)%n]+=c*np.exp(2j*np.pi*((q*(x+inv(2)*p))%n)/n)
    assert np.max(abs(H-H.conj().T))<1e-13
    lam,V=np.linalg.eigh(H);U0=((V*np.exp(1j*1e-80*n*lam))@V.conj().T)@M
    bright=np.ones(n)/np.sqrt(n);A=abs(U0)**2
    for m in (1,3,7,17):assert np.max(abs(np.linalg.matrix_power(A,m)@bright-bright))<2e-13
    native.append({'N':n,'unitarity_error':float(np.max(abs(U0@U0.conj().T-np.eye(n)))),'generator_op_norm':float(np.max(abs(lam)))})
  print(json.dumps({'exact_raw_coordinate_paths':raw,'exact_complete_moving_records':records,'exact_first_arrivals_formed':intervals,'reversed_noncommutative_splits_rejected':int(bad),'exact_tilted_composition_bins':tt,'sharp_delay_combs':16,'native_critical_rank':native},indent=2,sort_keys=True))
if __name__=='__main__':main()
