from fractions import Fraction as Q
import random,json,math,cmath
rng=random.Random(5993)
counts={'cyclic_target_identity':0,'history_tail':0,'join_phase_ratio':0,'leaf_derivative':0}
for M in range(10,36):
 for m in range(4,M-3):
  ell=min(4,m,M-m)
  g=[Q(rng.randrange(9),8) for _ in range(M)];q=[1-x for x in g]
  B=lambda i,j:math.prod((q[(i+t)%M] for t in range(j)),start=Q(1))
  h=lambda i,a:g[i%M]*math.prod((q[(i-t)%M] for t in range(1,a+1)),start=Q(1))
  target=sum(sum(h(i,a)*h(i+m+b-a,b) for a in range(ell) for b in range(ell)) for i in range(M))
  direct=sum((1-B(i,ell))*(1-B(i+m,ell)) for i in range(M))
  if target!=direct:raise ValueError('cyclic target')
  counts['cyclic_target_identity']+=1
  for j0 in range(ell):
   tail=sum(sum(h(i,a) for a in range(j0,ell)) for i in range(M))
   if tail!=sum(B(i,j0)-B(i,ell) for i in range(M)):raise ValueError('history tail')
   counts['history_tail']+=1
for _ in range(300):
 K=complex(rng.uniform(.5,2),rng.uniform(-1,1))
 x=complex(rng.random(),rng.random());y=complex(rng.random(),rng.random())
 if abs(abs(x*y*K)**2/K-abs(x*y)**2*K.conjugate())>1e-12:raise ValueError('phase ratio')
 counts['join_phase_ratio']+=1
 # C^1 density ρ(u,s)=1+u+s, exact oriented area polynomial on unit chart.
 u1,u2,s1,s2=[rng.random() for _ in range(4)]
 J=lambda v:(v-u1)*(s2-s1)*(1+(v+u1+s1+s2)/2)
 der=(s2-s1)*(1+u2+(s1+s2)/2)
 h0=1e-5
 err=abs((J(u2+h0)-J(u2-h0))/(2*h0)-der)
 if err>1e-9 or abs(der)+1e-14<abs(s2-s1):raise ValueError('area derivative')
 counts['leaf_derivative']+=1
# Exact one-variable integrated bare rectangle test, midpoint after integrating u.
vals=[]
for N in (16,64,256,1024,4096):
 M=100*N
 s=(k+.5 for k in range(M))
 I=4*sum((1-u/M)*(1-math.cos(N*u/M))/(N*u/M)**2 for u in s)/M
 if abs(I)>10/N:raise ValueError('rectangle bound')
 vals.append([N,round(I,12),round(N*I,10)])
print(json.dumps({'counts':counts,'bare_rectangle_integrals':vals},sort_keys=True))
