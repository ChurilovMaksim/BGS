// Exact finite identities for the sharp physical clock-cycle entropy theorem.
// Does not verify the physical centered bounds or the N→∞ theorem.
// Deterministic independent finite checks. No external dependencies.
console.log((function(){

const gcd=(a,b)=>b?gcd(b,a%b):a;
function bin(n,k){if(k<0||k>n)return 0n;let v=1n;for(let i=1;i<=k;i++)v=v*BigInt(n-i+1)/BigInt(i);return v;}
function fact(n){let a=1n;for(let i=2;i<=n;i++)a*=BigInt(i);return a;}
function conv(a,b){let c=Array(a.length+b.length-1).fill(0n);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)c[i+j]+=a[i]*b[j];return c;}
function partitions(n,m=1,t=[],out=[]){if(n==0){out.push(t);return out;}for(let i=m;i<=n;i++)partitions(n-i,i,[...t,i],out);return out;}
function perms(a,fn,k=0){if(k==a.length){fn(a);return;}for(let j=k;j<a.length;j++){[a[k],a[j]]=[a[j],a[k]];perms(a,fn,k+1);[a[k],a[j]]=[a[j],a[k]];}}
let hook=0,coef=0,KL=0,nchecks=0;
for(let p=2;p<=8;p++){let counts=new Map;
perms(Array.from({length:p-1},(_,i)=>i+1),tail=>{let b=[0,...tail],perm=Array(p);for(let i=0;i<p;i++)perm[(b[i]+1)%p]=b[(i+1)%p];let seen=new Set,v=[];for(let i=0;i<p;i++)if(!seen.has(i)){let j=i,d=0;while(!seen.has(j)){seen.add(j);j=perm[j];d++;}v.push(d);}v.sort((a,b)=>a-b);counts.set(v+'',1+(counts.get(v+'')||0));});
for(const ds of partitions(p)){let poly=[1n],z=1n,ct=new Map;for(const d of ds){ct.set(d,1+(ct.get(d)||0));z*=BigInt(d);let f=Array.from({length:d},(_,j)=>bin(d,j)*((-1n)**BigInt(j)));poly=conv(poly,f);}for(let a of ct.values())z*=fact(a);let fac=fact(p+1),I=poly.reduce((s,v,j)=>s+v*(fac/BigInt(j+1)),0n);
if(I*fact(p)!==BigInt(counts.get(ds+'')||0)*z*fac)throw Error('hook '+ds);hook++;
if(ds[0]==1)continue;const s=ds.length/p,U=1-s,beta=.17;let f=U*Math.log(beta/U),k=U*Math.log(U/(2/3));for(const [d,a] of ct){const x=a/p,C=Number(bin(2*d-2,d-1)),pistar=C/d*(3/16)**(d-1);f+=x*Math.log(C/(d*x));k+=x*Math.log(x/pistar);}if(Math.abs(f-(-k+U*Math.log(8*beta)))>1e-12)throw Error('entropy');KL++;
}}
// Independent positive bivariate q^d grid versus exact balanced composition functions and finite near-balance bound at a root mixture via exact integral
const K=9;let g=Array.from({length:K+1},()=>Array(K+1).fill(0n));g[0][0]=1n;for(let d=1;d<=9;d++){let h=Array.from({length:K+1},()=>Array(K+1).fill(0n));for(let u=0;u<=K;u++)for(let v=0;v<=K;v++){h[u][v]+=g[u][v];for(let j=1;u+j<=K;j++)h[u+j][v]+=g[u][v];for(let j=1;v+j<=K;j++)h[u][v+j]+=g[u][v];}g=h;
for(let n=0;n<=K;n++){let rhs=0n;for(let a=0;a<=Math.min(d-1,n);a++){let k=d-1;rhs+=bin(k,a)**2n*(k?bin(n-a+k-1,k-1):(a==n?1n:0n));}if(rhs!==g[n][n])throw Error('coefficient');coef++;}}
return {hook,coef,KL};
})());

