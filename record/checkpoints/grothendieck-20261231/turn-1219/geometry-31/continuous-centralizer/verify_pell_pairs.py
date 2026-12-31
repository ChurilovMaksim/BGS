def mul(x,y):
 a,b=x;c,d=y;return (a*c+2*b*d,a*d+b*c)
def inv(x):
 a,b=x;d=a*a-2*b*b;assert abs(d)==1;return (a//d,-b//d)
for base in [(1,1),(-1,-1),(3,2)]:
 p={0:(1,0)}
 for k in range(1,51):p[k]=mul(p[k-1],base);p[-k]=mul(p[-k+1],inv(base))
 D={}
 for i in range(-50,51):
  for j in range(i,51):
   s=tuple(x+y for x,y in zip(p[i],p[j]))
   assert s not in D,(base,i,j,D[s]);D[s]=(i,j)
 print('PASS exact ring pair-sum uniqueness',base,len(D))
