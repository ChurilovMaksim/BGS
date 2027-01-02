from itertools import permutations
for q in range(2,5):
 n=2*q;count=0;bad=0;selfpairs=0
 for p in permutations(range(n)):
  if any(p[i]==i for i in range(n)):continue
  count+=1
  if all(p[i]//2==i//2 for i in range(n)):
   selfpairs+=1
   assert all(p[i]==i^1 for i in range(n));continue
  # At least one non-reference label with one outgoing and one incoming cross.
  good=False
  for j in range(1,q):
   out=sum(i//2==j and p[i]//2!=j for i in range(n))
   inc=sum(i//2!=j and p[i]//2==j for i in range(n))
   assert out==inc
   if out:good=True
  if not good:bad+=1
 assert selfpairs==1 and bad==0
 print(dict(q=q,derangements=count,self_pair=selfpairs,nonreference_cross_failures=bad))
