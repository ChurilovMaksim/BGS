from fractions import Fraction as Q
import random,json,itertools
rng=random.Random(5995)
counts={'cross_shift_count':0,'inverse_phase':0,'distinct_group_derivative':0,'equal_clock_rank':0}
for q in range(3,8):
 for k in range(1,q):
  l=q-k
  # all equal-clock rows add independent equation to exact balance
  sg=[1]*k+[-1]*l
  for i,j in itertools.combinations(range(q),2):
   eq=[0]*q;eq[i]=1;eq[j]=-1
   if all(sg[a]*eq[b]==sg[b]*eq[a] for a,b in itertools.combinations(range(q),2)):raise ValueError('rank')
   counts['equal_clock_rank']+=1
  for rep in range(30):
   M=120
   P=[0]+sorted(rng.sample(range(1,M),k-1));Qp=[0]+sorted(rng.sample(range(1,M),l-1))
   L=3
   bad=[t for t in range(M) if any(min((p-t-z)%M,(t+z-p)%M)<L for p in P for z in Qp)]
   if len(bad)>k*l*(2*L-1):raise ValueError('shift count')
   counts['cross_shift_count']+=1
   H=lambda u,s:u*s*(1+(u+s)/2)
   u=[Q(rng.randrange(20),20) for _ in range(q)];s=[Q(rng.randrange(20),20) for _ in range(q)]
   def phase(U,S):return sum(H(U[i],S[i])-H(U[i],S[(i+1)%len(U)]) for i in range(len(U)))
   for U,S in ((u[:k],s[:k]),(u[k:],s[k:])):
    Us=U;Ss=S[1:]+S[:1]
    direct=sum(H(Us[(i+1)%len(U)],Ss[i])-H(Us[i],Ss[i]) for i in range(len(U)))
    if phase(U,S)!=direct:raise ValueError('inverse phase')
    counts['inverse_phase']+=1
   U,S=(u[:k],s[:k]) if k>=2 else (u[k:],s[k:])
   U0,U1=U.copy(),U.copy();eps=Q(1,1000);U0[0]+=eps;U1[0]-=eps
   der=(phase(U0,S)-phase(U1,S))/(2*eps)
   expected=(S[0]-S[1])*(1+U[0]+(S[0]+S[1])/2)
   if der!=expected:raise ValueError('derivative')
   counts['distinct_group_derivative']+=1
print(json.dumps(counts,sort_keys=True))
