"""Independent peer of 9f05152f. Full t=3 cat roots, named from actual points. Structural tests only."""
import hashlib, json, math
from collections import Counter, defaultdict
from pathlib import Path
import numpy as np
P=Path(__file__).parent
TARGET='9f05152fd70a004f493463444c88511af56ac3a0ff88ac65fed0b1c28ad12a82'
peer_source=P.parent.parent/'jan2-native-seam/prediction/native_one_sided_half_itinerary_list_erasure.md'
if peer_source.exists() and hashlib.sha256(peer_source.read_bytes()).hexdigest()!=TARGET: raise RuntimeError('source changed')
log=Counter(); neg=Counter()
def ck(tag,cond,num=1):
 if not cond: raise AssertionError(tag)
 log[tag]+=int(num)
def adverse(tag,cond):
 if not cond: raise AssertionError(tag)
 neg[tag]+=1
records=[]
for t in range(1,4):
 a,b=1,0
 for _ in range(t):a,b=3*a+4*b,2*a+3*b
 d=4*b;dx=2*b;K=13
 x=(2*np.repeat(np.arange(dx),d)).astype(np.int64);y=np.tile(np.arange(d),dx)
 x0=x.copy(); y0=y.copy(); xs=[];ys=[];names=[];g=[];N=len(x)
 for i in range(2*t):
  xs.append(x.copy());ys.append(y.copy())
  # Each slab is shorter than 1/8; same complete 2t name implies equality by expansivity (||A||_infty=7).
  names.append((K*x//d)*K+K*y//d)
  g.append(math.acosh(3)+.19*np.sin(2*np.pi*x/d)+.077*np.cos(2*np.pi*(x-y)/d))
  x,y=(3*x+4*y)%d,(2*x+3*y)%d
 ck('2t_true_fixed',bool(np.all(x==x0) and np.all(y==y0)),N)
 xx=np.array(xs);yy=np.array(ys);g=np.array(g)
 def code(seq):
  q=np.zeros(N,dtype=np.int64)
  for n in seq:q=q*(K*K)+n
  return q
 past=code(names[:t]);future=code(names[t:])
 ck('both_geometric_names_unique',len(set(zip(past.tolist(),future.tolist())))==N,N)
 # Conditional full Y, future-name mod selection with parity-varying schedules, errors defined in exact torus mesh.
 T=1+int(round(math.exp(math.acosh(3)*t)));A=np.exp(-g[:t].sum(axis=0));B=np.exp(-g[t:].sum(axis=0))
 mags=A**1.5*B**.5/(1+T*A)**1.99
 second=T**-1.5*B**.5;ck('directional_clipping_with_nonconstant_two_sided_potential',bool(np.all(mags<=second)),N)
 gr=defaultdict(list)
 for i,v in enumerate(future.tolist()):gr[v].append(i)
 cap={v:max(second[ids]) for v,ids in gr.items()}; zsumcap=sum(cap.values())
 # For actual joint geometrical groups, no independence assumptions.  Unrestricted other endpoint; adversarial Y-dependent different budgets and masks, some zero.
 absfull=mags.sum(); usum=0.; ub=0.; arng=np.arange(N,dtype=np.int64); caseweights=[0.,0.,0.]
 for yyid in [0,N//3,N//2-1,N-1]:
  cm=0.; one=0.; budget=0.
  direction=1 if yyid%2==0 else -1
  fail=np.zeros((t,N),dtype=bool)
  for i0 in range(t):
   j=t+(i0 if direction>0 else t-1-i0)
   # Torus-affine isometry with Y-dependent translation at one controlling time.
   xoff=int(x0[yyid]) if yyid%3 else 0; yoff=int(y0[yyid]) if yyid%3 else 0
   dd=lambda z:np.minimum(z%d,(-z)%d)
   fail[i0]=(np.maximum(dd(xs[i0]-direction*xs[j]-xoff),dd(ys[i0]-direction*ys[j]-yoff))*60>d)
  for lim in range(min(t,2)+1):
   ids=np.flatnonzero(fail.sum(axis=0)<=lim)
   tuples=set()
   for idx in ids:
    ii=int(idx);failure=[j for j in range(t) if fail[j,ii]]
    key=(int(future[ii]),tuple((j,int(names[j][ii])) for j in failure))
    if key in tuples: raise ValueError('Hamming encoding failed')
    tuples.add(key)
   cc=Counter(future[ids].tolist())
   ck('injection_for_physical_self_reversal_and_Y_dependent_prediction',len(tuples)==len(ids),len(ids))
   ck('each_physical_future_has_its_own_Hamming_ball',max(cc.values(),default=0)<=sum(math.comb(t,h)*(K*K)**h for h in range(lim+1)),len(cc))
  for v,ids0 in gr.items():
   ids=np.array(ids0);r=(v+7*yyid)%4; nsel=min(r,len(ids))
   # Genuine non-product rows. Choose worst nsel by known envelope, not by product sampling.
   chosen=ids[np.argsort(-mags[ids])[:nsel]]
   maxm=sum(mags[chosen]); bound=cap[v]*nsel
   if maxm>bound*(1+1e-14):raise AssertionError('adaptive mass')
   cm+=maxm;one+=bound;budget+=nsel
  ck('variable_row_bound_for_unrestricted_partners',cm<=one*(1+1e-13) and one<=3*zsumcap*(1+1e-13),len(gr))
  usum+=cm*mags[yyid];ub+=one*mags[yyid]
 ck('two_endpoint_signed_mask_reserve',usum<=ub*(1+3e-13))
 if t==3:
  adverse('future_alone_does_not_determine_short_root',max(map(len,gr.values()))>3)
  past_counter=Counter(past.tolist());p_anchor=max(past_counter,key=past_counter.get); selected=np.flatnonzero(past==p_anchor)
  adverse('one_sided_rank_one_selector_can_have_large_transpose_degree',len(np.unique(future[selected]))==len(selected)>3)
  adverse('a_single_conditioned_partner_can_accept_unboundedly_many_first_labels',len(gr)>500)
 records.append({'half':t,'true_roots':N,'future_names':len(gr),'largest_fibre':max(map(len,gr.values()))})
# Strong counterexample to remaking the first-half bound by applying the edge factor to the other side: normalized ratio is unbounded on a two-sided weighted natural domain.
for L in (20.,40.,70.):
 x=math.exp(L); B=math.exp(-3*L); A=math.exp(-L/3)
 true=A**1.5*B**.5/(1+x*A)**1.99
 sw=A**1.5*B**.5/(1+x*B)**1.99
 adverse('misplaced_edge_clipping_fails',sw>x**-1.5*B**.5 and true<=x**-1.5*B**.5)
print(json.dumps({'target':TARGET,'controls':log,'total':sum(log.values()),'negative':neg,'geometric_data':records,'note':'structural roots via actual bare cat; weighted finite analogue is not a kicked exponent proof'},sort_keys=True,indent=2))
