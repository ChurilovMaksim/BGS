#!/usr/bin/env python3
# Exact finite residue incidence, scalar budgets only. No native coefficients/traces sampled.
import sys
job=sys.argv[4] if len(sys.argv)>4 else 'cubic'
if job=='reg':
 
 import sys
 from collections import defaultdict
 from fractions import Fraction as F
 from math import isqrt
 from time import perf_counter
 
 p=41; P=p*p; Hmax=int(sys.argv[1]) if len(sys.argv)>1 else 100
 kind=sys.argv[2] if len(sys.argv)>2 else 'all'
 def check(x,reason):
  if not x:raise ArithmeticError(reason)
 rho=17
 for power in (p,p*p):
  rho+=power*(((2-rho*rho)//power)*pow(2*rho,-1,p)%p)
 mod=p**3
 lam=(3+2*rho)%mod
 delta=(pow(lam,5,mod)-1)%mod
 eta=((delta-delta*delta*pow(2,-1,mod))%mod)//p
 check(rho*rho%mod==2 and eta%p==2,'native order-five lift and eta')
 G={pow(lam,j,p) for j in range(5)}
 port={x:min(x*g%p for g in G) for x in range(1,p)}
 def rr(b):return {0:4,1:2,6:-1,7:-2,8:-1}.get(abs(b),0)
 M=10**6
 raw=[]
 for l in (-1,0,1):
  for b in range(-9,10):
   if l==0:
    c=2000*(abs(b)==7)+100*rr(b)-400*(b==0);d=5*(rr(b+1)-rr(b-1))
   else:
    c=-3*rr(b);d=-4*l*rr(b)
   if not (c or d):continue
   if kind=='dom' and not(l==0 and abs(b)==7):continue
   amp=(isqrt((c*c+d*d)*M*M)+4000)//4000
   up=(-l-rho*b)%P
   vp=(l-rho*b)*pow(-2*rho,-1,P)%P
   K=eta*up*vp%P
   raw.append((up,K,amp,l,b))
 check(len(raw)==(2 if kind=='dom' else 32),'raw count')
 N=41**33;T=5*41**32
 hs=[h for h in range(-Hmax,Hmax+1) if h]
 
 from math import sqrt
 A=defaultdict(lambda:defaultdict(lambda:defaultdict(int)))
 test=defaultdict(set)
 old=lambda z:50+port[z%p]
 for u,K,w,l,b in raw:
  for h in range(p):
   for y in range(p):
    r=(K*y*y+(h+K)*y)%p
    if not (2*K*y+h+K)%p:continue
    if y==0:fr,to=old(u*pow((K+h)%p,-1,p)),port[u%p]
    elif y==p-1:fr,to=port[-u%p],old(u*pow((h-K)%p,-1,p))
    else:fr,to=port[u*y%p],port[u*(y+1)%p]
    A[r,h][fr][to]+=w
    if h==0 and l==0 and b==7:test[r,fr].add(to);test[r,to].add(fr)
  # Include dominant singular support for the fixed nonlinear test, even though
  # all cubic factors currently restricted to simple branches.
  if l==0 and b==7:
   y=-pow(2,-1,p)%p
   r=K*y*(y+1)%p
   fr,to=port[u*y%p],port[u*(y+1)%p]
   test[r,fr].add(to);test[r,to].add(fr)
 A={key:{fr:tuple(sl.items()) for fr,sl in mat.items()} for key,mat in A.items()}
 W=defaultdict(F)
 for a in hs:
  for c in hs:
   if not 0<abs(a+c)<=Hmax:continue
   W[a%p,c%p]+=F(1,abs(a*c))
 cnt_any=F(0);cnt_test=F(0);cnt_entry=F(0)
 for r in range(p):
  for (a,c),w in W.items():
   b=(-a-c)%p
   a1=A.get((r,a),{});a2=A.get(((r+a)%p,b),{});a3=A.get(((r-c)%p,c),{})
   if not(a1 and a2 and a3):continue
   rows=defaultdict(lambda:defaultdict(int))
   cols=defaultdict(lambda:defaultdict(int))
   for x,a1row in a1.items():
    for u,e in a1row:
     for v,f in a2.get(u,()):
      for y,g in a3.get(v,()):
       rows[x][y]+=e*f*g;cols[y][x]+=e*f*g
   nup=lambda mat:sum(isqrt(sum(v*v for v in row.values()))+1 for row in mat.values())
   cnt_any+=w*min(nup(rows),nup(cols))
   cnt_test+=w*sum(v for x,row in rows.items() for y,v in row.items() if y in test.get((r,x),()))
   cnt_entry+=w*sum(sum(row.values()) for row in rows.values())
 C=12*F(5,p*p)*F('.316')/(4*F('3.14159')**2)/M**3
 print(kind,Hmax,'reg cub caps any/test/entry',*(float(C*x) for x in (cnt_any,cnt_test,cnt_entry)),flush=True)
 
 check(C*cnt_any<(F('.019201') if Hmax==100 else F('.025377')),'all regular actual cubic guard, any contraction')
 
elif job=='regAKK':
 
 import sys
 from collections import defaultdict
 from fractions import Fraction as F
 from math import isqrt
 from time import perf_counter
 
 p=41; P=p*p; Hmax=int(sys.argv[1]) if len(sys.argv)>1 else 100
 kind=sys.argv[2] if len(sys.argv)>2 else 'all'
 def check(x,reason):
  if not x:raise ArithmeticError(reason)
 rho=17
 for power in (p,p*p):
  rho+=power*(((2-rho*rho)//power)*pow(2*rho,-1,p)%p)
 mod=p**3
 lam=(3+2*rho)%mod
 delta=(pow(lam,5,mod)-1)%mod
 eta=((delta-delta*delta*pow(2,-1,mod))%mod)//p
 check(rho*rho%mod==2 and eta%p==2,'native order-five lift and eta')
 G={pow(lam,j,p) for j in range(5)}
 port={x:min(x*g%p for g in G) for x in range(1,p)}
 def rr(b):return {0:4,1:2,6:-1,7:-2,8:-1}.get(abs(b),0)
 M=10**6
 raw=[]
 for l in (-1,0,1):
  for b in range(-9,10):
   if l==0:
    c=2000*(abs(b)==7)+100*rr(b)-400*(b==0);d=5*(rr(b+1)-rr(b-1))
   else:
    c=-3*rr(b);d=-4*l*rr(b)
   if not (c or d):continue
   if kind=='dom' and not(l==0 and abs(b)==7):continue
   amp=(isqrt((c*c+d*d)*M*M)+4000)//4000
   up=(-l-rho*b)%P
   vp=(l-rho*b)*pow(-2*rho,-1,P)%P
   K=eta*up*vp%P
   raw.append((up,K,amp,l,b))
 check(len(raw)==(2 if kind=='dom' else 32),'raw count')
 N=41**33;T=5*41**32
 hs=[h for h in range(-Hmax,Hmax+1) if h]
 
 from math import sqrt
 A=defaultdict(lambda:defaultdict(lambda:defaultdict(int)))
 test=defaultdict(set)
 old=lambda z:50+port[z%p]
 for u,K,w,l,b in raw:
  for h in range(p):
   for y in range(p):
    r=(K*y*y+(h+K)*y)%p
    if not (2*K*y+h+K)%p:continue
    if y==0:fr,to=old(u*pow((K+h)%p,-1,p)),port[u%p]
    elif y==p-1:fr,to=port[-u%p],old(u*pow((h-K)%p,-1,p))
    else:fr,to=port[u*y%p],port[u*(y+1)%p]
    A[r,h][fr][to]+=w
    if h==0 and l==0 and b==7:test[r,fr].add(to);test[r,to].add(fr)
  # Include dominant singular support for the fixed nonlinear test, even though
  # all cubic factors currently restricted to simple branches.
  if l==0 and b==7:
   y=-pow(2,-1,p)%p
   r=K*y*(y+1)%p
   fr,to=port[u*y%p],port[u*(y+1)%p]
   test[r,fr].add(to);test[r,to].add(fr)
 A={key:{fr:tuple(sl.items()) for fr,sl in mat.items()} for key,mat in A.items()}
 
 W=defaultdict(F)
 for h in hs:W[h%p]+=F(1,h*h)
 cnt=F(0)
 def accumulate(rows,A1,A2,A3,w):
  for x,a1r in A1.items():
   for u,e in a1r:
    for v,f in A2.get(u,()):
     for y,g in A3.get(v,()):
      rows[x][y]+=w*e*f*g
 for r in range(p):
  A0=A.get((r,0),{})
  for a,w in W.items():
   D1=A.get((r,a),{});D2=A.get(((r+a)%p,(-a)%p),{});As=A.get(((r+a)%p,0),{})
   if not(D1 and D2):continue
   rows=defaultdict(lambda:defaultdict(int))
   accumulate(rows,A0,D1,D2,1)
   accumulate(rows,D1,As,D2,2)
   accumulate(rows,D1,D2,A0,1)
   cols=defaultdict(lambda:defaultdict(int))
   for x,row in rows.items():
    for y,b in row.items():cols[y][x]=b
   nup=lambda mat:sum(isqrt(sum(v*v for v in row.values()))+1 for row in mat.values())
   cnt+=w*min(nup(rows),nup(cols))
 C=F(6)*F(5,p*p)*F('.316')/(4*F('3.14159')**2)/M**3
 print(kind,Hmax,'regular arbitrary diagonal AKK cap',float(C*cnt),flush=True)
 
 check(C*cnt<(F('.0037937') if Hmax==100 else F('.0038086')),'all regular linear-AKK guard, any contraction')
 
elif job=='causticAKK':
 
 import sys
 from collections import defaultdict
 from fractions import Fraction as F
 from math import isqrt
 from time import perf_counter
 
 p=41; P=p*p; Hmax=int(sys.argv[1]) if len(sys.argv)>1 else 100
 kind=sys.argv[2] if len(sys.argv)>2 else 'all'
 def check(x,reason):
  if not x:raise ArithmeticError(reason)
 rho=17
 for power in (p,p*p):
  rho+=power*(((2-rho*rho)//power)*pow(2*rho,-1,p)%p)
 mod=p**3
 lam=(3+2*rho)%mod
 delta=(pow(lam,5,mod)-1)%mod
 eta=((delta-delta*delta*pow(2,-1,mod))%mod)//p
 check(rho*rho%mod==2 and eta%p==2,'native order-five lift and eta')
 G={pow(lam,j,p) for j in range(5)}
 port={x:min(x*g%p for g in G) for x in range(1,p)}
 def rr(b):return {0:4,1:2,6:-1,7:-2,8:-1}.get(abs(b),0)
 M=10**6
 raw=[]
 for l in (-1,0,1):
  for b in range(-9,10):
   if l==0:
    c=2000*(abs(b)==7)+100*rr(b)-400*(b==0);d=5*(rr(b+1)-rr(b-1))
   else:
    c=-3*rr(b);d=-4*l*rr(b)
   if not (c or d):continue
   if kind=='dom' and not(l==0 and abs(b)==7):continue
   amp=(isqrt((c*c+d*d)*M*M)+4000)//4000
   up=(-l-rho*b)%P
   vp=(l-rho*b)*pow(-2*rho,-1,P)%P
   K=eta*up*vp%P
   raw.append((up,K,amp,l,b))
 check(len(raw)==(2 if kind=='dom' else 32),'raw count')
 N=41**33;T=5*41**32
 hs=[h for h in range(-Hmax,Hmax+1) if h]
 roots={}
 for k in {q[1]%p for q in raw}:
  for h in range(p):
   for y in range(p):
    r=(k*y*y+(h+k)*y)%p
    if (2*k*y+h+k)%p:
     roots.setdefault((k,h),[]).append((r,y))
 rout=defaultdict(lambda:defaultdict(int))
 rin=defaultdict(lambda:defaultdict(int))
 cout=defaultdict(lambda:defaultdict(int))
 cedges=defaultdict(int)
 oldca=defaultdict(int)
 test=defaultdict(set)
 old=lambda z: 50+port[z%p]
 for u,K,w,l,b in raw:
  if l==0 and b==7:
   for y in range(p):
    r=(K*y*(y+1))%p
    if y==0:A,B=old(u*pow(K,-1,p)),port[u%p]
    elif y==p-1:A,B=port[-u%p],old(-u*pow(K,-1,p))
    else:A,B=port[u*y%p],port[u*(y+1)%p]
    test[r,A].add(B);test[r,B].add(A)
  for h in [0]+hs:
   for r,y in roots.get((K%p,h%p),[]):
    if y==0:A,B=old(u*pow((h+K)%p,-1,p)),port[u%p]
    elif y==p-1:A,B=port[-u%p],old(u*pow((h-K)%p,-1,p))
    else:A,B=port[u*y%p],port[u*(y+1)%p]
    s=(r+h)%p
    rout[r,A,h][B]+=w
    rin[s,B,h][A]+=w
   if (h+K)%p==0:oldca[h,port[u%p]]+=w
   yc=-(h+K)*pow(2*K,-1,P)%P
   r=-K*yc**2%P
   if r%p==0 or (r+h)%p==0:continue
   A=port[u*yc%p];B=port[u*(yc+1)%p]
   cout[r,A,h][B]+=w
   cedges[r,A,h,B]+=w
 check(test,'dominant support used in pure and full counts')
 mode=sys.argv[3] if len(sys.argv)>3 else 'sin'
 if mode=='any':
  test={}
  ports=sorted(set(port.values()))
  for r in range(p):
   tags=ports+([] if r else [50+c for c in ports])
   for a in tags:test[r,a]=set(tags)
 
 
 # Arbitrary phase-block contraction for AKK. A is the complete linear V0.
 rout={key:tuple(x.items()) for key,x in rout.items()}
 rin={key:tuple(x.items()) for key,x in rin.items()}
 cout={key:tuple(x.items()) for key,x in cout.items()}
 cnt=[defaultdict(int) for i in range(4)]
 def patterns(h,pos):
  if h==0:
   for v in hs:
    jumps=[0,0,0];js=[j for j in range(3) if j!=pos]
    jumps[js[0]],jumps[js[1]]=v,-v
    yield jumps,(2 if pos==1 else 1),v*v
  else:
   for zpos in range(3):
    if zpos==pos:continue
    jumps=[0,0,0];j=3-pos-zpos
    jumps[pos],jumps[j]=h,-h
    yield jumps,(2 if zpos==1 else 1),h*h
 for (z,a,h,b),w in cedges.items():
  # position 1 earliest caustic.
  s=(z+h)%P
  for (_,j,l),m,dd in patterns(h,0):
   t=(s+j)%P
   for c,x in rout.get((s%p,b,j),()):
    for d,y in rout.get((t%p,c,l),()):cnt[1][dd]+=m*w*x*y
    for d,y in cout.get((t,c,l),()):cnt[2][dd]+=m*w*x*y
   for c,x in cout.get((s,b,j),()):
    for d,y in rout.get((t%p,c,l),()):cnt[2][dd]+=m*w*x*y
    for d,y in cout.get((t,c,l),()):cnt[3][dd]+=m*w*x*y
  # position 2 earliest caustic.
  for (j,_,l),m,dd in patterns(h,1):
   for c,x in rin.get((z%p,a,j),()):
    for d,y in rout.get((s%p,b,l),()):cnt[1][dd]+=m*w*x*y
    for d,y in cout.get((s,b,l),()):cnt[2][dd]+=m*w*x*y
  # position 3 earliest caustic.
  r=(z+h)%P
  for (j,l,_),m,dd in patterns(h,2):
   ss=(r+j)%P
   for c,x in rin.get((z%p,a,l),()):
    for d,y in rin.get((ss%p,c,j),()):cnt[1][dd]+=m*w*x*y
 denoms=[sum((F(ww,k*M**3) for k,ww in b.items()),F(0)) for b in cnt[1:]]
 lo=F('6.40312');up=F('6.40313');st=F('3.4482')
 check(lo*lo<p<up*up and st**3<p,'elementary radicals')
 B3=4*p*(p-1)*sum(lo**(-j) for j in range(1,11))+lo**(-7)
 depthsum=F(1,p)+F(1,p)/st+F(1,p**2)/(1-st**-2)
 fixcoef=6*F(5,p**3)*F('.316')/(4*F('3.14159')**2)
 fullcoef=fixcoef*P
 prim=[fixcoef*x*v for x,v in zip(denoms,(up,F(p),B3))]
 # One old intermediate node, two oldca edges. Zero-mode slot is the
 # remaining primitive edge, hence h_A=h_B and there is no asymmetric h denominator.
 macro=[defaultdict(int),defaultdict(int)]
 for (h,a),w in oldca.items():
  for (hh,b),ww in oldca.items():
   if hh!=h:continue
   for c,z in rout.get((hh%p,b,0),()):macro[0][h*h]+=w*ww*z
   for c,z in cout.get((hh%P,b,0),()):macro[1][h*h]+=w*ww*z
 Msum=[sum((F(ww,k*M**3) for k,ww in bucket.items()),F(0)) for bucket in macro]
 mm=[2*fullcoef*Msum[0]/p,2*fullcoef*Msum[1]*F('4.33')*F('10.68')*depthsum]
 # Anchor at the old level, test not constrained to matched old depths.
 ad=[[defaultdict(int),defaultdict(int)],[defaultdict(int),defaultdict(int)]]
 for (h,a),w in oldca.items():
  # earliest outgoing oldca, other incoming regular; zero is middle or final.
  for j,l,f in [(0,-h,2),(-h,0,1)]:
   t=(h+j)%p
   for b,x in rout.get((h%p,a,j),()):
    for c,y in rout.get((t,b,l),()):ad[0][0][h*h]+=f*w*x*y
   for b,x in cout.get((h%P,a,j),()):
    for c,y in rout.get((t,b,l),()):ad[0][1][h*h]+=f*w*x*y
  # both anchor edges oldca: middle must be V0.
  for (hh,b),ww in oldca.items():
   if hh!=h:continue
   for c,x in rout.get((h%p,a,0),()):
    if c==b:ad[1][0][h*h]+=2*w*ww*x
   for c,x in cout.get((h%P,a,0),()):
    if c==b:ad[1][1][h*h]+=2*w*ww*x
 adS=[[sum((F(ww,k*M**3) for k,ww in bucket.items()),F(0)) for bucket in row] for row in ad]
 AC=[
  [2*fullcoef*adS[0][0]*F('2.081')/((p-1)*lo),
   2*fullcoef*adS[0][1]*F('2.081')*F('10.68')/(p*lo*(1-st**-2))],
  [fullcoef*adS[1][0]*F('4.33')/(lo-1)**2,
   fullcoef*adS[1][1]*F('4.33')*F('10.68')/(st-1)**2]]
 print(kind,Hmax,'caustic linear AKK',*(float(z) for z in prim),'old',*(float(z) for z in mm),'old anchor',[[float(z) for z in row] for row in AC],flush=True)
 print('any AKK caustic total w deep allowance',float(sum(prim)+sum(mm)+sum(map(sum,AC))+F('4e-8')),flush=True)
 
 def extra_native_guard():
  # modulus p^4 for eta mod p^3 suffices to test the deepest old caustic shift.
  cc=17;mod=p**4
  for j in range(1,4):
   pw=p**j
   cc+=pw*(((2-cc*cc)//pw)*pow(2*cc,-1,p)%p)
  la=3+2*cc
  delta=(pow(la,5,mod)-1)%mod
  EE=((delta-delta*delta*pow(2,-1,mod)+delta**3*pow(3,-1,mod))%mod)//p
  check(EE%P==eta and cc%P==rho%P,'rho eta lift consistency')
  for _,_,_,l,b in raw:
   uu=(-l-cc*b)%(p**3);vv=(l-cc*b)*pow(-2*cc,-1,p**3)%(p**3)
   check(all((EE*uu*vv+h)%(p**3)!=0 for h in hs),'actual shallow old caustic h+K')
  NN=p**33
  check(NN**9*10**6<F('316')**2*10**480 and F('1.318')**4>F('1.443')**3,'directed literal source scale and fourth moment')
  rankp=F(1,p**24)+F(1325,NN)
  rk=F('1.00001')/p**6
  check(rk**4>rankp,'exceptional old/deep rank guard')
  Hh=sum(F(1,h) for h in range(1,Hmax+1))
  bad=F(12,4)/F('3.14159')**2*(2*Hh)**2*3*F('1.318')*rk
  check(bad < (F('3e-8') if Hmax==100 else F('4e-8')),'all 3 vertex exceptional contributions')
  return bad
 deep=extra_native_guard()
 
 total=sum(prim)+sum(mm)+sum(map(sum,AC))+deep
 check(total<(F('.00006446') if Hmax==100 else F('.00006489')),'all caustic linear-AKK guard, any contraction')
 print('EXACT AKK with deep guard',Hmax,float(total))
 
elif job=='gram':
 #!/usr/bin/env python3
 # Exact scalar and abstract toy guards only. No native trace, production run, or data.
 from fractions import Fraction as F
 from math import isqrt, factorial
 def check(ok,label):
     if not ok: raise ArithmeticError(label)
 def up(x):
     x=F(x)
     b=10**100
     return F(isqrt((x.numerator*b*b)//x.denominator)+1,b)
 def ceil(x):
     x=F(x)
     return (x.numerator+x.denominator-1)//x.denominator
 p=41
 N=p**33
 T=5*p**32
 s=F(N,10**80)
 L0=3*10**30
 J0=2**80
 sig=F(66037,160000)
 a=F(1151,1000)
 pi=F(314,100)
 log2=F(694,1000)
 check(sum(log2**j/factorial(j) for j in range(10))>2,'log2')
 check(4*J0*J0<N and 2*J0<p**16,'alias-free inverse for nonzero mode')
 check(4/pi**2+4*p/(5*pi**2)*(F(16,1024)+sum(F(1,p**h) for h in range(1,17)))<F(75,100)**2,
       'regular per-pair all modes')
 check(8*(1+32*8*F(1000001,1000000))/(2*pi*pi)<F(103,10)**2,'inverse zero')
 check(4*J0/T<F(1,10**26) and F(1,10**26)**2*2*F(22,7)**2*J0<F(1,10**24),'zero inverse alias error')
 check(F(75,100)*(a*a-sig)+F(103,10)*sig<5,'zero profile')
 check(F(75,100)*(a*a-sig)<F(69,100) and (2*sig/pi)**2<F(264,1000)**2,
       'nonzero profile')
 check(F(69,100)+F(264,1000)*up(1+F(8,40))<F(98,100),'unweighted profile')
 check(F(69,100)+F(264,1000)*up(1+F(8,40)+F(8*15,1024))<1,'weighted profile')
 n0=(ceil(F(L0,J0))-1).bit_length()
 M0=n0*log2/pi
 check(M0*M0*p**16*J0<T and p**16*J0<25*T,'first prior stage applicable')
 c0=ceil(2*a*a*up(2*(2+342*M0)))
 flat=s*s*T*up(F(1,J0))*F(c0+23,2)
 d=s*s*T*up(F(1,J0))*F(2*c0+23,3)
 v=s*up(sig*T*(2*L0+1))
 vl=s*up(sig*T*(2*J0+1))
 k=s*up(sig*T/(2*J0))/pi
 bv=s*up(sig*L0*(L0+1))
 bk=s*up(sig*n0*log2/2)/pi
 bz=flat*up((4*L0)*(2*L0)*(2*L0+1))/T
 k2=flat*up(F(1,2*J0))/pi
 base=F(870573,10**9)+14*(2*(k*bv+v*bk)+bz+k*d*up(4*L0+1)+k2*(2*vl+3*flat*up(4*L0+1)))
 check(base<F(8706,10**7),'complete first stage')
 
 prefix=[2**e for e in range(80,34,-5)]+[2**30,2**25,2**20]
 def profile(M,b0,br,bi):
  return up(b0*b0+2*M*(br+bi*up(1+F(8,40)))**2)
 def vheight(x):
  j=0
  while x>=p:x//=p;j+=1
  return j
 def coeff(J):
  r=up(4/pi**2+4*p/(5*pi**2)*(F(16,J)+F(1,40)))
  return r*(a*a-sig)+F(103,10)*sig, r*(a*a-sig), F(264,1000)
 def tail_k(J,br,bi):
  tt=sum(F(2,p**(2*h)*(2*(J//p**h)+1)) for h in range(1,33))
  # |nu|<=2L always val<=32; convex midpoint integral on each progression.
  return (br+bi*up(1+8*J*tt))*up(F(1,2*J))/pi
 def stage(L,J,e,b0,br,bi):
  check(1<=J<L<=J0 and 4*L*L<N,'small J exact signed stage scope')
  n=(ceil(F(L,J))-1).bit_length()
  c0,cr,ci=coeff(J)
  alpha=s*s*T*up(F(1,J))
  v=s*up(sig*T*(2*L+1));vl=s*up(sig*T*(2*J+1));k=s*up(sig*T/(2*J))/pi
  bv=s*up(sig*L*(L+1));bk=s*up(sig*n*log2/2)/pi
  cap=max(c0,cr+ci*up(1+8*vheight(2*L)))
  bz=cap*alpha*up((4*L)*(2*L)*(2*L+1))/T
  bn=profile(L,b0+flat,br+flat,bi)
  q0,qr,qi=b0+alpha*c0,br+alpha*cr,bi+alpha*ci
  zn=profile(2*L,q0+flat,qr+flat,qi)
  nk=tail_k(J,qr+flat,qi)
  step=2*(k*bv+v*bk)+bz+k*alpha*profile(2*L,c0,cr,ci)+2*k*bn+nk*(2*vl+3*zn)
  return e+13*step,q0,qr,qi
 def direct_state(steps):
  path=prefix+steps
  S=(base*F(13,14),F(0),F(0),F(0))
  for L,J in zip(path,path[1:]): S=stage(L,J,*S)
  return S,path
 
 
 def valuation(h):
  e=0
  while h%p==0:h//=p;e+=1
  return e
 
 def down(x):
  x=F(x)
  b=10**100
  return F(isqrt((x.numerator*b*b)//x.denominator),b)
 
 def exphead(x,n=45):
  return sum(x**j/factorial(j) for j in range(n+1))
 
 def expup(x,n=24):
  check(0<=x<n+2,'positive Taylor tail')
  return exphead(x,n)+(x**(n+1)/factorial(n+1))/(1-x/(n+2))
 
 def rankcap(ell):
  return 8*sum(1+(ell-1)//p**d for d in range(33))+1
 
 for J in (100,200):
  (e,b0,br,bi),path=direct_state([32768,2000,J])
  A=flat+b0
  hs=[h for h in range(-J,J+1) if h]
  def val(a):
   t=0
   while a%p==0:t+=1;a//=p
   return t
  def mx(a):return F('257.8') if a==0 else F('.8')+8*val(a)
  hsum=sum(mx(a-b)*F(1,(a*b)**2) for a in hs for b in hs)
  bound=F('1.151')**2*s*s*T*up(hsum)/(2*F('3.14159265'))**2
  bq=F('.081166') if J==200 else F('.081166')+s*s*T*coeff(100)[0]/(2*10)
  z=s*s*T*up(F(1,J))*coeff(J)[0]/20*10+flat
  print(J,'collapsed B0 retained',float(z),'K*K block',float(bound),'Q cap',float(bq),
        'inherited term',float(24*z*bound),'Q t(1-t²)',float(12*bq*bound))
 
  check(bound<F('.045041') and (z<(F('.014605') if J==100 else F('.010070'))),'exact collapsed B0 and K-Gram')
 
else:
 
 import sys
 from collections import defaultdict
 from fractions import Fraction as F
 from math import isqrt
 from time import perf_counter
 
 p=41; P=p*p; Hmax=int(sys.argv[1]) if len(sys.argv)>1 else 100
 kind=sys.argv[2] if len(sys.argv)>2 else 'all'
 def check(x,reason):
  if not x:raise ArithmeticError(reason)
 rho=17
 for power in (p,p*p):
  rho+=power*(((2-rho*rho)//power)*pow(2*rho,-1,p)%p)
 mod=p**3
 lam=(3+2*rho)%mod
 delta=(pow(lam,5,mod)-1)%mod
 eta=((delta-delta*delta*pow(2,-1,mod))%mod)//p
 check(rho*rho%mod==2 and eta%p==2,'native order-five lift and eta')
 G={pow(lam,j,p) for j in range(5)}
 port={x:min(x*g%p for g in G) for x in range(1,p)}
 def rr(b):return {0:4,1:2,6:-1,7:-2,8:-1}.get(abs(b),0)
 M=10**6
 raw=[]
 for l in (-1,0,1):
  for b in range(-9,10):
   if l==0:
    c=2000*(abs(b)==7)+100*rr(b)-400*(b==0);d=5*(rr(b+1)-rr(b-1))
   else:
    c=-3*rr(b);d=-4*l*rr(b)
   if not (c or d):continue
   if kind=='dom' and not(l==0 and abs(b)==7):continue
   amp=(isqrt((c*c+d*d)*M*M)+4000)//4000
   up=(-l-rho*b)%P
   vp=(l-rho*b)*pow(-2*rho,-1,P)%P
   K=eta*up*vp%P
   raw.append((up,K,amp,l,b))
 check(len(raw)==(2 if kind=='dom' else 32),'raw count')
 N=41**33;T=5*41**32
 hs=[h for h in range(-Hmax,Hmax+1) if h]
 roots={}
 for k in {q[1]%p for q in raw}:
  for h in range(p):
   for y in range(p):
    r=(k*y*y+(h+k)*y)%p
    if (2*k*y+h+k)%p:
     roots.setdefault((k,h),[]).append((r,y))
 rout=defaultdict(lambda:defaultdict(int))
 rin=defaultdict(lambda:defaultdict(int))
 cout=defaultdict(lambda:defaultdict(int))
 cedges=defaultdict(int)
 oldca=defaultdict(int)
 test=defaultdict(set)
 old=lambda z: 50+port[z%p]
 for u,K,w,l,b in raw:
  if l==0 and b==7:
   for y in range(p):
    r=(K*y*(y+1))%p
    if y==0:A,B=old(u*pow(K,-1,p)),port[u%p]
    elif y==p-1:A,B=port[-u%p],old(-u*pow(K,-1,p))
    else:A,B=port[u*y%p],port[u*(y+1)%p]
    test[r,A].add(B);test[r,B].add(A)
  for h in hs:
   for r,y in roots.get((K%p,h%p),[]):
    if y==0:A,B=old(u*pow((h+K)%p,-1,p)),port[u%p]
    elif y==p-1:A,B=port[-u%p],old(u*pow((h-K)%p,-1,p))
    else:A,B=port[u*y%p],port[u*(y+1)%p]
    s=(r+h)%p
    rout[r,A,h][B]+=w
    rin[s,B,h][A]+=w
   if (h+K)%p==0:oldca[h,port[u%p]]+=w
   yc=-(h+K)*pow(2*K,-1,P)%P
   r=-K*yc**2%P
   if r%p==0 or (r+h)%p==0:continue
   A=port[u*yc%p];B=port[u*(yc+1)%p]
   cout[r,A,h][B]+=w
   cedges[r,A,h,B]+=w
 check(test,'dominant support used in pure and full counts')
 mode=sys.argv[3] if len(sys.argv)>3 else 'sin'
 if mode=='any':
  test={}
  ports=sorted(set(port.values()))
  for r in range(p):
   tags=ports+([] if r else [50+c for c in ports])
   for a in tags:test[r,a]=set(tags)
 
 if kind=='dom':check(len(cedges)<32*2*Hmax,'toy guard')
 rout={k:tuple(v.items()) for k,v in rout.items()}
 rin={k:tuple(v.items()) for k,v in rin.items()}
 cout={k:tuple(v.items()) for k,v in cout.items()}
 test={k:frozenset(v) for k,v in test.items()}
 cnt=[defaultdict(int) for _ in range(4)]
 pos=[[0]*4 for _ in range(3)]
 d0_checks=0
 for (z,a,h,b),w in cedges.items():
  # Position 1. Test root is the first phase; two later edges regular or caustic.
  allowed=test.get((z%p,a),())
  if allowed:
   s=(z+h)%P
   for j in hs:
    l=-h-j
    if not l or abs(l)>Hmax:continue
    t=(s+j)%P
    denom=abs(h*l)
    for c,x in rout.get((s%p,b,j),()):
     for d,y in rout.get((t%p,c,l),()):
      if d in allowed:cnt[1][denom]+=w*x*y;pos[0][1]+=1
     for d,y in cout.get((t,c,l),()):
      if d in allowed:cnt[2][denom]+=w*x*y;pos[0][2]+=1
    for c,x in cout.get((s,b,j),()):
     for d,y in rout.get((t%p,c,l),()):
      if d in allowed:cnt[2][denom]+=w*x*y;pos[0][2]+=1
     for d,y in cout.get((t,c,l),()):
      if d in allowed:cnt[3][denom]+=w*x*y;pos[0][3]+=1
  # Position 2. First edge regular, last either kind.
  s=(z+h)%P
  for j in hs:
   l=-j-h
   if not l or abs(l)>Hmax:continue
   t=(z-j)%P
   denom=abs(j*l)
   for c,x in rin.get((z%p,a,j),()):
    allowed=test.get((t%p,c),())
    if not allowed:continue
    for d,y in rout.get((s%p,b,l),()):
     if d in allowed:cnt[1][denom]+=w*x*y;pos[1][1]+=1
    for d,y in cout.get((s,b,l),()):
     if d in allowed:cnt[2][denom]+=w*x*y;pos[1][2]+=1
  # Position 3. Both earlier edges regular.
  r=(z+h)%P
  for j in hs:
   l=-h-j
   if not l or abs(l)>Hmax:continue
   s=(r+j)%P
   denom=abs(j*h)
   for c,x in rin.get((z%p,a,l),()):
    for d,y in rin.get((s%p,c,j),()):
     if b in test.get((r%p,d),()):
      cnt[1][denom]+=w*x*y;pos[2][1]+=1
 denoms=[sum((F(ww,k*M**3) for k,ww in d.items()),F(0)) for d in cnt[1:]]
 # Exact fold bounds: use 6.40313 < sqrt 41 < 6.40313? use both guard endpoints.
 lower=F('6.40312');upper=F('6.40313')
 check(lower*lower<p<upper*upper,'sqrt41 strict enclosure')
 B3=4*p*(p-1)*sum(lower**(-j) for j in range(1,11))+lower**(-7)
 check(B3<F(1215),'conditional primitive caustic cube bound')
 coef=12*F(5,p**3)*F('.316')/(4*F('3.14159')**2)
 error=[coef*x*y for x,y in zip(denoms,(upper,F(p),B3))]
 print(kind,Hmax,'reg groups',len(rout),'caustic groups',len(cedges),'test',len(test),flush=True)
 print('raw grouped incidences by earliest caustic position',pos,flush=True)
 print('weighted sums',*(float(x) for x in denoms),flush=True)
 print('caps',*(float(x) for x in error),'sum',float(sum(error)),flush=True)
 if kind=='dom':check(denoms[2]==0,'exact pure dominant no primitive triple caustic')
 
 oldcnt=[defaultdict(int),defaultdict(int)]
 ocases=[0,0]
 for (h,a),w in oldca.items():
  allowed=test.get((h%p,a),())
  if not allowed:continue
  for (hh,b),ww in oldca.items():
   l=h-hh
   if not l or abs(l)>Hmax:continue
   for c,z in rout.get((hh%p,b,l),()):
    if c in allowed:oldcnt[0][abs(h*l)]+=w*ww*z;ocases[0]+=1
   for c,z in cout.get((hh%P,b,l),()):
    if c in allowed:oldcnt[1][abs(h*l)]+=w*ww*z;ocases[1]+=1
 oldsum=[sum((F(ww,k*M**3) for k,ww in d.items()),F(0)) for d in oldcnt]
 st=F('3.4482')
 check(st**3<41,'strict cube-root guard')
 # ∑_a p^-a p^((a+m_max−2)/3) with m_max≤min(a,2).
 depthsum=F(1,p)+F(1,p)/st+F(1,p**2)/(1-st**-2)
 coefold=2*coef*p*p
 err_old=[coefold*oldsum[0]/p,coefold*oldsum[1]*F('4.33')*F('10.68')*depthsum]
 check(F('4.33')**3>9**2 and F('10.68')**3>B3,'macro three cube-root guards')
 print('oldca macro cases',ocases,'weighted',*(float(x) for x in oldsum),'caps',*(float(x) for x in err_old),flush=True)
 print('combined caustic cap (plus deep guard)',float(sum(error)+sum(err_old)+F('3e-8')),flush=True)
 
 if mode=='any':
  # At the old-energy anchor, the test may connect old depths itself.
  # Count "one old anchor caustic and one regular returning" both orientations,
  # and then two anchor caustics (order already counted both ways).
  acnt=[[defaultdict(int),defaultdict(int)],[defaultdict(int),defaultdict(int)]]
  ncases=[[0,0],[0,0]]
  for (h,a),w in oldca.items():
   for j in hs:
    l=-h-j
    if not l or abs(l)>Hmax:continue
    tt=(h+j)%p
    for b,x in rout.get((h%p,a,j),()):
     for c,y in rout.get((tt,b,l),()):
      acnt[0][0][abs(h*l)]+=w*x*y;ncases[0][0]+=1
    for b,x in cout.get((h%P,a,j),()):
     for c,y in rout.get((tt,b,l),()):
      acnt[0][1][abs(h*l)]+=w*x*y;ncases[0][1]+=1
   for (hh,b),ww in oldca.items():
    j=hh-h
    if not j or abs(j)>Hmax:continue
    for c,x in rout.get((h%p,a,j),()):
     if c==b:acnt[1][0][abs(h*hh)]+=w*ww*x;ncases[1][0]+=1
    for c,x in cout.get((h%P,a,j),()):
     if c==b:acnt[1][1][abs(h*hh)]+=w*ww*x;ncases[1][1]+=1
  adj_sums=[[sum((F(ww,k*M**3) for k,ww in bucket.items()),F(0)) for bucket in row] for row in acnt]
  fac=coef*P
  c9=F('2.081')
  check(c9**3>9,'L3 old one cube guard')
  # conditional depths old old = 1/(sqrt(p)-1)^2, or 1/(cuberoot(p)-1)^2 with primitive caustic.
  adj_caps=[
   [2*fac*adj_sums[0][0]*c9/((p-1)*lower),
    2*fac*adj_sums[0][1]*c9*F('10.68')/(p*lower*(1-st**-2))],
   [fac*adj_sums[1][0]*F('4.33')/(lower-1)**2,
    fac*adj_sums[1][1]*F('4.33')*F('10.68')/(st-1)**2]
  ]
  print('old-anchor cases',ncases,'sums',[[float(z) for z in l] for l in adj_sums], 'caps',[[float(z) for z in l] for l in adj_caps],flush=True)
  print('any test total',float(sum(error)+sum(err_old)+sum(map(sum,adj_caps))+F('4e-8')),flush=True)
 
 def extra_native_guard():
  # modulus p^4 for eta mod p^3 suffices to test the deepest old caustic shift.
  cc=17;mod=p**4
  for j in range(1,4):
   pw=p**j
   cc+=pw*(((2-cc*cc)//pw)*pow(2*cc,-1,p)%p)
  la=3+2*cc
  delta=(pow(la,5,mod)-1)%mod
  EE=((delta-delta*delta*pow(2,-1,mod)+delta**3*pow(3,-1,mod))%mod)//p
  check(EE%P==eta and cc%P==rho%P,'rho eta lift consistency')
  for _,_,_,l,b in raw:
   uu=(-l-cc*b)%(p**3);vv=(l-cc*b)*pow(-2*cc,-1,p**3)%(p**3)
   check(all((EE*uu*vv+h)%(p**3)!=0 for h in hs),'actual shallow old caustic h+K')
  NN=p**33
  check(NN**9*10**6<F('316')**2*10**480 and F('1.318')**4>F('1.443')**3,'directed literal source scale and fourth moment')
  rankp=F(1,p**24)+F(1325,NN)
  rk=F('1.00001')/p**6
  check(rk**4>rankp,'exceptional old/deep rank guard')
  Hh=sum(F(1,h) for h in range(1,Hmax+1))
  bad=F(12,4)/F('3.14159')**2*(2*Hh)**2*3*F('1.318')*rk
  check(bad < (F('3e-8') if Hmax==100 else F('4e-8')),'all 3 vertex exceptional contributions')
  return bad
 deep=extra_native_guard()
 
 if mode=='any':
  total=sum(error)+sum(err_old)+sum(map(sum,adj_caps))+deep
  cap=F('.000304') if Hmax==100 else F('.000402')
  check(total<cap,'arbitrary contraction caustic total guard')
  print('EXACT arbitrary contraction with deep guard',Hmax,float(total), 'strictly below',str(cap))
 else:
  total=sum(error)+sum(err_old)+deep
  cap=F('.000020') if Hmax==100 else F('.00002730')
  check(total<cap,'sin(12 Bdom) caustic total guard')
  print('EXACT fixed sin with deep guard',Hmax,float(total), 'strictly below',str(cap))
 
