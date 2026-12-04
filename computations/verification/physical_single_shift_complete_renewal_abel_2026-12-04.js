// Fixed-shift physical renewal replay in F_1000003, no numerical approximation.
const p=1000003,M=x=>(x%p+p)%p,ad=(x,y)=>M(x+y),mu=(x,y)=>x*y%p;
function pow(a,n){let r=1;for(a=M(a);n;n=Math.floor(n/2),a=mu(a,a))if(n%2)r=mu(r,a);return r}
const inv=x=>pow(x,p-2), n=4,id=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>+(i===j)));
const mat=f=>id.map((r,i)=>r.map((_,j)=>f(i,j))), mm=(A,B)=>mat((i,j)=>A[i].reduce((s,v,k)=>ad(s,mu(v,B[k][j])),0)),plus=(A,B)=>mat((i,j)=>ad(A[i][j],B[i][j])),tr=A=>A.reduce((s,r,i)=>ad(s,r[i]),0);
const U=[[3,4],[-4,3]].map(r=>r.map(x=>mu(M(x),inv(5)))),T=mat((i,j)=>mu(U[i>>1][j>>1],U[i%2][j%2]));
const Q=mat((i,j)=>i===j&&i>>1!==i%2?1:0),Pi=mat((i,j)=>i===j&&i>>1===i%2?1:0),D=mat((i,j)=>M(Pi[i][j]-(i>>1===i%2&&j>>1===j%2?inv(2):0)));
const E=mm(D,mm(T,D)),P=mm(Pi,mm(T,Pi));const H=mm(Q,mm(T,D)),B=mm(D,mm(T,Q));
let pol=(a,b,n)=>{let c=Array.from({length:n+1},()=>mat(()=>0));for(let i=0;i<a.length;i++)for(let j=0;j<b.length&&i+j<=n;j++)c[i+j]=plus(c[i+j],mm(a[i],b[j]));return c};
let visits=0,replays=0,excluded=0,alld=0,mixed=0,untouched=0;
for(let t=0;t<=4;t++){
 let K=[mat(()=>0),mm(Q,mm(T,Q))],r=id;for(let k=0;k<t;k++){K.push(mm(H,mm(r,B)));r=mm(r,E)}
 let out=Array(9).fill(0),f=[id],P0=id;for(let m=1;m<=8;m++){P0=mm(P0,P);out[m]=tr(P0)}
 for(let a=1;a<=8;a++){f=pol(f,K,8);for(let m=a;m<=8;m++)out[m]=ad(out[m],mu(tr(f[m]),mu(m,inv(a))))}
 for(let m=1;m<=8;m++)for(let delta of new Set([0,1%m,Math.floor(m/2)])){let v=0,all=0;
 for(let h=0;h<4**m;h++){let x=Array.from({length:m},(_,i)=>(h>>2*i)&1),y=Array.from({length:m},(_,i)=>(h>>(2*i+1))&1);visits++;
 let d=x.map((w,i)=>w===y[(i+delta)%m]),f=x.reduce((s,w,i)=>mu(s,mu(U[x[(i+1)%m]][w],U[y[(i+1)%m]][y[i]])),1);all=ad(all,f);
 if(d.some((w,i)=>w&&!d[(i+m-1)%m]&&Array.from({length:t+1},(_,j)=>d[(i+j)%m]).every(Boolean))){excluded++;continue}
 if(d.every(Boolean))alld++;else mixed++;v=ad(v,f)}
 if(v!==out[m])throw Error([t,m,delta,v,out[m]].join(';'));replays++;if(v===all)untouched++;
 }}
console.log({replays,visits,excluded,alld,mixed,untouched});
