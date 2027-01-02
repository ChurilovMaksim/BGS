from fractions import Fraction as Q
import random,json,math,cmath
rng=random.Random(5992)
counts={'cyclic_survival_telescopes':0,'history_norm':0,'exact_ratio_norm':0,'skew_compression':0,'adverse_nonhermitian':0}
for M in range(7,51):
 for ell in range(1,min(10,M)):
  g=[Q(rng.randrange(9),8) for _ in range(M)];q=[1-x for x in g]
  nu=[Q(1,M)]*M
  prod=lambda seq:math.prod(seq,start=Q(1))
  B=lambda i,j:prod(q[(i+t)%M] for t in range(j))
  H=lambda i,j:g[i]*prod(q[(i-t)%M] for t in range(1,j+1))
  mean_B=lambda j:sum(B(i,j)*nu[i] for i in range(M))
  t=[]
  for j in range(ell):
   tj=sum(H(i,j)*nu[i] for i in range(M))
   if tj!=mean_B(j)-mean_B(j+1):raise ValueError('cyclic telescope')
   t.append(tj)
   counts['cyclic_survival_telescopes']+=1
  L2=sum(sum(H(i,j) for j in range(ell))**2*nu[i] for i in range(M))
  rhs=sum((2*j+1)*v for j,v in enumerate(t))
  if rhs!=1+2*sum(mean_B(j) for j in range(1,ell))-(2*ell-1)*mean_B(ell):raise ValueError('weighted telescope')
  if L2>rhs:raise ValueError('positive bound')
  counts['history_norm']+=1
for rep in range(300):
 K=complex(rng.uniform(.5,2),rng.uniform(-1,1))
 x=complex(rng.random(),rng.random());y=complex(rng.random(),rng.random())
 w=rng.random()
 Z=x*y*K
 if abs(abs(Z)**2*abs(w/K)**2-abs(x*y)**2*w*w)>1e-12:raise ValueError('ratio norm')
 counts['exact_ratio_norm']+=1
 n=5
 beta=[complex(rng.random(),rng.random()) for _ in range(n)]
 A=[complex(rng.random(),rng.random()) for _ in range(n)]
 B=[rng.random() for _ in range(n)]
 trace=sum(v*a for v,a in zip(beta,A))*sum(v*b for v,b in zip(beta,B)).conjugate()
 S=[[A[i]*B[j] for j in range(n)] for i in range(n)]
 skew=sum(beta[i]*(S[i][j]-S[j][i].conjugate())/(2j)*beta[j].conjugate() for i in range(n) for j in range(n))
 if abs(skew-trace.imag)>1e-12:raise ValueError('skew compression')
 counts['skew_compression']+=1
 if abs(trace.imag)>1e-4:counts['adverse_nonhermitian']+=1
if min(counts.values())==0:raise ValueError('coverage')
print(json.dumps(counts,sort_keys=True))
