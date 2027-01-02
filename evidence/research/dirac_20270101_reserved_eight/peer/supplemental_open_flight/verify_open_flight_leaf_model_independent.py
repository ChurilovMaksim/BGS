"""Exact local affine leaf-length and connection-transport sign controls (not true nonlinear FIO tests)."""
if not __debug__:
 raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from itertools import product
import json

def area_rect(x,y):
 return x*y

def path_qdp(*pts):
 return sum((p[0]+q[0])*(q[1]-p[1])/2 for p,q in zip(pts,pts[1:]))
def main():
 leaf=trans=seam=0
 for lam,m,s,U,a,b in product((5,6),(1,3,7,10),(F(-1,37),F(2,31),F(0)),(F(-1,41),F(1,43),F(0)),(F(-2,3),F(4,5)),(F(-7,9),F(3,8))):
  L=F(lam**m);delta=F(1,12);r=(F(0),F(0));y=(F(0),s);x=(U/L,s)
  assert abs(s)<=delta and abs(U)<=delta
  for t in range(m+1):
   lt=F(lam**t);xr=(lt*x[0],x[1]/lt);yr=(F(0),s/lt);assert abs(xr[0])+abs(xr[1])<=delta*(F(1,lam**t)+F(1,lam**(m-t)))
   assert abs(yr[1])==abs(s)/lt and abs(xr[0]-yr[0])==abs(U)/F(lam**(m-t));leaf+=1
  f=lambda z:(L*z[0]+a,z[1]/L+b)
  z0=path_qdp(r,y,x);z1=path_qdp(f(r),f(y),f(x));assert z1-z0==a*s/L # pullback alpha-alpha exact primitive a p/L
  trans+=1
  br=(U,s);e=(F(0),s);o=(F(0),F(0));st=(U,F(0))
  assert path_qdp(e,br,st,o,e)==-area_rect(U,s);seam+=1
 print(json.dumps(dict(exact_two_ended_affine_leaf_controls=leaf,connection_covariance_with_nonzero_deck_like_translation=trans,oriented_rectangular_ribbons=seam),sort_keys=True))
if __name__=='__main__':main()
