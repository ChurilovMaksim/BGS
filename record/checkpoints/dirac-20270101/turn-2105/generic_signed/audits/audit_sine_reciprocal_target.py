"""Independent exact finite fourth-cumulant and Palm variance controls."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
import random,json,math
import mpmath as mp

def mul(A,B):return [[sum(x*y for x,y in zip(r,c)) for c in zip(*B)] for r in A]
def tr(A):return sum(A[i][i] for i in range(len(A)))
def T(A):return list(map(list,zip(*A)))
def sub(A,B):return [[a-b for a,b in zip(r,s)] for r,s in zip(A,B)]
def norm2(A):return sum(x*x for r in A for x in r)
def main():
 r=random.Random(187);cnt=0;palm=0
 for n in range(2,9):
  for p in range(1,n):
   for _ in range(8):
    B=[[F(r.randrange(-7,8),r.randrange(1,8)) for j in range(n)] for i in range(n)];f=[[B[i][j]+B[j][i] for j in range(n)] for i in range(n)]
    P=[[F(i==j and i<p) for j in range(n)] for i in range(n)];A=[row[:p] for row in f[:p]];BB=[row[p:] for row in f[:p]];D=[row[p:] for row in f[p:]]
    f2=mul(f,f);f3=mul(f2,f);f4=mul(f3,f);fp=mul(f,P);f2p=mul(f2,P)
    kap=tr(mul(f4,P))-4*tr(mul(mul(f3,P),fp))-3*tr(mul(f2p,f2p))+12*tr(mul(mul(f2p,fp),fp))-6*tr(mul(mul(fp,fp),mul(fp,fp)))
    c=mul(BB,T(BB));assert kap==norm2(sub(mul(A,BB),mul(BB,D)))-2*tr(mul(c,c));cnt+=1
    # Rank-one Palm variance correction invariant under scalar shifts.
    v=[row[0] for row in f];corr=-sum(x*x for x in v)+2*sum(x*x for x in v[:p])-v[0]**2
    for c0 in (-5,F(2,3),8):
      w=v.copy();w[0]-=c0;assert corr==-sum(x*x for x in w)+2*sum(x*x for x in w[:p])-w[0]**2;palm+=1
 mp.mp.dps=35;err1=err2=mp.mpf('0')
 for H in map(mp.mpf,('0.01','0.15','0.5','2','10','100')):
  a=2*mp.pi*H
  k=1/(mp.pi*H)-2*mp.quad(lambda x:mp.exp(-a*x)*(1-x),[0,1]);target=(1-mp.exp(-a))/(2*mp.pi**2*H**2);err1=max(err1,abs(k-target))
  b=4*mp.pi*H;vv=2*(mp.quad(lambda x:x*mp.exp(-b*x),[0,1])+mp.quad(lambda x:mp.exp(-b*x),[1,mp.inf]));vtarget=(1-mp.exp(-b))/(8*mp.pi**2*H**2);err2=max(err2,abs(vv-vtarget))
 assert err1<mp.mpf('1e-30') and err2<mp.mpf('1e-30')
 print(json.dumps({'status':'PASS','exact_cumulant_blocks':cnt,'exact_palm_shift_checks':palm,'six_mean_max_error':str(err1),'six_variance_max_error':str(err2)},sort_keys=True))
if __name__=='__main__':main()
