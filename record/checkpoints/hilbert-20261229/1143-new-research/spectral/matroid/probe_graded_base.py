import sys,importlib.util,pathlib,os,json
p=pathlib.Path(sys.argv[1]); spec=importlib.util.spec_from_file_location('up',p);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);m.PREC=38
R=m.P;diag,du,edge2,edge2u,res=m.local_data();B=[]
for d,lam in enumerate(res[:21]):
 if d<20:
  s,delta,roots=m.pair_factor(lam,diag,edge2,res)
 else:
  s=0;g,_=m.g0_g1(lam,res);z=[lam]+[0]*(m.PREC-1)
  for k in range(1,m.PREC):
   c,_,_=m.chi_jet(z,diag,du,edge2,edge2u,k+1,False);z[k]=(-c[k]*pow(g,-1,R))%R
  roots=[z]
 for r in roots:
  B.append((s,r[:m.PREC-s]))
def rr(A):
 A=[list(row) for row in A];pivs=[];j=0
 for c in range(len(A[0])):
  h=next((k for k in range(j,len(A)) if A[k][c]%R),None)
  if h is None:continue
  A[j],A[h]=A[h],A[j];v=pow(A[j][c]%R,-1,R);A[j]=[x*v%R for x in A[j]]
  for k in range(len(A)):
   if k!=j and A[k][c]:
    v=A[k][c];A[k]=[(x-v*y)%R for x,y in zip(A[k],A[j])]
  j+=1;pivs.append(c)
  if j==len(A):break
 return pivs
for w in (5,10,15,20,25,30,31):
 V=[[v for x,y in zip(row[:w],B[-1][1][:w]) for v in (x%R-y%R,x//R-y//R)] for _,row in B[:-1]];r=rr(V);print(w,len(r),r,flush=True)
print(json.dumps(B))
