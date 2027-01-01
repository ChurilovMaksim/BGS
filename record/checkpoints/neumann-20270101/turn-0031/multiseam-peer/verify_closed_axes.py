"""Independent exact reconnection/flux/conditional-axis stress for bee36a4b."""
from pathlib import Path
from itertools import permutations
from collections import Counter
from fractions import Fraction as Q
import hashlib,json
D=Path(__file__).resolve().parents[2]/'neumann_20270101/native_noncommon/hard/native_canonical_critical_multiseam_permutation_tilings.md';C=Counter()
def ck(k,x,n=1):
 if not x:raise ArithmeticError(k)
 C[k]+=n
ck('source',hashlib.sha256(D.read_bytes()).hexdigest()=='bee36a4ba5e2732bc940058bb95b53d3383bab73d4c7f30b1f8bc684d98042b7')
for k in range(3,10):
 sig=tuple((i+1)%k for i in range(k));I=list(range(k))
 for pp in permutations(range(1,k)):
  pp=(0,)+pp;tau=[0]*k;inv=[0]*k
  for l,i in enumerate(pp):tau[i]=pp[(l+1)%k];inv[tau[i]]=i
  pi=[sig[inv[j]] for j in I];piv=[pi.index(i) for i in I];a=set(I);cycles=[]
  while a:
   i=min(a);c=[]
   while i in a:a.remove(i);c.append(i);i=pi[i]
   cycles.append(c)
  ck('true_relative_even_permutation',(k-len(cycles))%2==0)
  if len(cycles)>1:axes=(('u',cycles[0][0]),('u',cycles[1][0]))
  else:
   i=0;j=next(j for j in I if j!=i and j!=piv[i]);axes=(('u',i),('s',j))
  used=[{('u',j),('s',j)} for j in I]+[{('u',pi[j]),('s',j)} for j in I]
  # True hard coordinate walls can couple two different unstable coords or two stable coords of one edge; still no joint chosen axes.
  used +=[{('u',j),('u',pi[j])} for j in I]+[{('s',j),('s',pi[j])} for j in I]
  ck('actual_oscillatory_gate_incidence_no_joint_factor',all(not set(axes)<=z for z in used));ck('linear_correction_has_untouched_location',all(any(i not in (j,pi[j]) for i in I) for j in I))
  c=[(3*j*j+5*j+1)%17-8 for j in I];g=[(7*j+pi[j])%11-5 for j in I];new=[g[j]+c[pi[j]]-c[j] for j in I]
  ck('closed_holonomy_invariant_each_cycle',all(sum(g[j] for j in cyc)==sum(new[j] for j in cyc) for cyc in cycles))
  if k<=7:
   gains=[Q(2)**((j%3)-1) for j in I];u=[Q(5*i+2,7) for i in I];s=[Q(3*i*i-1,5) for i in I]
   P=lambda U,S:sum((U[pi[j]]/gains[j]-U[j])*S[j] for j in I)
   z=P(u,s)
   for t,i in axes:
    U=u.copy();S=s.copy();(U if t=='u' else S)[i]+=1
    grad=s[piv[i]]/gains[piv[i]]-s[i] if t=='u' else u[pi[i]]/gains[i]-u[i]
    ck('true_affine_forward_backward_direction',P(U,S)-z==grad)
   U=u.copy();S=s.copy();increments=[]
   for t,i in axes:
    X=u.copy();Y=s.copy();(X if t=='u' else Y)[i]+=2;increments.append(P(X,Y)-z);(U if t=='u' else S)[i]+=2
   ck('mixed_conditional_phase_exactly_separable',P(U,S)-z==sum(increments))
   # Nonbalanced calendars/slips; p_j precedes q_j=πι, not two independent target roots.
   base=24;us=[base+((i%3)-1) for i in I];vs=[us[(j+1)%k] for j in I];m=sum(us);src={0:0};tar={0:0}
   for j in range(1,k):src[j]=src[j-1]+us[j-1];tar[pp[j]]=tar[pp[j-1]]+vs[pp[j-1]]
   aa=[(tar[j]-src[j])%m for j in I];ee=[us[inv[j]]-vs[inv[j]] for j in I]
   ck('sum_signed_small_drifts',sum(ee)==0)
   for j in I:
    if pi[j]==j:ck('singleton_drift_equals_true_lag_difference',ee[j]%m==(aa[inv[j]]-aa[j])%m)
print(json.dumps({'checks':sum(C.values()),'counters':dict(sorted(C.items()))},sort_keys=True,indent=2))
