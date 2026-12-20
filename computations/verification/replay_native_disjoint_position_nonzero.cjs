'use strict';
const assert=require('node:assert/strict');
const mod=(a,n)=>((a%n)+n)%n;
const residues=[];
for(let k=52;k<=71;k++) {
  let s=Array(k+1).fill(0n); s[0]=1n;
  for(let n=1;n<=k;n++){
    const t=Array(k+1).fill(0n);
    for(let i=1;i<=n;i++) t[i]=s[i-1]+BigInt(i)*s[i];
    s=t;
  }
  let f=1n,direct=0n,double=0n;
  for(let i=1;i<=k;i++){
    if(i>1) f*=BigInt(1-i);
    direct+=s[i]*f*(-BigInt(i))**BigInt(k);
  }
  f=1n;
  for(let a=1;a<=2*k;a++){
    if(a>1) f*=BigInt(1-a);
    let v=0n;
    for(let i=1;i<a&&i<=k;i++) if(a-i<=k) v+=s[i]*s[a-i];
    double+=f*v;
  }
  assert.equal(direct,double);
  residues.push(Number(mod(direct,41n)));
}
assert.deepEqual(residues,[11,36,6,13,29,7,29,3,10,7,15,15,4,16,0,39,38,21,34,16]);

// Direct toy with all gauged paths, tests simultaneous label shift and arithmetic.
const N=9;
function Q(x){
  let r=0;
  for(let t=0;t<x.length;t++){
    const a=x[t],b=x[(t+1)%x.length];
    r+=-8*(3*a*a-2*a*b+3*b*b); // inverse 8 modulo 9 is 8
  }
  return mod(r,N);
}
const hist=Array(N).fill(0);
let count=0;
for(let i=0;i<N;i++)for(let j=0;j<N;j++){
  const x=[0,i,j],qx=Q(x);
  for(let h=0;h<N;h++)
    assert.equal(Q(x.map(a=>mod(a+h,N))),mod(qx-h*(i+j)-5*3*h*h,N));
  for(let a=0;a<N;a++)for(let b=0;b<N;b++)for(let c=0;c<N;c++){
    const y=[a,b,c];
    if(mod(i+j-a-b-c,N)!==0||y.some(q=>x.includes(q))) continue;
    count++;hist[mod(qx-Q(y),N)]++;
  }
}
assert.equal(count,2072);
assert.equal(count%3,2);
assert.deepEqual(hist.slice(0,6).map((v,i)=>v-hist[6+i%3]),[164,0,0,0,0,0]);
// For p=41^2, each unit square-class phase polynomial vanishes modulo Phi_(41^2).
const p=41, stride=41, dim=p*stride;
const squareResidues=new Set(Array.from({length:p-1},(_,i)=>(i+1)**2%p));
let phaseShells=0;
for(const isSquare of [true,false]){
  const h=Array(dim).fill(0);
  for(let a=1;a<dim;a++){
    if(a%p!==0 && squareResidues.has(a%p)===isSquare) h[a]++;
  }
  for(let j=0;j<dim-stride;j++) assert.equal(h[j],h[dim-stride+j%stride]);
  phaseShells++;
}
const normResidue=residues[60-52]**2%p;
assert.equal(normResidue,18);
assert.equal(Math.min(normResidue,p-normResidue),18);

// B_N numerator: brute ternary assignments versus ordered marked positions.
function falling(n,k){let r=1n;for(let i=0n;i<k;i++)r*=n-i;return r;}
let compressionCounts=0;
for(let n=4n;n<=9n;n++){
  let exact=0n;
  for(let j=0n;j<3n**n;j++){
    let a=0n,b=0n,s=j;
    for(let i=0n;i<n;i++,s/=3n){if(s%3n===1n)a++;if(s%3n===2n)b++;}
    exact+=a*a*b*b;
  }
  assert.equal(exact,falling(n,4n)*3n**(n-4n)+2n*falling(n,3n)*3n**(n-3n)+falling(n,2n)*3n**(n-2n));
  compressionCounts++;
}
console.log(JSON.stringify({residues,smallGaugedCount:count,smallCyclotomicConstant:164,phaseShells,normResidue,compressionCounts}));
