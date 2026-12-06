"use strict";
// Integer Fourier replay; common (2π)^2 and bracket sign are omitted.
// Tests the fourth-order witness, not fixed-N quantum asymptotics.
function ok(x,msg){if(!x)throw Error(msg);}
const R=new Map([[-8,-1],[-7,-2],[-6,-1],[-1,2],[0,4],[1,2],[6,-1],[7,-2],[8,-1]]);
const key=(a,b)=>a+","+b, modes=new Map();
const add=(m,a,b,r,i)=>{
 const k=key(a,b),[u,v]=m.get(k)??[0n,0n];
 m.set(k,[u+BigInt(r),v+BigInt(i)]);
};
add(modes,7,0,2000,0);add(modes,-7,0,2000,0);add(modes,0,0,-400,0);
for(const [a,r] of R){
 add(modes,a,0,100*r,0);add(modes,a+1,0,0,-5*r);add(modes,a-1,0,0,5*r);
 for(const b of [-1,1]){const u=(a%2?-1:1)*r;add(modes,a,b,-3*u,-4*b*u);}
}
for(const [k,[a,b]] of modes)if(a===0n&&b===0n)modes.delete(k);
ok(modes.size===32,"mode count");
ok(String(modes.get(key(-8,-1)))==="3,-4","extremal mode");
const parse=m=>[...m].map(([k,c])=>[k.split(",").map(Number),c]);
const gs=parse(modes);
const gaussian=([a,b],[c,d])=>[a*c-b*d,a*d+b*c];
function test(k,l){
 let f=new Map([[key(l,0),[1n,0n]]]);
 const vals=[];
 for(let n=0;n<=5;n++){
  vals.push((f.get(key(-3*k,-4*k))??[0n,0n]).map(String));
  const next=new Map();
  for(const [[a,b],v] of parse(f))for(const [[p,q],g] of gs){
   const fac=BigInt(p*b-q*a);if(!fac)continue;
   const [r,i]=gaussian(g,v);
   add(next,a+p,b+q,r*fac,i*fac);
  }
  for(const [key,[a,b]] of next)if(a===0n&&b===0n)next.delete(key);
  f=next;
 }
 return vals;
}
const f=test(1,29),dual=test(29,1);
ok(f.slice(0,4).every(x=>x.join(",")==="0,0"),"forbidden lower orders");
ok(dual.every(x=>x.join(",")==="0,0"),"reversed lower orders");
const [a,b]=f[4].map(BigInt);
ok(a*a+b*b===(5n*29n)**8n,"leading magnitude");
console.log({modes:modes.size,forwardFourth:f[4],forwardThroughFive:f,reverseThroughFive:dual});
