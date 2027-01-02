import json,math,random
import mpmath as mp
mp.mp.dps=70
counts={'support_constraints':0,'mixed_exact':0,'reflection':0,'central_clock':0}
def require(c):
 if not c:raise RuntimeError('failed')
for d in [31,41,61,81,101]:
 for h in range(3,min(12,d//4),2):
  for p in [2,4,6]:
   if p>=h:continue
   require((d+h-p-2)%2==0)
   tL=(3*d+h-p-2)//2;s=round(h*tL/(d-h));t=tL+s
   require(0<s<t and abs(s-h*t/d)<.6);counts['central_clock']+=1
   A0=(d-h-p-2)//2
   # Structural enumeration of nonzero inverse L indices.
   got=[];expect=[]
   for ell in range(h+1):
    A=tL-d-ell
    for ll in range(h+1):
     AA=tL-d-ll
     for B in range(h+1):
      for BB in range(h+1):
       if B>s or BB>s:continue
       nu=A+AA+B+BB;u=B+BB
       mixed=(nu<d and p*nu+u>p*d+h)
       target=(ell==ll==h and B+BB==h+p+1)
       require(mixed==target);counts['support_constraints']+=1
       if mixed:got.append((A,AA,B,BB,ell,ll))
   require(len(got)>0)
   # Use high precision q-binomial magnitudes to verify explicit mixed aggregate.
   def ej(j):
    if j<0 or j>h:return mp.mpf(0)
    return mp.fprod(mp.sin(mp.pi*(h-j+v)/d)/mp.sin(mp.pi*v/d) for v in range(1,j+1))
   def hj(j):
    if j<0:return mp.mpf(0)
    return mp.fprod(mp.sin(mp.pi*(j+v)/d)/mp.sin(mp.pi*v/d) for v in range(1,h))
   mixed=mp.mpf(0)
   for A,AA,B,BB,ell,ll in got:
    i=p*(A+B)+B;j=p*(AA+BB)+BB
    # Phase convention centered consecutive roots: all products real up to common cancels.
    term=i*j*hj(A)*hj(AA)*ej(ell)*ej(ll)*ej(B)*ej(BB)*hj(s-B)*hj(s-BB)*((-1)**(ell+ll+B+BB))
    mixed += term
   expected=hj(A0)**2*mp.fsum((p*(A0+B)+B)*(p*(A0+BB)+BB)*ej(B)*ej(BB)*hj(s-B)*hj(s-BB)*((-1)**(B+BB)) for B in range(h+1) for BB in range(h+1) if B+BB==h+p+1)
   require(abs(mixed-expected)<=mp.mpf('1e-60')*abs(expected) and mixed*(-1)**(h+p+1)>0);counts['mixed_exact']+=1
rng=random.Random(44)
for _ in range(1000):
 N=101;r=17;m=200;k=40
 i=rng.randrange(r+1);j=rng.randrange(r+1);a=rng.randrange(i,N-r+i+1);b=rng.randrange(j,N-r+j+1)
 mp_=m+N-a-b;kp=k+r-i-j;ap=N-b;bp=N-a;ip=r-j;jp=r-i
 require(mp_-ap==m-a and mp_-bp==m-b and kp-ip==k-i and kp-jp==k-j)
 require((a+b-N)==-(ap+bp-N) and (i+j-r)==-(ip+jp-r));counts['reflection']+=1
print(json.dumps(counts,sort_keys=True))
