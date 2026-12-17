// Exact finite signed-permutation tensor wiring replay; not an asymptotic or native simulation.
const result = (()=>{const requireOK=(x,s)=>{if(!x)throw Error(s)};
const I=[1,0,0,1],p=[I,[0,1,1,0],[1,0,0,-1],[0,-1,1,0]];
const mm=(a,b)=>[a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3]];
const tr=a=>a[0]+a[3],adj=a=>[a[0],a[2],a[1],a[3]];
function check(k,t){
 const a=Array.from({length:k},(_,i)=>(i+1)%k),ord=[];
 for(let i=0;i<k;i+=4)ord.push(i,i+3,i+2,i+1);
 const b=[];ord.forEach((v,j)=>b[v]=ord[(j+1)%k]);
 const bInv=[]; b.forEach((v,i)=>bInv[v]=i);
 const x=Array(k).fill(0);
 let seed=(7+t*199+k*83)>>>0;
 const rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed>>>30};
 const A=a.map(()=>t?p[rnd()]:I),B=a.map(()=>t?p[rnd()]:I);
 const C=a.map((_,i)=>mm(adj(B[i]),A[i]));
 const prod=seq=>seq.reduce(mm,I);
 let exact=0;
 for(let z=0;z<4**k;z++){
   let n=z;for(let i=0;i<k;i++){x[i]=n%4;n=Math.floor(n/4);}
   exact+=tr(prod(a.map((_,i)=>mm(p[x[i]],A[i]))))*tr(prod(ord.map(i=>mm(p[x[i]],B[i]))));
 }
 let cycles=0,candidate=1;const seen=new Set();
 for(let j=0;j<k;j++){if(seen.has(j))continue;cycles++;let z=j;const coeff=[];while(!seen.has(z)){seen.add(z);const i=bInv[z];coeff.push(C[i]);z=a[i];}candidate*=tr(prod(coeff));}
 requireOK(cycles===k/2,"cycle count");
 requireOK(exact===candidate*2**k,"conditional tensor identity");
 if(!t)requireOK(candidate===2**(k/2),"positive scalar score");
 return candidate;
}
let nonzero=0,cases=0;
for(const k of [4,8])for(let t=0;t<(k===4?128:13);t++){if(check(k,t)!==0)nonzero++;cases++}
return {cases,nonzero,denominator:"4^k raw Pauli average; 2^k rank-one contraction",unitaryCheck:"exact signed-permutation integer arithmetic"};})();
console.log(JSON.stringify(result));
