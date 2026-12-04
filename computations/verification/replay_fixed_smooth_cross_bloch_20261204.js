// Exact finite arithmetic checks; this does not verify the asymptotic estimate.
// Run with Node.js. The deterministic streams and supported primes are below.
const mod=(x,n)=>(x%n+n)%n;
const gcd=(x,y)=>y===0n?x:gcd(y,x%y);
const pow=(p,k)=>p**BigInt(k);
const inv=(x,n)=>{let a=mod(x,n),b=n,u=1n,v=0n;while(b){let q=a/b;[a,b]=[b,a%b];[u,v]=[v,u-q*v]}if(a!==1n)throw Error("inverse");return mod(u,n)};
const val=(x,p,K=100)=>{let k=0;while(k<K&&x%p===0n){x/=p;k++}return k};
const ab=(m,n)=>{let a=1n,b=0n,c=3n,d=4n,j=(n+1n)/2n;while(m){if(m%2n)[a,b]=[mod(a*c+b*d*j,n),mod(a*d+b*c,n)];[c,d]=[mod(c*c+d*d*j,n),mod(2n*c*d,n)];m/=2n}return [a,b]};
const ord=p=>{let j=1n;for(;;j++){let [a,b]=ab(j,p);if(a===1n&&b===0n)return j}};
const lcm=(a,b)=>a/gcd(a,b)*b;
const kap=(m,n)=>{let [a,b]=ab(m,n);return gcd(a-1n,n)>1n?null:mod(b*inv(8n*(a-1n),n),n)};
let rng=123123777n;const rand=n=>{rng=mod(rng*6364136223846793005n+1442695040888963407n,1n<<64n);return rng%n};
let core=0,local=0,high=0,nonunit=0;
for(const raw of [[3,5],[3,7,11],[5,11,17],[3,71],[5,97,127],[3,5,7,11]])for(let pass=0;pass<4;pass++){
 const data=raw.map(x=>{let p=BigInt(x),d0=ord(p),a=val(ab(d0,pow(p,10))[1],p,10);return {p,d0,a,k:7+Number(rand(7n))};});
 const B=data.map(z=>z.d0).reduce(lcm,1n);
 for(const z of data){z.F=val(B,z.p);z.n=pow(z.p,z.k);z.q=pow(z.p,z.k-z.a-z.F)}
 const N=data.reduce((x,z)=>x*z.n,1n),Q=data.reduce((x,z)=>x*z.q,1n),D=B*Q;
 for(let i=0;i<2000;i++){
  const m0=rand(B),qr=rand(Q),m=m0+B*qr,u=[71n,97n,127n,-1n][i%4];
  let is=false, phase=0n;
  for(const z of data){const {p,d0,a,k,F,n,q}=z, np=N/n, qp=Q/q, mreal=m0+B*(qr%q), jj=val(u,p), n1=pow(p,k-jj);
   const v1=kap(mreal,n),v2=kap(m,n);if(v1!==v2)throw Error("CRT matrix");
   if(v1!==null) phase+=v1*inv(np,n)*np;else is=true;
   if(v1===null)continue;
   if(jj){if(mod(u*v1,n)!==pow(p,jj)*mod((u/pow(p,jj))*kap(mreal,n1),n1))throw Error("nonunit");nonunit++;continue}
   const ell=Math.floor(k/3),vx=val(v1,p,k),s=vx<ell?Math.max(Math.ceil(k/3),Math.ceil((k-vx)/2)):((p===3n&&k===3*ell)?ell+1:Math.ceil(k/3));
   const dt=k-s;if(s<a+F)continue;
   const ps=pow(p,s), shift0=pow(p,s-a-F), bq=ab(d0*pow(p,s-a),ps*n)[1]/ps;
   const y=rand(pow(p,dt)),m2=mreal+B*shift0*y;
   const zeta=B/(d0*pow(p,F)), bslope=mod(bq*(1n-32n*v1*v1)*inv(16n,n),n);
   if(mod(kap(m2,n)-v1-ps*y*zeta*bslope,n))throw Error("local slope");
   const mm=pow(p,dt),h=mod(-u*bslope*zeta*inv(np,mm)*qp,mm);
   if(mod(u*inv(np,mm)*zeta*bslope+h*inv(qp,mm),mm))throw Error("time coefficient");
   if(mod(h+u*bslope*(D*pow(p,a)/(gcd(D*pow(p,a),d0*N)))*inv((d0*N)/gcd(D*pow(p,a),d0*N),mm),mm))throw Error("fixed center factor");
   local++;if(vx>=ell)high++;
  }
  const km=kap(m,N);if((km===null)!==is || (!is&&mod(km-phase,N)))throw Error("CRT phase");core++;
 }
}
if (core !== 48000 || local !== 109600 || high !== 1326 || nonunit !== 5891) throw Error('replay coverage mismatch');
console.log({core,local,high,nonunit});