(function(){
function fact(n){let a=1n;for(let i=2;i<=n;i++)a*=BigInt(i);return a;}
let checks=0,parityRepairs=0;
for(let k=1;k<=8;k++)for(let q2=k+3;q2<=18;q2++)for(let q3=1;q3<=12;q3++)for(let q4=0;q4<=2;q4++){
 let p=k+2*q2+3*q3+4*q4,q=k+q2+q3+q4;if((p-q)%2) continue;
 let e=k%2, a=q2-k-3*e,b=q3+k+2*e;if(a<0)continue;
 let pp=2*a+3*b+4*q4,qq=a+b+q4;
 if(pp!==p||(p-qq)%2||q-qq!==k+e)throw Error('map');
 let z=fact(k)*2n**BigInt(q2)*fact(q2)*3n**BigInt(q3)*fact(q3)*4n**BigInt(q4)*fact(q4);
 let zp=2n**BigInt(a)*fact(a)*3n**BigInt(b)*fact(b)*4n**BigInt(q4)*fact(q4);
 let num=3n**BigInt(k+2*e)*fact(b)*fact(a),den=2n**BigInt(k+3*e)*fact(q3)*fact(q2)*fact(k);
 if(zp*den!=z*num)throw Error('centralizer comparison');
 checks++;if(e)parityRepairs++;
}
console.log({checks,parityRepairs});
})();

// Exact independent hook / two-clock scalar replay.
console.log((()=>{const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a}; const C=(n,k)=>{if(k<0||k>n)return 0n;let c=1n;for(let i=1;i<=k;i++)c=c*BigInt(n+1-i)/BigInt(i);return c};const fact=n=>{let v=1n;for(let i=2;i<=n;i++)v*=BigInt(i);return v};const mul=(a,b)=>{let c=Array(a.length+b.length-1).fill(0n);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)c[i+j]+=a[i]*b[j];return c};let orderChecks=0,orders=0,coefs=0,incomingTypes=0;for(let p=2;p<=10;p++){let types=new Map;const rec=(arr,rest)=>{if(rest.length){for(let j=0;j<rest.length;j++)rec(arr.concat(rest[j]),rest.filter((_,k)=>k!==j));return;}let rel=Array(p);for(let i=0;i<p;i++)rel[arr[(i+1)%p]]=(arr[i]+1)%p;let lengths=[],seen=new Set;for(let i=0;i<p;i++)if(!seen.has(i)){let k=0,t=i;while(!seen.has(t)){seen.add(t);k++;t=rel[t]}lengths.push(k)}const key=lengths.sort((x,y)=>x-y).join(',');types.set(key,1+(types.get(key)||0));orders++};rec([0],Array.from({length:p-1},(_,i)=>i+1));const parts=(sum,min,d)=>{if(sum){for(let j=min;j<=sum;j++)parts(sum-j,j,d.concat(j));return}let poly=[1n],z=1n,m={};for(const k of d){let pol=Array.from({length:k+1},(_,j)=>C(k,j)*(j%2?-1n:1n));pol[k]-=k%2?-1n:1n;poly=mul(poly,pol);z*=BigInt(k);m[k]=(m[k]||0)+1}for(const j of Object.values(m))z*=fact(j);const den=fact(p+1);let num=0n;for(let j=0;j<poly.length;j++)num+=poly[j]*den/BigInt(j+1);let count=fact(p)*num/(den*z);if(count*den*z!==fact(p)*num||count!==BigInt(types.get(d.join(','))||0))throw Error('hook');orderChecks++;if(!d.includes(1)&&count>0n)incomingTypes++;};parts(p,1,[])}const m=18;for(let d=2;d<=9;d++){let map=[[...Array(m+1)].map((_,i)=>i?0n:1n),...Array.from({length:m},()=>Array(m+1).fill(0n))];for(let j=0;j<d;j++){let cp=map.map(a=>[...a]);for(let a=0;a<=m;a++)for(let b=0;b<=m;b++){for(let k=1;k<=a;k++)cp[a][b]+=map[a-k][b];for(let k=1;k<=b;k++)cp[a][b]+=map[a][b-k]}map=cp}for(let n=0;n<=m;n++){let v=0n;for(let k=0;k<=Math.min(d-1,n);k++)v+=C(d-1,k)**2n*C(n-k+d-2,d-2);if(v!==map[n][n])throw Error('b');coefs++}}return{orders,orderChecks,incomingTypes,coefs};})());
