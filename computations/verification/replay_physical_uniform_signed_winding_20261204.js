// Exact bounded replay. None of these tests verifies the physical asymptotic statements.
(() => {
// Finite BigInt check of anchor dissociation, not the entropy or asymptotic proof.

const L=[3n,-4n,-2n,3n];
const mm=([a,b,c,d],[e,f,g,h])=>[a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h];
const mv=([a,b,c,d],[x,y])=>[a*x+b*y,c*x+d*y];
const mod=(a,m)=>(a%m+m)%m,abs=x=>x<0n?-x:x;
const cen=(a,M)=>mod(a+M/2n,M)-M/2n;
const norm=([a,b])=>abs(a)>abs(b)?abs(a):abs(b);
let seed=19891011n;const rand=n=>{seed=mod(seed*6364136223846793005n+1442695040888963407n,1n<<64n);return seed%n};
let cases=0,nontrivial=0,rels=0,maxPack=0;
for(const m of [23,37,48,64,80,96,120,160])for(let i=0;i<60;i++){
 let charges=new Map(),initial=[0n,0n],P=[1n,0n,0n,1n],r=i%6+1;
 for(let a=0;a<r;a++){let j=Number(rand(BigInt(m))),x=rand(7n)-3n,y=rand(7n)-3n;if(x!==0n||y!==0n)charges.set(j,[x,y]);}
 for(let j=0;j<m;j++){let c=charges.get(j)??[0n,0n];initial=mv(L,initial).map((a,k)=>a+c[k]);P=mm(P,L);}
 let [a,b,c,d]=P;a=1n-a;b=-b;c=-c;d=1n-d;
 let det=a*d-b*c,sgn=det>0n?1n:-1n,Z=abs(det),x=mv([d,-b,-c,a],initial).map(y=>cen(sgn*y,Z));
 if(norm(x)===0n)continue;
 const U=[];for(let j=0;j<m;j++){U.push(x);x=mv(L,x).map(t=>cen(t,Z));}
 let jS=0;for(let j=1;j<m;j++)if(norm(U[j])>norm(U[jS]))jS=j;
 if(8n*norm(U[jS])<Z)throw Error('anchor missing');
 const bucket=Array.from({length:m},(_,j)=>j);for(let z=m-1;z>=1;z--){let y=Number(rand(BigInt(z+1)));[bucket[z],bucket[y]]=[bucket[y],bucket[z]]}
 let S=[],recv=[];
 for(const a of bucket){
  const n=S.length;if(n>=8)break;let incoming=0n,plus=[];
  for(let j=0;j<n;j++){let b=S[j];incoming+=norm(U[(jS+b-a+m)%m]);plus.push(recv[j]+norm(U[(jS+a-b+m)%m]));}
  if(incoming*32n>Z||plus.some(t=>t*32n>Z))continue;
  S.push(a);recv=[...plus,incoming];
 }
 const verify=(j,X,Y,used)=>{
  if(j===S.length){if(used){rels++;if(mod(X,Z)===0n&&mod(Y,Z)===0n)throw Error('signed relation');}return;}
  const [x,y]=U[S[j]];verify(j+1,X,Y,used);verify(j+1,X+x,Y+y,true);verify(j+1,X-x,Y-y,true);
 };
 verify(0,0n,0n,false);cases++;if(S.length>1)nontrivial++;maxPack=Math.max(maxPack,S.length);
}
console.log({cases,nontrivial,rels,maxPack});
if (cases!==480 || rels!==1681038 || nontrivial!==470) throw Error("anchor replay coverage");
})();
(() => {
// Run with Node; exact BigInt group arithmetic, not an asymptotic/Gibbs check.
const abs=a=>a<0n?-a:a, mod=(a,n)=>(a%n+n)%n, gcd=(a,b)=>b?gcd(b,a%b):abs(a);
const mul=([a,b,c,d],[x,y,z,t])=>[a*x+b*z,a*y+b*t,c*x+d*z,c*y+d*t];
const L=[3n,-4n,-2n,3n],Linv=[3n,4n,2n,3n],I=[1n,0n,0n,1n];
const pow=(A,k)=>{let r=I;for(;k;k>>=1,A=mul(A,A))if(k&1)r=mul(r,A);return r;};
const mv=(A,x,n)=>[mod(A[0]*x[0]+A[1]*x[1],n),mod(A[2]*x[0]+A[3]*x[1],n)];
const cent=(a,n)=>2n*a>=n?a-n:a;
let pulse=0, finiteOrd=0, peak=0, maxN=0;
for(let m=16;m<=56;m+=4){
 const [a,b,c,d]=pow(L,m),det=(1n-a)*(1n-d)-b*c,n=abs(det),sgn=det>0n?1n:-1n;
 const v=[mod(sgn*b,n),mod(sgn*(1n-a),n)],tab=[];
 const jMax=Math.floor(m/8);for(let i=0;i<jMax;i++)tab.push(mv(pow(Linv,i*8),v,n));
 const seen=new Set();
 for(let mask=1;mask<3**jMax;mask++){let x=[0n,0n],ii=[],ss=[],key=mask;
 for(let i=0;i<jMax;i++,key=Math.floor(key/3)){const a=key%3===2?-1:key%3;if(!a)continue;ii.push(i*8);ss.push(a);x=[mod(x[0]+BigInt(a)*tab[i][0],n),mod(x[1]+BigInt(a)*tab[i][1],n)];}
 const tag=x.join(",");if(seen.has(tag)||tag==="0,0")throw Error("not 2-dissociated");seen.add(tag);pulse++;
 let H=n/gcd(n,gcd(x[0],x[1])),gap=Math.max(...ii.map((j,i)=>((ii[(i+1)%ii.length]-j+m)%m)||m));if(3n*H<=5n**BigInt(Math.floor(gap/2)))throw Error("small order");finiteOrd++;
 let z=x;for(let j=0;j<m;j++){const C=z.map(a=>cent(a,n));const detected=C.some(a=>10n*abs(a)>3n*n);if(detected!==ii.includes(j))throw Error("wrong pulse recovery");if(detected){const l=ii.indexOf(j);if((C[0]<0n?-1:1)!==-ss[l])throw Error("wrong sign");}z=mv(L,z,n);peak++;}
 }
 maxN=Math.max(maxN,jMax);
}
// Exact Fourier decoding of the Riesz transfer on (Z/4)^d with nonuniform mass.
const gauss=q=>[[1,0],[0,1],[-1,0],[0,-1]][(q%4+4)%4];
let identities=0,haars=0;
for(let d=1;d<=4;d++){
 const n=4**d, vect=j=>Array.from({length:d},(_,i)=>Math.floor(j/4**i)%4);
 const xs=Array.from({length:n},(_,i)=>vect(i)),wt=xs.map((x,i)=>1+(17*i*i+3*i+5)%23);
 for(let mask=1;mask<2**d;mask++){let J=Array.from({length:d},(_,i)=>i).filter(i=>(mask>>i)&1),k=J.length,LHS=0,RHS=0;
 for(const alpha of xs){let z=0;for(let j=0;j<n;j++){let t=1;for(const i of J)t*=gauss(alpha[i]+xs[j][i])[0];z+=wt[j]*t;}LHS+=z*z;}
 for(let e=0;e<2**k;e++){let a=0,b=0;for(let j=0;j<n;j++){const out=gauss(J.reduce((sum,i,l)=>sum+(e>>l&1?1:-1)*xs[j][i],0));a+=wt[j]*out[0];b+=wt[j]*out[1];}RHS+=a*a+b*b;}
 if(4**k*LHS!==n*RHS)throw Error("Riesz coefficient identity");identities++;
 }
 for(let a=0;a<n;a+=3)for(let s=0;s<2**d;s++){let nu=0;for(const x of xs){nu+=x.reduce((t,y,i)=>t*(1+(s>>i&1?1:-1)*gauss(y+xs[a][i])[0]),1);}if(nu!==n)throw Error("Riesz Haar");haars++;}
}
console.log({pulse,finiteOrd,peak,maxN,identities,haars});
if (pulse!==4354 || peak!==222624 || identities!==26 || haars!==1580) throw Error("Riesz replay coverage");
})();
