#!/usr/bin/env python3
"""Native physical finite controls for df6a0b43, dae6640e and ab875f04; not asymptotic evidence."""
if not __debug__:
 raise RuntimeError("Run ordinary Python; all optimized modes are refused.")
import itertools,math,random,json,hashlib
from collections import Counter,defaultdict
from fractions import Fraction as F
import mpmath as mp
import numpy as np
rng=random.Random(22278003)
def chk(x,msg):
 if not x: raise RuntimeError(str(msg))
def actual(n,t):
 z=lambda k:mp.exp(2j*mp.pi*(int(k)%n)/n)
 C=defaultdict(lambda:mp.mpf('0'))
 R={0:1,7:-mp.mpf('.5'),-7:-mp.mpf('.5')}
 row=defaultdict(lambda:mp.mpf('0'))
 for k,ck in R.items():
  for j,cc in [(0,1),(-1,mp.mpf('.5')),(1,mp.mpf('.5'))]:row[k+j]+=ck*cc
 C[7,0]+=mp.mpf('.5');C[-7,0]+=mp.mpf('.5');C[0,0]-=mp.mpf('.1')
 for k,v in row.items():
  C[k,0]+=v/10;C[k+1,0]+=v/(200j);C[k-1,0]-=v/(200j)
  C[k,1]+=v*(-3-4j)/(5*200);C[k,-1]+=v*(-3+4j)/(5*200)
 A=mp.matrix(n);M=mp.matrix(n);ih=pow(2,-1,n);i8=pow(8,-1,n)
 for (k,l),v in C.items():
  for u in range(n):A[u,(u+l)%n]+=v*z(k*(u+ih*l))
 for u in range(n):
  for v in range(n):M[u,v]=z(-i8*(3*u*u-2*u*v+3*v*v))/mp.sqrt(n)
 chk(mp.norm(A-A.H)<mp.mpf('2e-103'),'unitary Hamiltonian')
 U=mp.expm(1j*n*t*A)*M;chk(mp.norm(U.H*U-mp.eye(n))<mp.mpf('3e-103'),'true unitary')
 return U,M,z
