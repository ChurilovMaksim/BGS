"""Independent integer and genuine toral controls on d224f2b7. Keep triple and scalar clocks correlated."""
import itertools,math,random,json
from fractions import Fraction as F
r=random.Random(63289)
crt=seam=0
for q,dl in ((5,2),(11,3),(24,1),(57,2),(168,1)):
 A,B,C=q,q+1,2*q+1;M=A*B*C
 for x,y in itertools.product(range(-43,44,2),range(-37,38,3)):
  sb,sc=-(x//dl),-(y//dl)
  i=A*((sb*pow(A,-1,B))%B);i+=A*B*(((sc-i)*pow(A*B,-1,C))%C)
  for k in (-2,0,3):
   u=(i+k*M)*dl; j=u+x-x%dl; v=u+y-y%dl
   assert u%(A*dl)==j%(B*dl)==v%(C*dl)==0 and j+x%dl-u==x and v+y%dl-u==y
   crt+=1
 for z in range(149):
  m=M*dl*12+111; start=r.randrange(m);lags=(r.randrange(m),r.randrange(m));ok=False;neg=False
  for x,y in itertools.product((lags[0],lags[0]-m),(lags[1],lags[1]-m)):
   i=A*((-(x//dl)*pow(A,-1,B))%B);i+=A*B*(((-(y//dl)-i)*pow(A*B,-1,C))%C)
   for k in range(12):
    u=(i+k*M)*dl;x1=u+x;y1=u+y
    if 0<=x1<m and 0<=y1<m and (u-start)%m<=4*M*dl:
     ok=True;neg|=(x<0 or y<0)
  assert ok;seam+=1
graphs=vertices=fallback=hub=0
def starcheck(n,edges):
 na=[set() for _ in range(n)]
 for a,b in edges:na[a].add(b);na[b].add(a)
 if any(len(x)<2 for x in na):return
 global graphs,vertices,fallback
 remain=set(range(n));S=[]
 while True:
  found=None
  for u in sorted(remain):
   nei=sorted(na[u]&remain)
   if len(nei)>=2:found=(u,nei[0],nei[1]);break
  if not found:break
  S.append(found);remain-=set(found)
 U=set(range(n))-remain
 if 4*len(U)<n:
  fallback+=1;children={u:[] for u in U}
  for x in remain:
   assert na[x]&U;children[min(na[x]&U)].append(x)
  S=[(u,*c) for u,c in children.items() if len(c)>=2]
 seen=set()
 for u,*l in S:
  assert len(l)>=2 and set(l)<=na[u] and not seen&{u,*l};seen.update([u,*l])
 assert 4*len(seen)>=n;graphs+=1;vertices+=len(seen)
for n in (3,4,5,6):
 E=list(itertools.combinations(range(n),2))
 for k in range(1<<len(E)):starcheck(n,[e for j,e in enumerate(E) if k>>j&1])
for k in (21,40,81,161):
 E=[(0,1)]+[(s,t) for t in range(2,k) for s in (0,1)]
 starcheck(k,E);hub+=1
assert fallback>=1
L=(3,-4,-2,3);Li=(3,4,2,3);I=(1,0,0,1)
def mm(A,B):return (A[0]*B[0]+A[1]*B[2],A[0]*B[1]+A[1]*B[3],A[2]*B[0]+A[3]*B[2],A[2]*B[1]+A[3]*B[3])
def mv(A,u):return (A[0]*u[0]+A[1]*u[1],A[2]*u[0]+A[3]*u[1])
def sub(u,v):return tuple(x-y for x,y in zip(u,v))
M={0:I}
for n in range(1,270):M[n]=mm(M[n-1],L);M[-n]=mm(M[-n+1],Li)
def root(m,v):
 a,b,c,d=M[m];a-=1;d-=1;v=mv(M[m//2],v);det=a*d-b*c
 return (F(d*v[0]-b*v[1],det)%1,F(a*v[1]-c*v[0],det)%1)
def center(w,rev):
 return tuple(-((-x+F(1,2))%1-F(1,2)) if rev else (x+F(1,2))%1-F(1,2) for x in w)
def flag(w,m,rev):
 a=b=0
 while a>-m and center(mv(M[a-1],w),rev)==mv(M[a-1],w):a-=1
 while b<m and center(mv(M[b+1],w),rev)==mv(M[b+1],w):b+=1
 assert a>-m and b<m and a<=0<=b
 return (a%m,b-a)
relays=labels=adverse=0
for m in (121,161,211):
 X=root(m,(3,-1));Y=root(m,(-1,5))
 assert all(center(mv(M[m],p),False)==center(p,False) for p in (X,Y))
 for flip in (False,True):
  for g in (-4,-3,-1,1,2,4):
   for b in (-7,-2,0,4,7):
    d=1;k=math.ceil(20/abs(g));h=k*g
    w=lambda i,z:center(sub(mv(M[i+z],Y),mv(M[i],X)),flip)
    u,v=w(0,b),w(0,b+g)
    assert u!=(0,0) and v!=(0,0) and u!=v
    for j in (0,1):
     # Different witness date for either triple, both targets centered along common short source interval.
     t=(-m//14 if j==0 else m//15); b0=b+j*g
     for z in (b0,b0+h):
      ww=w(t,z);assert mv(M[-t],ww)==w(0,z)
      assert mv(M[d],ww)==w(t+d,z)
      labels+=1
     rec=mv(M[-t],w(t,b0));assert flag(rec,m,flip)==flag(w(0,b0),m,flip)
    assert 20<=abs(h)<=40
    wrong=tuple(x+1 for x in w(2,b));bad=mv(M[-2],wrong);assert center(bad,flip)!=bad;adverse+=1
    relays+=1
print(json.dumps(dict(signed_three_calendar_CRT_tuples=crt,truncated_three_seam_tests=seam,min_degree_two_graphs=graphs,
 true_star_forests_selected_vertices=vertices,large_hub_fallbacks=fallback,nonpackable_triangle_hubs=hub,
 genuine_short_offset_triple_relay_pairs=relays,aligned_toral_propagations=labels,wrong_sheet_rejections=adverse),sort_keys=True,indent=2))
