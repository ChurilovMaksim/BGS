import random,cmath,json
rng=random.Random(5996)
counts={'kernel_transport':0,'half_density_involution':0,'positive_frame_adverse':0}
for rep in range(200):
 n=6;T=[i^1 for i in range(n)]
 mu=[rng.uniform(.5,2) for _ in range(n)]
 r=[]
 for i in range(0,n,2):
  x=(mu[i+1]/mu[i])**.5*cmath.exp(1j*rng.uniform(.2,2))
  r.extend([x,1/x])
 b=[[rng.uniform(.1,2) for _ in range(n)] for j in range(3)]
 P=[[sum(v[i]*v[j] for v in b) for j in range(n)] for i in range(n)]
 R=[[r[i] if j==T[i] else 0 for j in range(n)] for i in range(n)]
 K=[[P[i][j]*mu[j] for j in range(n)] for i in range(n)]
 def mm(A,B):return [[sum(A[i][s]*B[s][j] for s in range(n)) for j in range(n)] for i in range(n)]
 R2=mm(R,R)
 if max(abs(R2[i][j]-(i==j)) for i in range(n) for j in range(n))>1e-12:raise ValueError('involution')
 if max(abs(mu[i]*R[i][j]-mu[j]*R[j][i].conjugate()) for i in range(n) for j in range(n))>1e-12:raise ValueError('weighted adjoint')
 counts['half_density_involution']+=1
 RKR=mm(mm(R,K),R)
 if max(abs(RKR[i][j]-r[i]*r[j].conjugate()*P[T[i]][T[j]]*mu[j]) for i in range(n) for j in range(n))>1e-11:raise ValueError('kernel transport')
 counts['kernel_transport']+=1
 if max(abs(RKR[i][j]-K[i][j]) for i in range(n) for j in range(n))<1e-4:raise ValueError('adverse frame')
 counts['positive_frame_adverse']+=1
print(json.dumps(counts,sort_keys=True))
