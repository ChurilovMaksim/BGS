if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from collections import Counter
from hashlib import sha256
from pathlib import Path
import itertools,json
import numpy as np

EXPECT='81211437ca762e55a5c4253417ca5fd5d5bfb8a6be06846485974578f58fc4a3'

def main():
 src=Path(__file__).resolve().parents[2]/'mathematics/fixed-map/native_full_trace_moving_first_arrival_cone_and_sparse_short_flights.md';assert sha256(src.read_bytes()).hexdigest()==EXPECT
 c=Counter();r=np.random.default_rng(20270101);H=np.array([[1,1,1,1],[1,-1,1,-1],[1,1,-1,-1],[1,-1,-1,1]],dtype='int64'); B=H[:,[3,0,2,1]]*np.array([1,-1,1,1]); assert np.array_equal(B@B.T,4*np.eye(4,dtype=int)); c['source_bound']+=1
 for n,W,den in ((4,B,2),(16,np.kron(B,B),4)):
  for trial in range(13):
   m=int(r.integers(3,8));d=int(r.integers(1,min(4,n)));labs=r.permutation(n);roots=[labs[i:i+d] for i in range(0,n,d)];tr=0;free=np.linalg.matrix_power(W,m)
   for fixed in roots:
    p=[fixed]+[r.choice(n,size=int(r.integers(0,d+1)),replace=False) for j in range(1,m)]+[fixed]
    cuts=[np.diag(np.isin(np.arange(n),v).astype(int)) for v in p];A={};first={}
    for i in range(m):
     for j in range(i+1,m+1):
      A[i,j]=cuts[j]@np.linalg.matrix_power(W,j-i)@cuts[i];reuse=A[i,j].copy(); prod=cuts[i].copy()
      for k in range(i+1,j):prod=(np.eye(n,dtype=int)-cuts[k])@W@prod;reuse-=A[k,j]@first[i,k] if (k,j) in A else cuts[j]@np.linalg.matrix_power(W,j-k)@cuts[k]@first[i,k]
      first[i,j]=cuts[j]@W@prod
      assert np.array_equal(first[i,j],reuse);c['exact_flight_first_cut']+=1
    rec=np.zeros((n,n),dtype='int64')
    for mask in itertools.product((False,True),repeat=m-1):
     marks=[0]+[k for k in range(1,m) if mask[k-1]]+[m];prod=cuts[0].copy()
     for i,j in zip(marks,marks[1:]):prod=first[i,j]@prod
     rec+=prod;c['operator_records']+=1
    assert np.array_equal(rec,cuts[m]@free@cuts[0]);tr+=np.trace(rec);c['root_sums']+=1
   assert tr==np.trace(free);c['whole_native_algebra']+=1
  if n==16:
   idx=np.array([5*i for i in range(4)]);v=np.zeros(16,dtype=int);v[idx]=1;P=np.diag(v);V=P@W@P
   for m in range(1,10):assert np.array_equal(np.linalg.matrix_power(V,m)@v,(den**m)*v);c['critical_identity_obstruction']+=1
 # Tilt exponents are deliberately adversarial (very slowly increasing H is allowed); no O(log N) wrongly presumed there.
 for T in (11,20,45,91):
  import math
  logH=4*T*math.log(16)
  for e in (.1,.25,.5,1.3,2.1):
   if T>=2*(1+e)/e:assert 1-(T-1)*(1+e)/T<=-.5*e+3e-15;c['depth_tilt']+=1
  import math
  L=math.log(T)/T;r=math.exp(-2*L);sy=2*math.exp(-.5*logH);G=r**(T+1)/(1-r)+sy*r*(1-r**T)/(1-r);assert G<.5;c['short_tilt']+=1
 print(json.dumps({'status':'PASS','matches':EXPECT,'counts':dict(c)},sort_keys=True))
if __name__=='__main__':main()
