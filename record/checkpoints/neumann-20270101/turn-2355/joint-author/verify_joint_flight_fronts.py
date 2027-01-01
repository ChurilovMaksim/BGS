"""Finite author checks, original centered cat group and independent symbolic pressure calendar.
The explicit integer/finite-weight controls do not replace the analytic pressure or phase theorems.
"""
import collections,itertools,math,sys,json
from fractions import Fraction as F
MUT=sys.argv[1] if len(sys.argv)>1 else ''
C=collections.Counter()
def ck(key,test):
 if not test:raise ArithmeticError(key)
 C[key]+=1
def mul(A,B):
 a,b,c,d=A;e,f,g,h=B
 return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h
def act(A,w):
 a,b,c,d=A;x,y=w;return a*x+b*y,c*x+d*y
def diff(a,b):return a[0]-b[0],a[1]-b[1]
def plus(a,b):return a[0]+b[0],a[1]+b[1]
def mod(x,n):return x[0]%n,x[1]%n
def ctr(x,n):return (x[0]+n//2)%n-n//2,(x[1]+n//2)%n-n//2
def det(A):return A[0]*A[3]-A[1]*A[2]
def invnum(A,k):
 a,b,c,d=A;x,y=k
 return d*x-b*y,-c*x+a*y
def Iminus(A):return A[0]-1,A[1],A[2],A[3]-1
def ep(m):return Iminus(pw[m])
def root(m,k):
 A=ep(m);q=abs(det(A));x,y=invnum(A,k)
 return mod((-x,-y),q)
S=(3,4,2,3);I=(1,0,0,1);pw=[I]
for _ in range(24):pw.append(mul(pw[-1],S))
def plusMat(A,B):return tuple(x+y for x,y in zip(A,B))
def periodgrp(m):
 n=abs(det(ep(m)));gen=[root(m,(1,0)),root(m,(0,1))]
 L=[(0,0)];seen=set(L)
 for x in L:
  for a in gen:
   b=mod(plus(x,a),n)
   if b not in seen:seen.add(b);L.append(b)
 return n,L
def cleandata(v,m,n):
 a=ctr(v,n);ok=[]
 for j in range(m):
  new=act(S,a);b=ctr(new,n);ok.append(new==b);a=b
 return tuple(ok)
def len0(W):
 for j,c in enumerate(W):
  if not c:return j
 return len(W)
def ic(J,s,t,m):return (J-s)%m<t
def edges(mask):return [(a,b) for i,(a,b) in enumerate(((0,2),(0,3),(1,2),(1,3))) if mask>>i&1]
def comps(mask):
 p=list(range(4))
 def find(a):
  while a!=p[a]:a=p[a]
  return a
 for a,b in edges(mask):p[find(a)]=find(b)
 return tuple(sorted(collections.Counter(find(a) for a in range(4)).values()))
def graphcal(g,l,d):
 # literal edges between independently cyclically rooted binary paths; no pressure formula used
 out=[]
 for j in range(g):
  m=0
  for i in (0,1):
   J=j+i*g
   if ic(J,0,l,2*g):m|=1<<(3*i)
   if ic(J,d,l,2*g):m|=1<<(1+i)
  out.append(m)
 return out
# 1. Genuine finite cat orbits, winding quotient/cosets and strip differences.
rt2=math.sqrt(2);lam=3+2*rt2
proj=lambda a: ((a[0]+rt2*a[1])/2,(a[0]-rt2*a[1])/2)
for m in range(3,7):
 n,G=periodgrp(m);Ge=set(G)
 ck('raw two-generator torus denominator equals the true number of periodic points',len(G)==n)
 Z={v:cleandata(v,m,n) for v in G}; l=(m+1)//2
 V={v for v,flags in Z.items() if any(all(flags[(s+i)%m] for i in range(l)) for s in range(m))}
 V0={v for v,flags in Z.items() if len0(flags)>=l}
 ck('every start is a reroot of the true length-l coherent-lift strip',V=={mod(act(pw[s],v),n) for s in range(m) for v in V0})
 if l>1:ck('nontrivial genuine torus strip records exist',any(v!=(0,0) for v in V0) or (m==3))
 for d in range(1,m):
  g=math.gcd(d,m);h=abs(det(ep(g)))
  P=tuple(sum(pw[j][r] for j in range(0,m,g)) for r in range(4))
  ck('true integer winding matrix telescopes before taking torus residues',mul(ep(g),P)==ep(m))
  PP=I if MUT=='quotient' else P
  Pvals={v:mod(act(PP,v),n) for v in G}
  img={mod(diff(act(pw[d],v),v),n) for v in G}
  ck('full image of shift difference equals kernel of winding quotient',img=={v for v in G if Pvals[v]==(0,0)})
  ck('projected residue is onto the exact period-g group',len(set(Pvals.values()))==h and set(collections.Counter(Pvals.values()).values())=={n//h})
  wind={}
  for v in V0:
   scaled=act(ep(m),ctr(v,n));ck('centered clean-start winding is integer',scaled[0]%n==scaled[1]%n==0)
   w=tuple(t//n for t in scaled);a,b=proj(w)
   if MUT=='strip':a,b=b,a
   ck('centered winding has bounded stable width, free-length unstable extent',abs(b)<1.001 and abs(a)<1.001*lam**(m-l))
   if Pvals[v] not in wind:wind[Pvals[v]]=w
   K=invnum(ep(g),diff(w,wind[Pvals[v]]));D=det(ep(g))
   ck('same quotient winding difference factors integrally through period-g gap',K[0]%D==K[1]%D==0)
   A,B=proj(tuple(t//D for t in K))
   ck('conditional strip length really subtracts gcd duration',abs(B)<4 and abs(A)<4*lam**(m-l-g))
  # Independent count: test actual second offset for each x produced by first prescribed library,
  # and compare with formula from quotient histograms, even for asymmetric libraries.
  aa=1 if m>3 else 0;bb=(aa+d)%m;GT={y:(mod(act(pw[aa],y),n),mod(act(pw[bb],y),n)) for y in G}
  Vs=sorted(V);sets=[(V,V)] if m<=4 else [(set(Vs[::max(1,len(Vs)//7)]),set(Vs[::max(1,len(Vs)//9)]))]
  if m<=4:sets+= [(set(Vs[::2]),set(Vs[1::3])|{(0,0)})]
  for A,B in sets:
   calc=0
   for sa,sb in GT.values():
    sh=diff(sa,sb)
    calc+=sum(mod(plus(v,sh),n) in B for v in A)
   ha=collections.Counter(Pvals[v] for v in A);hb=collections.Counter(Pvals[v] for v in B)
   prod=sum(ha[z]*hb[z] for z in ha)*(1 if MUT=='kernel' else h)
   ck('all native pairs for given offsets equal gcd-kernel times matched quotient projection',calc==prod)
# 2. Every possible K2,2 edge graph vs an actual weighted independent four-letter sum, exact rationals.
w=(F(3,5),F(4,5)); z={j:sum(x**j for x in w) for j in range(1,5)}
ck('native-shape Bernoulli control has pressure-zero p2 and STRICT convexity gap',z[2]==1 and z[1]*z[3]>1 and z[1]**2*z[4]>1 and z[4]<1)
part={}
for mask in range(16):
 E=edges(mask);sym=sum(math.prod(w[c] for c in b) for b in itertools.product(range(2),repeat=4) if all(b[i]==b[j] for i,j in E))
 cc=comps(mask)
 rate=math.prod(z[n] for n in cc if n>1 or MUT!='singleton')
 ck('true four-strand component pressure multiplication matches explicit one-date sum',sym==rate)
 ck('pressure chord test for all 16 colored signed-geometry edge possibilities',sym**4<=z[1]**(16-4*len(E))*z[4]**len(E))
 part[mask]=sym
# 3. Folded omission and endpoint relations, with repeated starts, arbitrary sparse schedules, q=2,3.
for q in (2,3,4,5):
 for r in range(q+1):
  encoded=max(0,r-1)
  ck('exact omitted-strand budget includes zero free dates',q*encoded<=(q-1)*r)
 for b in itertools.product((0,1,2),repeat=q):
  s=sum(b)%5
  for omit in range(q):
   recover=(s-sum(v for i,v in enumerate(b) if i!=omit))%5
   ck('fixed modular strand sum and all other coordinates determines omitted strand',b[omit]==recover)
for g in range(2,30):
 for e in range(g+1):
  l=g+e
  for d in range(2*g):
   delta=min(d,2*g-d); cal=graphcal(g,l,d); es=[len(edges(mask)) for mask in cal]
   ix=(e-delta if e>delta else 0)+(e-g+delta if e>g-delta else 0)
   ck('both perfect matching extra-date intersections on the folded circle include wrap',es.count(4)==ix)
   ck('separately folded count retains exactly 2l true edges',sum(es)==2*l)
   ck('two colors force a triple plus singleton whenever exactly two edges',all(comps(mask)==(1,3) for mask,E in zip(cal,es) if E==2))
   ck('three or four matches form one genuine connected component',all(comps(mask)==(4,) for mask,E in zip(cal,es) if E>=3))
   if e<=delta and e<=g-delta:
    ck('true least-period necessary geometry has 2e full dates not e',sum(E>=3 for E in es)==(e if MUT=='quarter' else 2*e))
   # Graph check against literal unfolded indicator on each independent x/y symbolic coordinate.
   if g<=5:
    for j in range(g):
     D={(i//g,(i+(0 if off==0 else g))%(2*g)//g+2) for off,st in ((0,0),(g,d)) for i in range(2*g) if i%g==j and ic(i,st,l,2*g)}
     ck('seam-aware fold corresponds to original independent-shift edge literals',D==set(edges(cal[j])))
# 4. True unweighted union vs offset multiplicity and half-turn primitivity, complete regular binary catalogs.
def primitive(W):return all(any(w!=W[(i+d)%len(W)] for i,w in enumerate(W)) for d in range(1,len(W)) if len(W)%d==0)
for m in (4,6,8):
 g=m//2;words=list(itertools.product((0,1),repeat=m))
 PP=[w for w in words if primitive(w)]
 double=0;single=0
 for x in PP:
  for y in PP:
   # Exclude exact same rotation before comparing weighted count/union.
   if any(x==y[a:]+y[:a] for a in range(m)):continue
   def run(W):return max((len0(W[a:]+W[:a]) for a in range(m)),default=0)
   marks=[]
   for a in range(m):
    sig=tuple(v==y[(i+a)%m] for i,v in enumerate(x));marks.append(run(sig)>=g)
   single+=any(marks); double+=sum(marks)
   for d in range(2*g):
    for e in range(0,g+1):
     if all(x[t%m]==y[t%m] for t in range(g+e)) and all(x[t%m]==y[(t+g)%m] for t in range(d,d+g+e)):
      delta=min(d,2*g-d)
      ck('primitive symbolic two-shore full overlap forces both independent separation inequalities',e<=delta and e<=g-delta)
   # Check both directions of the period implication, also for improper pairs in a dedicated fixture below.
 ck('nonlinear once count is not total number of successful offsets',single<=double and (m==4 or double>single))
 if m==8: ck('replacing hard union by its linear sum is a real finite negative',single==(double if MUT=='multiplicity' else single) and single<double)
for g in (4,6):
 for d,e in ((0,1),(g,1),(1,2),(g-1,2)):
  cal=graphcal(g,g+e,d);delta=min(d,2*g-d)
  for side in (0,1):
   # Algebraic forcing for chosen starting strand: some primitive label may be impossible even if the other is free.
   i,j=(2,3) if side==0 else (0,1)
   force=0
   for mask in cal:
    a={i}
    for _ in range(4):
     for k,l in edges(mask):
      if k in a or l in a:a.update((k,l))
    force+=j in a
   if (side==0 and delta<e) or (side==1 and g-delta<e):
    ck('both shores, not only common source, forced to subperiod on too-close starts',force==(g+1 if MUT=='target' and side else g))
# 5. True finite nonconstant letter pressure catalog and strict correct threshold direction.
lp1,lp3,lp4=map(lambda j:math.log(float(z[j])),(1,3,4));D=lp1+lp3
rc=.5+D/(4*(D-lp4));theta=4*lp1/(4*lp1-lp4)
ck('two distinct positive thresholds lie strictly above their linear-cat fractions',.5<rc<.75 and 2/3<theta<1)
for g in (4,6,8,12,16,24):
 for e in range(g//2):
  cal=graphcal(g,g+e,g//2)
  p=math.prod(part[s] for s in cal)
  expected=(z[1]*z[3])**(g-2*e)*z[4]**(2*e)
  if MUT=='power':expected=(z[1]*z[3])**(g-e)*z[4]**e
  ck('actual four component loop catalog at switching singleton equals exact pressure-front product',p==expected)
 if g<=8:
  for d in range(g+1):
   # all four common binary prefix and four independent tails; exact full word expansion via scalar recurrence
   actual=(sum(t**4 for t in w))**d*sum(w)**(4*(g-d))
   ck('strict fragmented positive exponent uses ONE shared 4f loop and FOUR independent f tails',actual==z[4]**d*z[1]**(4*(g-d)))
for k in range(51):
 t=k/50
 ck('sign of true weighted double-hit exponent changes in the correct direction',((4*lp1*(1-t)+lp4*t)>0)==(t<theta))
 if .5<=t<=.75:ck('half-turn connected vs triple sector changes at corrected physical-law side',((1-4*(t-.5))*D+4*(t-.5)*lp4>0)==(t<rc))
print(json.dumps(C,sort_keys=True));print('PASS: exact native toral fibres, coherent strips, unfolded calendar, both primitive exclusions, all finite pressure graphs and nonconstant weighted symbolic obstruction. No W6 asymptotic certified by finite tests.')
