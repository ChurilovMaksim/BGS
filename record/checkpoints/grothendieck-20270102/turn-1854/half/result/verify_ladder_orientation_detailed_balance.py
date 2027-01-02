import itertools as it, math, random, json, cmath
from pathlib import Path
r=random.Random(2432)
counts={'parity_and_durations':0,'unrooted_exact':0,'rooted_bound':0,'arc_counts':0,'relative_error':0}
for k in range(2,10):
  js=list(range(k)); states=[frozenset(j for j in js if mask>>j&1) for mask in range(2**k)]; even=[S for S in states if len(S)%2==0]
  for j in js:
    arc_count=[0]*k
    for i,l in it.permutations(js,2):
      I=[]; q=i
      while q!=l:I.append(q); q=(q+1)%k
      if j not in I:I=[z for z in js if z not in I]
      arc_count[len(I)]+=1
    assert arc_count==[0]+[2*i for i in range(1,k)]
    counts['arc_counts']+=1
  for trial in range(12):
    lens=[(r.randint(1,20),r.randint(1,20)) for j in js]; M=sum(sum(t) for t in lens); ds=[x-y for x,y in lens]; D=max(map(abs,ds))
    rs=[(1+r.uniform(-.25,.25))*cmath.exp(1j*r.uniform(-math.pi,math.pi)) for j in js]; P=complex(.7,-.3)
    rho=max(abs(1-abs(z)**2)/(1+abs(z)**2) for z in rs)
    Bs={S:P*math.prod(rs[j] for j in S) for S in states}; AB={}
    for S in even:
      b=0; a=0; d=0
      for i in js:
        a+=lens[i][b]; d+=ds[i]*(-1)**b; b^=(i in S)
      assert b==0 and 4*a*(M-a)==M*M-d*d
      AB[S]=a*(M-a); counts['parity_and_durations']+=1
    eps=1e-4; actual={S:z*(1+eps*cmath.exp(1j*r.uniform(-math.pi,math.pi))) for S,z in Bs.items()}
    for j in js:
      W=abs(P)**2*abs(rs[j])*math.prod(1+abs(rs[i])**2 for i in js if i!=j)
      U=sum(Bs[S]*Bs[S^{j}].conjugate() for S in even)
      ex=-abs(P)**2*rs[j].imag*math.prod(1-abs(rs[i])**2 for i in js if i!=j)
      assert abs(U.imag-ex)<1e-10*max(1,W)
      assert abs(sum(abs(Bs[S]*Bs[S^{j}].conjugate()) for S in even)-W)<1e-10*max(1,W)
      counts['unrooted_exact']+=1
      V=sum(M*AB[S]*Bs[S]*Bs[S^{j}].conjugate() for S in even)
      bd=M*W*(M*M/4*rho**(k-1)+D*D/(2*(1-rho)**2))
      assert abs(V.imag)<=bd+1e-10*max(1,bd)
      counts['rooted_bound']+=1
      V2=sum(M*AB[S]*actual[S]*actual[S^{j}].conjugate() for S in even)
      assert abs(V2-V)<=(2*eps+eps*eps)*M**3/4*W+1e-10*max(1,abs(V))
      counts['relative_error']+=1
out=dict(status='PASS',checks=counts,total=sum(counts.values()))
Path(__file__).with_name('ladder_orientation_detailed_balance_finite.json').write_text(json.dumps(out,indent=2)+'\n');print(out)
