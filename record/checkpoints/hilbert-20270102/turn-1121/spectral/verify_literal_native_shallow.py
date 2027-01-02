#!/usr/bin/env python3
"""High-precision finite port census on the unheated literal matrix (no asymptotic inference)."""
import mpmath as mp
import json,sys
if not __debug__: raise RuntimeError('fail closed')
mp.mp.dps=258
pi=mp.pi; ii=mp.j; tau=mp.mpf('1e-80');rows=[]
for N in (map(int,sys.argv[1:]) if len(sys.argv)>1 else (3,5,9,11,41)):
 roots=[mp.exp(2*pi*ii*j/N) for j in range(N)];M=mp.matrix(N,N);A=mp.zeros(N,N)
 for x in range(N):
  c=lambda h,q: mp.cos(2*pi*h*q/N);s=lambda h,q:mp.sin(2*pi*h*q/N);r=lambda q:(1-c(7,q))*(1+c(1,q))
  A[x,x]=c(7,x)+r(x)/10+r(x)*s(1,x)/100-mp.mpf('.1')
  z=mp.mpc(-3,-4)/5*r((x+pow(2,-1,N))%N)/200
  A[x,(x+1)%N]=z;A[(x+1)%N,x]=mp.conj(z)
  for y in range(N):M[x,y]=roots[(-pow(8,-1,N)*(3*x*x-2*x*y+3*y*y))%N]/mp.sqrt(N)
 U=mp.expm(ii*N*tau*A)*M;I=mp.eye(N)
 assert mp.norm(U.H*U-I)<mp.mpf('1e-248') and mp.norm(U-M)>mp.mpf('1e-81')
 vals=mp.eig(U,left=False,right=False); assert max(abs(1-abs(v)) for v in vals)<mp.mpf('1e-244')
 lam=sorted([z/abs(z) for z in vals],key=lambda z:float(mp.arg(z))); t=sorted([(mp.arg(z)%(2*pi)) for z in lam]);lam=[mp.exp(ii*x) for x in t]
 gaps=[(t[(k+1)%N]-t[k])%(2*pi)*N for k in range(N)]
 assert min(gaps)>0 and abs(sum(gaps)-2*pi*N)<mp.mpf('1e-246')
 # Every positive mark vector defines a genuine cyclic port in the exact native eigenbasis.
 # Disjoint rationally specified profiles demonstrate dependence without claiming a finite Haar average.
 for kind in (0,1):
  w=[mp.mpf(1) if not kind else mp.mpf((1+(7*j+3)%11)**2) for j in range(N)];w=[s/sum(w) for s in w];v=mp.matrix(list(map(mp.sqrt,w)));e=mp.matrix([1]+[0]*(N-1));a=v-e
  Q=I-2*a*a.H/(a.H*a)[0]; B=Q[:,1:];C=B.H*mp.diag(lam)*B
  pp=mp.eig(C,left=False,right=False);pp=[mp.mpf(0)]+pp
  assert max(abs(z) for z in pp)<1
  P=mp.matrix([[(1-abs(z)**2)/abs(L-z)**2 for L in lam] for z in pp])
  rowerr=max(abs(sum(w[j]*P[i,j] for j in range(N))-1) for i in range(N));colerr=max(abs(w[j]*sum(P[i,j] for i in range(N))-1) for j in range(N))
  assert max(rowerr,colerr)<mp.mpf('1e-78'), (N,rowerr,colerr)
  depth=sorted([-N*mp.log(abs(z)) for z in pp if z]); dd=[mp.mpf(x) for x in ('1e-170','1e-150','.01','.5')];ss=[mp.mpf(x) for x in ('1e-90','1e-70','.1')]
  rows.append({'N':N,'port':'equal' if not kind else 'rational-positive','min_unfolded_gap':mp.nstr(min(gaps),8),'min_true_depth':mp.nstr(depth[0],8),'width_counts':{str(float(d)):sum(z<=d for z in depth) for d in dd},'gap_counts':{str(float(s)):sum(g<=s for g in gaps) for s in ss},'max_row_col_error':mp.nstr(max(rowerr,colerr),4)})
print(json.dumps({'literal_coupling':'1e-80','precision_digits':mp.mp.dps,'rows':rows},sort_keys=True,indent=2))
