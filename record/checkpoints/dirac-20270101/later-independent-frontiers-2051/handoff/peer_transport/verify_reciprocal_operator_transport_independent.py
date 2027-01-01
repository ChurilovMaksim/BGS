if not __debug__:
 raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
import numpy as np
import json,math
from collections import Counter
from scipy.optimize import linear_sum_assignment
rng=np.random.default_rng(2027010162);C=Counter()
def kern(t,H,N):
 a=2*np.pi*H/N;q=2*np.pi*t/N;D=2*np.sinh(a/2)**2+2*np.sin(q/2)**2;P=np.sinh(a)/N;k=P/D;b=2*np.pi/N;Dp=b*np.sin(q);Dpp=b*b*np.cos(q);return k,-k*Dp/D,k*(2*(Dp/D)**2-Dpp/D)
def data(x,u,H,c):
 N=len(x);K,Kp,Kpp=kern(x[:,None]+u-x[None,:],H,N);R=1/(1+c*K.sum(1));w=R[:,None]**2*c*K;return R,w,K,Kp,Kpp
def evaluate(x,H,c,us,v=None):
 N=len(x);D=[data(x,u,H,c) for u in us];R=np.array([d[0]for d in D]);val=np.mean(R.prod(0))
 if v is None:return val
 dv=v[:,None]-v[None,:];Rp=[];Rpp=[]
 for RR,w,k,kp,kpp in D:
  d1=c*np.sum(kp*dv,axis=1);d2=c*np.sum(kpp*dv*dv,axis=1);Rp.append(-RR**2*d1);Rpp.append(2*RR**3*d1*d1-RR**2*d2)
 Rp=np.array(Rp);Rpp=np.array(Rpp);rr=R.prod(0);first=np.mean(rr*np.sum(Rp/R,axis=0));second=np.mean(rr*(np.sum(Rpp/R-(Rp/R)**2,axis=0)+np.sum(Rp/R,axis=0)**2));return val,first,second
for N in (5,17,50):
 for H in (.03,.3,2.,N):
  for c in (.0001,.05,1.,35.,100000.):
   for mode in range(3):
    x=rng.uniform(0,N,N) if mode==0 else np.concatenate([np.zeros(N//2),rng.uniform(0,N,N-N//2)]) if mode==1 else np.zeros(N);us=[0.,.3*H,2*H];v=rng.normal(size=N)
    for u in us:
     R,w,K,Kp,Kpp=data(x,u,H,c);gam=1/(np.pi*(1+(1+abs(u)/H)**2));assert np.max(w.sum(1))<=.25+1e-14 and np.max(w.sum(0))<=np.e/(2*gam)+1e-10;assert np.max(abs(Kp)/K)<=1/H+1e-10;assert np.max(abs(Kpp)/K)<=10/H**2+1e-9;C['row_column_kernel_bounds']+=1
    f,d1,d2=evaluate(x,H,c,us,v);h=1e-4*H/max(1,np.linalg.norm(v,np.inf));fp=evaluate(x+h*v,H,c,us);fm=evaluate(x-h*v,H,c,us);assert abs((fp-fm)/(2*h)-d1)<=1e-5*max(1,abs(d1));assert abs((fp+fm-2*f)/(h*h)-d2)<1e-3*max(1,abs(d2));C['directional_derivative_control']+=1
    # Actual directional first/Hessian bounds from row+column constants, not fit to data.
    B=sum(.25+np.e* np.pi*(1+(1+abs(u)/H)**2)/2 for u in us);assert abs(d1)<=B*np.sum(abs(v))/(N*H)+1e-10 and abs(d2)<=20*len(us)*B*np.sum(v*v)/(N*H*H)+1e-9;C['global_directional_bound']+=1
    if mode>0:
     v0=np.zeros(N);v0[0]=1;v0[1]=-1;_,g,_=evaluate(x,H,c,us,v0);assert abs(g)<1e-10;C['collision_exact_symmetry']+=1
# Rank-one phase matching: circular shortest angular assignments controlled by total phase path.
for N in (3,8,15):
 for phi in (-2.9,-.3,1e-4,.8,4.):
  for _ in range(8):
   U=np.linalg.qr(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)))[0];v=rng.normal(size=N)+1j*rng.normal(size=N);v/=np.linalg.norm(v);V=(np.eye(N)+(np.exp(1j*phi)-1)*np.outer(v,v.conj()))@U
   x=np.angle(np.linalg.eigvals(U));y=np.angle(np.linalg.eigvals(V));cost=abs(np.angle(np.exp(1j*(x[:,None]-y[None,:]))));i,j=linear_sum_assignment(cost);assert cost[i,j].sum()<=abs(phi)+1e-10;C['rank_one_phase_matching']+=1
   H=.2;f=evaluate(N*x/(2*np.pi),H,1.,[0.]);g=evaluate(N*y/(2*np.pi),H,1.,[0.]);B=.25+np.e*np.pi;assert abs(f-g)<=B*abs(phi)/(2*np.pi*H)+1e-10;C['rank_one_sensor_transport']+=1
   T=np.linalg.qr(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)))[0];diff=np.linalg.svd(T-U,compute_uv=False).sum();ang=np.sum(abs(np.angle(np.linalg.eigvals(T@U.conj().T))));assert ang<=np.pi/2*diff+1e-10;C['principal_trace_norm_bound']+=1
print(json.dumps({'status':'PASS','counts':dict(C),'total':sum(C.values())},sort_keys=True))
