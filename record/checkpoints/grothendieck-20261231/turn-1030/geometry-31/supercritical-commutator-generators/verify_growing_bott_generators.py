#!/usr/bin/env python3
import json,math,numpy as np

def need(c,m):
 if not c:raise AssertionError(m)
def tr(a):return sum(a)/len(a)
def norm(a):return math.sqrt(np.mean(np.abs(a)**2))
def main():
 ct=0;minratio=1e9;worsttrace=0.;worstindex=0.;lie=0;negative=0;proj=0;common=0;mincommon=1e9;maxoverlap=0.
 # Calibrated unitary model: shift by l and a diagonal ordinary axis with
 # small nonconstant phase. It tests *trace/log/modulus algebra*, not native H.
 for n in (41,121,1009,4099):
  j=np.arange(n);t=2*np.pi*j/n
  for tau in (.02,.1):
   Hf=np.exp(1j*(t+tau*np.cos(t)));floor=abs(tr(Hf));need(floor>.004,'nonzero calibrated anchor trace')
   maxl=max(2,n//30)
   lvals=sorted(set([1,2,maxl//2,maxl]))
   for l in lvals:
    for sign in (-1,1):
     h=sign*l;C=np.roll(Hf,h)*Hf.conj();Cminus=np.roll(Hf.conj(),-h)*Hf
     # Index exact in principal ball, both signs reversed preserves the value.
     need(np.max(np.abs(C-1))<.5,'finite principal ball')
     K=np.angle(C);Km=np.angle(Cminus);idx=sum(K)/(2*np.pi);idxm=sum(Km)/(2*np.pi)
     need(abs(idx+h)<1e-8 and abs(idxm-idx)<1e-8,'growing determinant index')
     worstindex=max(worstindex,abs(idx+h),abs(idxm-idx));negative+=1
     m=tr(C);d=norm(C-m);hmean=2*np.pi*round(idx)/n;Ac=(K-hmean)/hmean
     # Exact trace identity and strong noncentral estimate from scalar log comparison.
     te=abs(tr(C*Hf)-tr(Hf));need(te<1e-12,'trace identity');worsttrace=max(worsttrace,te)
     need(abs(1-m)*floor<=d+1e-12,'trace defect bound')
     need(abs(tr(1j*K)-np.log(m))<=2*d+1e-12,'scalar log Lipschitz')
     need(abs(hmean)<=2*d*(1+1/floor)+1e-12,'noncentral lower')
     need(norm(K-hmean)+1e-12>=d,'Duhamel log defect')
     minratio=min(minratio,norm(Ac));ct+=1
     Am=(Km-hmean)/hmean;B=(Ac+Am)/2
     rem=abs(tr((B+1)*Hf));maxoverlap=max(maxoverlap,rem);mincommon=min(mincommon,norm(B));common+=1
     bound=(np.max(np.abs(K))**2+np.max(np.abs(Km))**2)/(4*abs(hmean))+1e-12
     need(rem<=bound,'actual common trace overlap remainder bound')
     # Wrong scalar c=tr C is not replacement for C in trace log index unless d=0;
     # verify actual nonconstant calibrated generators at all nonzero winding.
     need(d>0,'noncentral calibrated generator');proj+=1
     if n==41 and l<=2:
      # log of paired adjoint commutator exactly equals difference sum of physical logs.
      p=K[:,None]-K[None,:];q=Km[:,None]-Km[None,:]
      phase=p[:,:,None,None]+q[None,None,:,:]
      need(np.max(np.abs(phase))<np.pi,'paired principal branch')
      need(np.max(np.abs(np.angle(np.exp(1j*phase))-phase))<1e-12,'paired Lie log identity')
      lie+=n**4
 print(json.dumps({'calibrated_noncentral_checks':ct,'negative_index_checks':negative,'noncentrality_checks':proj,'paired_log_phase_checks':lie,'min_rescaled_generator_HS':minratio,'common_trace_overlap_checks':common,'min_common_generator_HS':mincommon,'max_calibrated_common_overlap_error':maxoverlap,'worst_trace_error':worsttrace,'worst_bott_error':worstindex,'status':'PASS'},sort_keys=True))
if __name__=='__main__':main()
