'use strict';
// Finite exact-label diagnostic only: signed theorem and physical |β| lower are analytic.
const assert=require('node:assert/strict');
const L=[3,-4,-2,3], unit=[1,0,0,1], add=(a,b)=>a.map((v,i)=>v+b[i]), sub=(a,b)=>a.map((v,i)=>v-b[i]), mul=(a,b)=>[a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3]],det=a=>a[0]*a[3]-a[1]*a[2],mod=(v,D)=>(v%D+D)%D,ctr=(v,D)=>mod(v+Math.floor(D/2),D)-Math.floor(D/2);
function gcd(a,b){return b?gcd(b,a%b):Math.abs(a)}
function test(m){
 let pow=[unit];for(let j=1;j<=m;j++)pow.push(mul(L,pow[j-1]));
 let Am=sub(pow[m],unit),nf=Math.abs(det(Am)),D=nf/Am.reduce((a,b)=>gcd(a,b),0);let ix=(x,y)=>mod(x,D)*D+mod(y,D),xof=a=>(a/D)|0,yof=a=>a%D,vact=(A,a)=>ix(A[0]*xof(a)+A[1]*yof(a),A[2]*xof(a)+A[3]*yof(a)),minus=(a,b)=>ix(xof(a)-xof(b),yof(a)-yof(b));
 let F=[];for(let i=0;i<D*D;i++)if(vact(Am,i)===0)F.push(i);assert.equal(F.length,nf);const parity=i=>mod((Am[0]*xof(i)+Am[1]*yof(i))/D,2),primitive=i=>!pow.slice(1,m).some(A=>vact(A,i)===i);
 function has(i,B){let a=ctr(xof(i),D),b=ctr(yof(i),D);for(let t=0;t<B;t++){let c=3*a-4*b,d=-2*a+3*b;if(c!==ctr(c,D)||d!==ctr(d,D))return false;a=c;b=d}return true}
 let tests=0,fibreTests=0,interclass=[],max;
 for(let d=1;d<m;d++){let g=gcd(m,d),P=[0,0,0,0];for(let k=0;k<m;k+=g)P=add(P,pow[k]);assert.deepEqual(mul(P,sub(pow[g],unit)),Am);
 let K=new Set(F.map(z=>minus(z,vact(pow[d],z)))),ker=F.filter(z=>vact(P,z)===0);assert.equal(K.size,ker.length);for(let z of ker)assert.ok(K.has(z));
 let fibres=new Map; for(let z of F){let key=vact(P,z);fibres.set(key,1+(fibres.get(key)||0));}let nfg=Math.abs(det(sub(pow[g],unit)));assert.equal(fibres.size,nfg);for(let size of fibres.values())assert.equal(size,nf/nfg);fibreTests+=F.length;
 // Direct count only on m≤4; for m=5 run the faster arithmetic form plus subgroup/mass checks.
 for(let B=1;B<=m;B++){let good=new Uint8Array(D*D),n=new Map,anyN=new Map,any=new Uint8Array(D*D);for(let z of F){good[z]=+has(z,B);any[z]=+pow.slice(0,m).some(A=>has(vact(A,z),B)); let key=vact(P,z);if(good[z])n.set(key,(n.get(key)||0)+1);if(any[z])anyN.set(key,(anyN.get(key)||0)+1)}
 let predict=nfg*[...n.values()].reduce((s,z)=>s+z*z,0),predictAny=nfg*[...anyN.values()].reduce((s,z)=>s+z*z,0);
 if(m<=4){let ob=0,obAny=0,pp=0;let prim=Uint8Array.from(Array.from({length:D*D},(_,i)=>primitive(i)));let prl=Uint8Array.from(Array.from({length:D*D},(_,i)=>parity(i)));
 for(let y of F){let yd=vact(pow[d],y);for(let x of F){let z=minus(y,x),w=minus(yd,x);if(good[z]&&good[w]){ob++;if(prim[x]&&prim[y]&&(prl[x]!==prl[y]))pp++;}if(any[z]&&any[w])obAny++;}}
 assert.equal(ob,predict);assert.equal(obAny,predictAny);tests+=nf*nf;if(d===1)interclass.push([B,pp])}
 max={B,predict,predictAny};
 }}return {m,D,roots:nf,subgroupPointsChecked:fibreTests,literalPairChecks:tests,primitiveDifferentParityPinnedAtBothLags01:interclass,last:max};
}
for(let m of [2,3,4,5])console.log(JSON.stringify(test(m)));

// The Gaussian-integer coefficients in the literal unstable-Jacobian jet.
const phi = new Map();
function addCoefficient(k, l, re, im=0) {
    const key = k + ',' + l;
    const a = phi.get(key) ?? [0n, 0n];
    phi.set(key, [a[0] + BigInt(re), a[1] + BigInt(im)]);
}
addCoefficient(7, 0, 2000);
addCoefficient(-7, 0, 2000);
addCoefficient(0, 0, -400);
for (const [k,r] of [[0,4],[1,2],[-1,2],[7,-2],[-7,-2],[8,-1],[-8,-1],[6,-1],[-6,-1]]) {
    addCoefficient(k, 0, 100*r);
    addCoefficient(k+1, 0, 0, -5*r);
    addCoefficient(k-1, 0, 0, 5*r);
    for (const l of [-1,1]) addCoefficient(k,l,-3*r*((-1)**k),-4*l*r*((-1)**k));
}
const abs = x => x < 0n ? -x : x;
let norm = 0n, real = 0n, imag = 0n;
for (const [idx,[a,b]] of phi.entries()) {
    const [k,l] = idx.split(',').map(Number);
    const q = BigInt(2*k*k-l*l);
    const sign = (k+l)%2 ? -1n : 1n;
    norm += abs(q*a) + abs(q*b);
    real += sign*q*a;
    imag += sign*q*b;
}
assert.equal(norm,411048n);
assert.equal(real,-398304n);
assert.equal(imag,0n);
console.log('PASS: literal unstable-Jacobian Fourier norm and weaker fixed point');