def native(n,t,do_high=True):
 U,M,z=actual(n,t);dval=mp.norm(U-M);asnp=np.array(U.tolist(),dtype=complex)
 pc=0;worst=mp.mpf('0');ward=0
 if do_high:
  for a in range(n):
   b=(a+4)%n;C=[U[u,b]-z(u-3*a-6)*U[u,a] for u in range(n)];R=[U[b,v]-z(v-3*a-6)*U[a,v] for v in range(n)]
   chk(mp.sqrt(sum(abs(x)**2 for x in C))<100*t,'true col fourth shift');chk(mp.sqrt(sum(abs(x)**2 for x in R))<700*t,'true row fourth shift')
   K=[U[u,a]*mp.conj(U[u,b])*U[a,v]*mp.conj(U[b,v]) for u in range(n) for v in range(n)]
   q=[abs(U[u,a]*U[a,v])**2 for u in range(n) for v in range(n)]
   diff=sum(abs(k-z(6*a+12-u-v)*q[u*n+v]) for u in range(n) for v in range(n) for k in [K[u*n+v]])
   chk(diff<800*t,'nonasymptotic l1 geometric phase');worst=max(worst,diff/t)
   bins=[sum(K[u*n+v] for u in range(n) for v in range(n) if 8*((u+v)%n)//n==j) for j in range(8)]
   chk(2*sum(abs(x)**2 for x in bins)>mp.mpf('.125'),'geometric lower in tested fixture');pc+=n*n
  for _ in range(184):
   x0,x1,d0,d,d1=[rng.randrange(n) for j in range(5)];R=(6*d-d0-d1)%n;h=(min(R,n-R)+35)//36
   H=sum(U[x0,u]*U[u,x1]*mp.conj(U[(x0+d0)%n,(u+d)%n]*U[(u+d)%n,(x1+d1)%n]) for u in range(n))
   alpha=4*mp.mpf(79)*n*t/50
   tail=mp.exp(alpha) if h==0 else mp.expm1(alpha) if h==1 else sum(alpha**j/mp.factorial(j) for j in range(h,200))
   chk(abs(H)<=tail/n+mp.mpf('1e-103'),'fixed-outside genuine Ward tail');ward+=1
 return asnp,{'literal_or_stress_tau':str(t),'distance_to_bare':mp.nstr(dval,12),'physical_four_shift_K_entries':pc,'max_l1_ratio_over_tau':mp.nstr(worst,6),'fixed_outside_H_tests':ward}
def weyl_edge(x,y,k,l,n):
 return (k*(x+l*pow(2,-1,n))-pow(8,-1,n)*(3*(x+l)**2-2*(x+l)*y+3*y*y))%n
def exact_ward():
 count=guard=0
 for n in [5,7,9,15,21,41,81,123,251]:
  for _ in range(375):
   x0,u,x1,d0,d,d1,v=[rng.randrange(n) for j in range(7)];H=[(rng.randrange(-7,8),rng.randrange(-1,2)) for j in range(4)]
   def val(z):
    return weyl_edge(x0,z,*H[0],n)+weyl_edge(z,x1,*H[1],n)-weyl_edge(x0+d0,z+d,*H[2],n)-weyl_edge(z+d,x1+d1,*H[3],n)
   r=6*d-d0-d1;extra=H[0][1]+4*H[1][0]-3*H[1][1]-H[2][1]-4*H[3][0]+3*H[3][1]
   chk((val(u+4*v)-val(u)-v*(r+extra))%n==0,'actual four translated bare edges')
   if (r+extra)%n:
    g=math.gcd(r+extra,n);hist=Counter((val(z)-val(0))%n for z in range(n));chk(len(hist)==n//g and set(hist.values())=={g},'cyclotomic exact zero');guard+=1
   count+=1
 return count,guard
def shift(x,s):return tuple(x[(i+s)%len(x)] for i in range(len(x)))
def Fword(x,n):return tuple((6*z-x[i-1]-x[(i+1)%len(x)])%n for i,z in enumerate(x))
def path(U,x):return math.prod(U[v,x[(i+1)%len(x)]] for i,v in enumerate(x))
def off(x,y,n):return tuple((b-a)%n for a,b in zip(x,y))
def checkleaves(U,m):
 n=len(U);X=list(itertools.product(range(n),repeat=m));records={};words={x:path(U,x) for x in X};rot=0
 for x in X:
  for s in range(1,m):
   y=shift(x,s);d=off(x,y,n);r=Fword(d,n);v=[min(z,n-z) for z in r]
   if not max(v) or any(shift(r,s)==r for s in range(1,m)):continue
   i=v.index(max(v));key=(d,i,x[:i]+x[i+1:]);records.setdefault(key,[]).append((s,x,y))
 for (d,i,out),temps in records.items():
  def fill(v):return out[:i]+(v,)+out[i:]
  x0=fill(0);kn=0;total=0j;s,xh,yh=temps[0];resbad=0;W=0j
  for u in range(n):
   x=fill(u);y=tuple((a+b)%n for a,b in zip(x,d));total+=words[x]*np.conj(words[y]);isc=any(shift(x,s)==y for s in range(1,m))
   if isc:kn+=1;rot+=1
   else:
    chk(sum(a!=b for a,b in zip(y,shift(x,s)))==2,'genuine exactly two mismatches')
    chk(u!=xh[i] and y[i]==(yh[i]+u-xh[i])%n,'one common edit')
   C=1+0j
   for j in range(m):
    if j not in [(i-1)%m,i]:C*=U[x[j],x[(j+1)%m]]*np.conjugate(U[y[j],y[(j+1)%m]])
   if u==0:W=C
   chk(abs(W-C)<3e-13,'outside product constant')
  xn=fill(0);yn=tuple((a+b)%n for a,b in zip(xn,d));l=(i-1)%m;t=(i+1)%m
  H=sum(U[xn[l],u]*U[u,xn[t]]*np.conj(U[yn[l],(u+d[i])%n]*U[(u+d[i])%n,yn[t]]) for u in range(n))
  chk(abs(total-W*H)<4e-13 and kn==len(temps),'leaf split and no rotation duplicates')
 chk(len(records)>0 and rot>=len(records),'nonempty retained leaves')
 return len(records),rot
def bare_badge(U,g):
 n=len(U);P=abs(U)**2;Pg=np.linalg.matrix_power(P,g);eps=n*np.max(abs(Pg-1/n))+1e-14
 eq=ne=absres=0.;f=0
 for a in range(n-4):
  b=a+4
  for c,e in [(a,b),(b,a)]:
   z=U[:,c]*np.conj(U[:,e]);rhs=Pg@z;chk(max(abs(rhs))<=eps/n+3e-14,'free inlet orthogonality')
   for v,p in itertools.product(range(n),repeat=2):
    rest=abs(U[c,v]*U[e,v])**2*np.conj(z[p])*Pg[v,p]
    E=rest*Pg[v,p]*z[p];D=rest*sum(Pg[v,u]*z[u] for u in range(n) if u!=p)
    chk(abs(E+D-rest*rhs[v])<5e-14 and abs(E.imag)<2e-14,'fixed reporter: equal and broken inlet')
    absres+=abs(E+D);eq+=E.real;ne+=D.real;f+=1
 chk(eq>0 and abs(eq+ne)<=absres+1e-12,'positive badge and total residual')
 return {'fixed_true_inlet_records':f,'equal':eq,'unequal':ne,'absolute_leaf_residual':absres}
def assigned(U):
 n=len(U);P=abs(U)**2;comp=[(0,4),(8,12)] if n>=13 else [(0,4),(1,5)]
 if n<7:return 0
 factors={};W=[]
 for a,b in comp:
  q=0
  for t,(c,e) in enumerate([(a,b),(b,a)]):
   K=(U[:,c]*np.conj(U[:,e]))[:,None]*(U[c,:]*np.conj(U[e,:]))[None,:]
   bins=(8*((np.arange(n)[:,None]+np.arange(n)[None,:])%n))//n
   for s in range(8):
    R=K*(bins==s);factors[a,t,s]=R;q+=abs(R.sum())**2/n**2
  W.append(q)
 chk(min(W)>1/(8*n**2),'actual assigned label lower')
 tests=0
 for g in [1,2,4,8]:
  link=np.linalg.matrix_power(P,g);eps=n*np.max(abs(link-1/n));S=0j;S0=0j;J=np.ones((n,n))/n
  for t,t2,s,s2 in itertools.product(range(2),range(2),range(8),range(8)):
   L=factors[comp[0][0],t,s];R=factors[comp[1][0],t2,s2];f=[L,R,L.conj(),R.conj()]
   S+=np.trace(f[0]@link@f[1]@link@f[2]@link@f[3]@link)
   S0+=np.trace(f[0]@J@f[1]@J@f[2]@J@f[3]@J)
  Z=W[0]*W[1];chk(abs(S0-Z)<2e-14,'crossed exact flat contraction')
  chk(abs(S-S0)<=Z*math.expm1(4*math.log1p(256*eps))+3e-14,'touched-factor relative expansion');tests+=256
 return tests
def matchings(ids):
 if not ids:yield ();return
 a=ids[0]
 for q in matchings(ids[1:]):yield q
 for j,b in enumerate(ids[1:]):
  for q in matchings(ids[1:j+1]+ids[j+2:]):yield ((a,b),)+q
def structure():
 x=0;m=131;n=41;sites=[12+4*j for j in range(6)];out=set();E=[(0,4),(8,12),(16,20),(24,28)]
 for mt in matchings(tuple(range(6))):
  for edges in itertools.permutations(E,len(mt)):
   for dirs in itertools.product(range(2),repeat=len(mt)):
    a=[33]*m;b=a.copy();a[1],b[1]=0,4;a[5],b[5]=4,0
    for (i,j),(c,e),v in zip(mt,edges,dirs):
     if v:c,e=e,c
     a[sites[i]],b[sites[i]],a[sites[j]],b[sites[j]]=c,e,e,c
    key=tuple(zip(a,b));chk(key not in out,'matching determined by labels');out.add(key);d=tuple(j-i for i,j in zip(a,b));r=tuple(6*z-d[i-1]-d[(i+1)%m] for i,z in enumerate(d))
    chk(set(r)<={0,-24,24,-4,4} and sum(r)==0 and Counter(a)==Counter(b),'integer central force, occupancy')
    chk(all(shift(r,q)!=r for q in [1]),'prime clock no smaller nonzero period')
    for s in [1,4,17]:
     aa=a.copy();bb=b.copy();aa[1]=(aa[1]+s)%n;bb[1]=(bb[1]+s)%n
     chk(Counter(aa)!=Counter(bb) and off(aa,bb,n)==off(a,b,n),'single center destroys histogram only')
    x+=1
 for m in [25,32,36,45,77]:
  for n in [9,15,21,41]:
   for _ in range(90):
    d=[0]*m;i,j=sorted(rng.sample(range(1,max(4,m//3)),2))
    if j-i<3:continue
    d[i]=4;d[j]=-4;r=Fword(d,n)
    chk(all(shift(r,k)!=r for k in range(1,m)),'composite time/modulus primitive fixture')
 bad=(('b','a'),('b','a'),('a','b'),('a','b'))
 chk(bad[0]==bad[1] and bad[2]==bad[3],'without distinct edge assignment two matchings can coincide')
 return x
def go():
 mp.mp.dps=112;tab={};btab={};l=0;C=0
 for n in [3,7,17]:
  for tau in ['1e-80','.017']:
   U,g=native(n,mp.mpf(tau));tab[str((n,tau))]=g
   if n==3:l+=sum(checkleaves(U,5))
   if n>3:btab[str((n,tau))]=bare_badge(U,3);C+=assigned(U)
 return {'result':'PASS','bare_translated_frequency_and_exact_cyclotomic_kills':exact_ward(),'actual_microscopic_map':tab,'direct_rotation_record_and_rotation_count_sum':l,'true_badge_broken_inlet_tests':btab,'crossed_two_pair_colored_transfer_configurations':C,'distinct_exact_matching_words':structure(),'negative_controls':'injection prevents duplicate matchings; center edit is required to break equal occupation; actual central-inlet proof uses column orthogonality, not high-residue Ward','constant_bin_bad_cost':str(50*F(8,6000)*7),'scope':'Small odd literal U and declared stress; finite identities and counterexamples only, not proofs of native asymptotic, full pin or Sine2.'}
if __name__=='__main__':print(json.dumps(go(),sort_keys=True,indent=2))
