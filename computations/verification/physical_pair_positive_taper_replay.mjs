import assert from "node:assert/strict";
let state=61207;
const rand=n=>(state=(Math.imul(state,1664525)+1013904223)|0,(state>>>0)%n);
const roots=[[1n,0n],[0n,1n],[-1n,0n],[0n,-1n]];
const add=([a,b],[c,d])=>[a+c,b+d], mul=([a,b],[c,d])=>[a*c-b*d,a*d+b*c], square=([a,b])=>a*a+b*b, root=(x)=>roots[(x%4+4)%4];
let identity=0,shift=0,sine=0,path=0;
for(let trial=0;trial<580;trial++){
  const n=1+rand(25), m=n+rand(25), k=BigInt(n);
  const a=Array.from({length:m+1},()=>[BigInt(rand(15)-7),BigInt(rand(15)-7)]);
  const q=a.reduce((s,z)=>s+square(z),0n);
  const theta=Array.from({length:n},()=>rand(23)%4);
  const c=(l)=>a.slice(l).reduce((s,[x,y],j)=>s+x*a[j][0]+y*a[j][1],0n);
  const traceSq=l=>square(theta.reduce((s,x)=>add(s,root(x*l)),[0n,0n]));
  const P2=z=>[-z,z].reduce((s,l)=>s+square(a.reduce((b,x,j)=>add(b,mul(x,root(l*j))),[0n,0n])),0n);
  let lhs=0n, base=0n, off=0n;
  for(let l=1;l<=m;l++){lhs+=c(l)*(BigInt(Math.min(l,n))-traceSq(l));if(l<n)base+=(q-c(l))*BigInt(n-l);}
  for(let j=0;j<n;j++)for(let i=0;i<n;i++)if(i!==j)off+=P2(theta[i]-theta[j]);
  assert.equal(4n*(base-lhs),off); identity++;
  for(let r=-18;r<=18;r++){
    let shifted=0n,central=0n;
    for(let d=-n+1;d<n;d++){
      const w=k-BigInt(Math.abs(d)); shifted+=w*traceSq(d+r);central+=w*traceSq(d);
    }
    assert.ok(shifted<=central);shift++;
  }
}
for(let n=2;n<150;n++){
  const M=n*n+4, t=Math.PI/(M+2), a=j=>Math.sqrt(2/(M+2))*Math.sin(t*(j+1));
  assert.equal(Array.from({length:n-1},(_,j)=>BigInt(j+1)**2n*BigInt(n-j-1)).reduce((x,y)=>x+y,0n),BigInt(n)**2n*(BigInt(n)**2n-1n)/12n);
  for(const l of new Set([1,2,n-1,Math.floor(n/3)])){
    if(l<1)continue;
    let c=0;for(let j=0;j+l<=M;j++)c+=a(j)*a(j+l);
    assert.ok(1-c<=l*l*(1-Math.cos(t))+2e-13); sine++;
    const U=Math.cos(Math.PI/(Math.ceil((M+1)/l)+1));
    assert.ok(c<=U+2e-13);path++;
  }
}
console.log({ identity,shift,sine,path });
