import mpmath as mp,itertools,random
mp.mp.dps=140
lam=3+2*mp.sqrt(2); L=mp.matrix([[3,-4],[-2,3]]); Li=mp.matrix([[3,4],[2,3]]); T=L.T; R=mp.matrix([[1,0],[0,-1]]); Pu=(L-(1/lam)*mp.eye(2))/(lam-1/lam); e=mp.matrix([1,0]); k=mp.matrix([7,0]); delta=mp.mpf('.0001'); eta=1/(64*lam);D=4;q=mp.mpf('.3');t=mp.mpf('.8'); rng=random.Random(3126);m=5
Aset=[mp.eye(2),R,L**8,Li**8*R,mp.matrix([[2,6],[1,3]]),mp.matrix([[0,1],[0,0]])]
for _ in range(4):Aset.append(mp.matrix([[rng.randint(-10**6,10**6),rng.randint(-10**6,10**6)],[rng.randint(-10**6,10**6),rng.randint(-10**6,10**6)]]))
def dot(x,y):return (x.T*y)[0]
def split(A):
 a,b,c,d=A[0,0],A[0,1],A[1,0],A[1,1];u=(a+d)/2;s=(a-d)/2;v=(b+2*c)/4;w=(2*c-b)/4;C=mp.matrix([[u,2*v],[v,u]]);D0=mp.matrix([[s,2*w],[w,s]]);assert A==C+D0*R;return C.T*k,R*D0.T*k
def orientations(aa,bb):return [('F' if bb==0 or (aa!=0 and abs(bb/aa)*lam**(-2*D*h)<=eta) else ('R' if aa==0 or abs(aa/bb)*lam**(2*D*h)<=eta else 'X')) for h in range(m)]
def distance(x):return abs(x-mp.nint(x))
params=[]
for A in Aset:
 ab=tuple(dot(x,Pu*e) for x in split(A));v=[A.T*(T**(D*h))*k for h in range(m)];assert all(x==mp.nint(x) for u in v for x in u);sc=[dot(u,Pu*e) for u in v];orient=orientations(*ab);params.append((ab,v,sc,orient))
counts={'pairs':0,'opposite':0,'words':0,'active':0,'zero':0};worst=mp.mpf('0');worst_cross=mp.mpf('0')
for P,Q in itertools.combinations(params,2):
 runs=[];start=0
 while start<m:
  sig=tuple(v[3][start] for v in (P,Q));end=start+1
  while end<m and tuple(v[3][end] for v in (P,Q))==sig:end+=1
  if 'X' not in sig:runs.append((end-start,start,end,sig))
  start=end
 if not runs:continue
 M,l,h,sig=max(runs);hs=list(range(l,h));counts['pairs']+=1;counts['opposite']+=sig[0]!=sig[1];sums=[mp.mpf(0),mp.mpf(0)];cross=mp.mpf(0);decoder=[]
 for idx,(ab,v,sc,_) in enumerate((P,Q)):
  fw=sig[idx]=='F';a=ab[0] if fw else ab[1];j0=int(mp.ceil(mp.log(8*delta/abs(a))/mp.log(lam)));theta=a*lam**j0;assert 8*delta<=abs(theta)<8*lam*delta
  dat=[]
  for i in hs:
   ti=j0-D*i if fw else j0+D*i;known=[theta*lam**(D*(hh-i) if fw else -D*(hh-i)) if (hh>i if fw else hh<i) else 0 for hh in hs];full=[sc[hh]*lam**ti for hh in hs];dat.append((theta,known,full))
  decoder.append((v,dat))
 for word in itertools.product([-1,0,1],repeat=M):
  weight=(t/2)**sum(x!=0 for x in word);acts=[]
  for idx,(v,dat) in enumerate(decoder):
   K=[sum(word[ii]*v[hh][a]for ii,hh in enumerate(hs))for a in range(2)];counts['zero']+=all(x==0 for x in K);ac=0
   for ii,(theta,known,full) in enumerate(dat):
    z=sum(a*b for a,b in zip(word,known));poss=[d for d in (-1,0,1) if distance(z+d*theta)<2*delta];assert len(poss)<=1
    if word[ii] not in poss:assert distance(sum(a*b for a,b in zip(word,full)))>=delta-mp.mpf('1e-100');ac+=1;counts['active']+=1
   acts.append(ac);sums[idx]+=weight*q**(2*ac)
  cross+=weight*q**sum(acts);counts['words']+=1
 bound=(1+q*q*t)**M;assert max(sums)<=bound+mp.mpf('1e-100') and cross<=bound+mp.mpf('1e-100');worst=max(worst,max(sums)/bound);worst_cross=max(worst_cross,cross/bound)
print(counts,'max_one_squared_ratio',mp.nstr(worst,17),'max_cross_ratio',mp.nstr(worst_cross,17),'scope finite high-precision integer-block decoder, not actual Gibbs law')
