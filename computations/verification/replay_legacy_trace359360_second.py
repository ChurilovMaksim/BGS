#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from collections import Counter,defaultdict
from itertools import product,combinations_with_replacement
# Reconstruct physical midpoint polynomial independently, then (l,k) raw Weyl parity.
def mul(f,g):
  out={}
  for (k,l),(a,b) in f.items():
    for (u,v),(c,d) in g.items():
      key=(k+u,l+v);p,q=out.get(key,(0,0));out[key]=(p+a*c-b*d,q+a*d+b*c)
  return out
def add(*ff):
  out={}
  for f in ff:
    for key,(a,b) in f.items():
      p,q=out.get(key,(0,0));out[key]=(p+a,q+b)
  return {k:z for k,z in out.items() if z!=(0,0)}
def sc(s,f):return {k:(s*a,s*b) for k,(a,b) in f.items()}
C=lambda m:{(m,0):(F(1,2),0),(-m,0):(F(1,2),0)}
one={(0,0):(1,0)}
R=mul(add(one,sc(-1,C(7))),add(one,C(1)))
Rs={(k,l):sc(-1 if k%2 else 1,{(k,l):(a,b)})[(k,l)] for (k,l),(a,b) in R.items()}
G=add(C(7),sc(F(1,10),R),sc(F(1,100),mul(R,{(1,0):(0,F(-1,2)),(-1,0):(0,F(1,2))})),sc(F(1,100),mul(Rs,{(0,1):(F(-3,10),F(-2,5)),(0,-1):(F(-3,10),F(2,5))})),sc(F(-1,10),one))
c={(l,k):(((-1 if k*l%2 else 1)*4000*a),((-1 if k*l%2 else 1)*4000*b)) for (k,l),(a,b) in G.items()}
assert len(c)==32 and all(a.denominator==b.denominator==1 for a,b in c.values())
c={v:(int(a),int(b)) for v,(a,b) in c.items()}
assert [c[(0,j)] for j in (1,8,-6,7)]==[(200,-20),(-100,10),(-100,10),(1800,0)]
SQ={1,2,4}; selected=[(0,i) for i in (1,8,-6,7)]
def rho(k):
    x=3
    for h in range(1,k):
       m=7**h
       x+=((-((x*x-2)//m)*pow(2*x,-1,7))%7)*m
    assert (x*x-2)%7**k==0
    return x
def ab(v,k):
    m=7**k;r=rho(k);a,b=v
    return (a+r*b)%m,(a-r*b)*pow(-2*r,-1,m)%m
def log(x,k):
    m=7**k; z=pow(x,6,m)-1; term=z;out=0
    for j in range(1,2*k):
      h=j;p=1
      while h%7==0:h//=7;p*=7
      assert term%p==0
      out+=(-1)**(j+1)*(term//p)*pow(h,-1,m)
      term*=z
    return out*pow(6,-1,m)%m
def phase(v,l,k):
    a,b=ab(v,k);m=7**k; dep=int(a%7==0)
    a0,b0=a//7**dep,b//7**dep
    roots=[x for x in SQ if (b0*x*(x+a)-l*a0)%7==0 and (x+a)%7 in SQ]
    assert len(roots)==1
    x=roots[0]
    for h in range(1,k):
      md=7**h
      x+=(-((b0*x*(x+a)-l*a0)//md)*pow(b0*(2*x+a),-1,7)%7)*md
    v0=(b*(x+a*pow(2,-1,m))+l*(log((x+a)%m,k)-log(x,k)))%m
    slope=log((x+a)*pow(x,-1,m)%m,k)//7
    return v0,slope%7
# direct exact primitive stationary set at ell=3, both orbit and signs.
found=[]
for v in c:
  a,b=ab(v,1)
  if a==0: continue
  for x in SQ:
    if (x+a)%7 and (b*x*(x+a)-3*a)%7==0:
      found.append((v,x,(x+a)%7))
assert set(v for v,x,y in found)==set(selected[:3]+[(0,-v[1]) for v in selected[:3]])
assert all(y in SQ for _,_,y in found)
table={l:[phase(v,l,3) for v in selected] for l in range(3,49,7)}
assert all([p%49 for p,s in q]==[10,3,17,14] and q[3][1]==5 for q in table.values())
steps=[(17,2),(45,3),(10,3),(3,1),(38,2),(24,1)]
left={l for l,i in steps}
for l,i in steps:
    p,s=table[l][i-1]
    assert s and [r for r in left if table[r][i-1][0]==p]==[l]
    left.remove(l)
# prove finite residue injection/lift via direct independent Hensel up to k=6, each relevant selector
lifts=0
for k in (4,5,6):
  B=7**(k-2); D=7*B; m=7*D
  for classes,i in [({l for l,_ in steps},4)]+[({l},i) for l,i in steps]:
    hit=set()
    for r in range(3,B,7):
      if r%49 not in classes: continue
      p,s=phase(selected[i-1],r,k)
      assert p%D not in hit and s
      hit.add(p%D)
      for u in range(6):
        q,t=phase(selected[i-1],r+u*B,k)
        assert (q-p)%m==D*(u*s%7)
        lifts+=1
# TRACE360: exact indicator parity square, unique witness mod49.
odd=[v for v,(a,b) in c.items() if (a+b)%2]
cnt=Counter((a+u,b+v,a*v-b*u) for (a,b),(u,v) in product(odd,repeat=2))
triples=[t for t,n in cnt.items() if n%2]
assert len(odd)==12 and len(triples)==108
m=49; hits=defaultdict(list)
for u,v,co in triples:
    a,b=ab((u,v),2)
    if a%7==0:continue
    for x in range(1,m):
      y=(x+a)%m
      if x%7 not in SQ or y%7 in SQ or not y%7:continue
      l=b*x*y*pow(a,-1,m)%m
      if l%7!=4:continue
      p=(b*(x+a*pow(2,-1,m))+co*pow(2,-1,m)+l*(log(y,2)-log(x,2)))%m
      if p==11:hits[l].append((u,v,co,x,b*(2*x+a)%7))
assert {l:[(u,v,co,x) for u,v,co,x,d in q] for l,q in hits.items()}=={l:[(0,10,0,x)] for l,x in zip(range(4,49,7),[39,4,18,32,46,11,25])}
assert all(q[0][-1] for q in hits.values())
# Deep C-block finite witnesses, independently generate actual phases for all mu rather than table.
agg=defaultdict(lambda:[0,0])
for (u,v),(a,b) in c.items():
    if (-u-3*v)%7 in SQ:
        agg[u*u-2*v*v][0]+=a;agg[u*u-2*v*v][1]+=b
assert len(agg)==11 and all(any(q) for q in agg.values())
m=343;r=rho(3);qmap={q:q*pow(-2*r,-1,m)%m for q in agg}; deep={q:-a*pow(2,-1,m)%m for q,a in qmap.items()}
witnesses=0
for mu in range(1,m):
    if mu%7==0:continue
    sign={q:(mu*pow(a,-1,7))%7 in SQ for q,a in qmap.items()}
    opp=[(q,p) for q,p in product(agg,repeat=2) if sign[q]!=sign[p]]
    det=[(q,p) for q,p in combinations_with_replacement(sorted(agg),2) if sign[q]==sign[p] and sum(a*b for a,b in zip(agg[q],agg[p]))]
    shallow={}
    for q,a in qmap.items():
      z=(-mu*pow(a,-1,7))%7
      for h in (1,2):
        md=7**h
        z+=(-((a*z*(7*z-1)-mu)//md)*pow(a*(14*z-1),-1,7)%7)*md
      shallow[q]=(a*(-pow(2,-1,m)+7*z)+7*mu*(log(z,3)-log((7*z-1)%m,3)))%m
    for phases in (shallow,deep):
      f=Counter((phases[q]-phases[p])%m for q,p in opp)
      g=Counter((phases[q]+phases[p])%m for q,p in det)
      assert 1 in f.values() and 1 in g.values()
      witnesses+=2
    if mu<7:
      trace={(q-p)%49 for q,p in product(agg,repeat=2) if sign[q]==sign[p]}
      quartic=Counter((q+p-u-v)%m for (q,p),(u,v) in product(det,repeat=2))
      assert quartic[115]==1 and 115%49 not in trace
# Conditional density and final limits; exact rational sums of geometric d tail.
r=F(1,7); density=(1-r)*r/2/(1-r*r)
assert density==F(1,16)
assert (1+density)/6==F(17,96)
extra=2*F(18,7**4)*F(17,96)
simple=F(36,49)+F(72,49)*r/(1-r)+extra
# sum d≥3 d r^d = r^3(3/(1-r)+r/(1-r)^2)
avg=F(8,3)-F(36,49)-F(18,49)*(12*r+28*r*r+r**3*(32*(3/(1-r)+r/(1-r)**2)-44/(1-r)))-extra
assert simple==F(18867,19208) and avg==F(58663,57624)
print(dict(lift_checks=lifts,primitive_second_order_triples=len(triples),deep_block_witnesses=witnesses,selected_rank='180*7^(k-4)',simple=str(simple),long_time=str(avg)))
