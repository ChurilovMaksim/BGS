import random, fractions, json
from itertools import product
Q=fractions.Fraction
rng=random.Random(241)
counts={'telescopes':0,'reroot':0,'repeat':0,'adverse_retiming':0}
for M in range(10,26):
 for m in range(4,M-3):
  n=M-m
  for ell in range(1,min(m,n,4)):
   g=[Q(rng.randrange(5),4) for _ in range(M)]
   q=[1-v for v in g]
   def at(v,i): return v[i%len(v)]
   def pr(v,start,stop): 
    r=Q(1)
    for t in range(start,stop):r*=at(v,t)
    return r
   A=lambda i: (1-pr(q,i,i+ell))*(1-pr(q,i+m,i+m+ell))
   def L(i):
    return sum(at(g,i)*at(g,i+m+b-a)*pr(q,i-a,i)*pr(q,i+m-a,i+m+b-a) for a,b in product(range(ell),repeat=2))
   for i in range(M):
    f=sum(at(g,i+a)*at(g,i+m+b)*pr(q,i,i+a)*pr(q,i+m,i+m+b) for a,b in product(range(ell),repeat=2))
    if f!=A(i):raise ValueError('first entry')
    counts['telescopes']+=1
   if sum(map(A,range(M)))!=sum(map(L,range(M))):raise ValueError('reroot')
   counts['reroot']+=1
   if M%2==0:
    q=q[:M//2]
    for i in range(M):
     if pr(q,i,i+ell)*pr(q,i+m,i+m+ell)>pr(q,i,i+ell):raise ValueError('repeat')
     counts['repeat']+=1
   # Two-window lag reindex never implies source coefficient retiming.
   if ell>1:
    c=lambda t:t*t+2
    for a,b in product(range(ell),repeat=2):
     if a!=b and c(m)*c(n)!=c(m+b-a)*c(n+a-b):counts['adverse_retiming']+=1
if min(counts.values())==0:raise ValueError('coverage')
print(json.dumps(counts,sort_keys=True))
