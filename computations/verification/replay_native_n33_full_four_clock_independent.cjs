"use strict";
const ck=(a,b)=>{if(!a)throw Error(b)};
const abs=n=>n<0n?-n:n;
function gcd(a,b){a=abs(a);while(b)[a,b]=[b,a%b];return a;}
const Q=(n,d=1n)=>{n=BigInt(n);d=BigInt(d);const z=gcd(n,d);return[n/z,d/z];};
const decimal=x=>{const s=x.split(".");return Q(BigInt(s.join("")),10n**BigInt(s[1]?.length??0));};
const add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>add(a,[-b[0],b[1]]);
const mult=(...args)=>args.reduce((a,b)=>Q(a[0]*b[0],a[1]*b[1]),Q(1)),sq=a=>mult(a,a);
const lt=(a,b)=>a[0]*b[1]<b[0]*a[1];
const suma=args=>args.reduce(add,Q(0));
const S=10n**36n;
function root(n){if(n<2n)return n;let r=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){const s=(r+n/r)>>1n;if(s>=r)return r;r=s;}}
const up=x=>Q(root(x[0]*S*S/x[1])+1n,S);
const N=41n**33n;
// Confirm the Number amplitude used in the original recurrence against its exact square.
const aa=Number(N)**1.5/1e80,sF=10n**15n,x=BigInt(Math.floor(aa*Number(sF)));
ck((x-1n)**2n*10n**160n<N**3n*sF**2n && N**3n*sF**2n<(x+2n)**2n*10n**160n,"exact global amplitude witness");
const halfCaps=["14.317822","91.678788","12.806249"].map(decimal);
ck(lt(Q(205),sq(halfCaps[0]))&&lt(Q(8405),sq(halfCaps[1]))&&lt(Q(164),sq(halfCaps[2])),"exact pointwise caps");
const A1=[[".000000000003883",".0000000000007552",".00000000001143"],[".0000000000007552",".0000000003571",".0000000001461"],[".00000000001143",".0000000001461",".000000006598"]];
const A2=[[".000000010269",".0000000000004",".0000000000035"],[".0000000000004",".00000000000744",".0000000001806"],[".0000000000035",".0000000001806",".0000011477"]];
function integrate(M){
 const cells=M.map(row=>row.map(decimal)),P=decimal("2.159"),az=decimal(".160293"),b=decimal(".018131");
 let c=Q(0);
 for(let i=0n;i<1024n;i++){
  const u=Q(i,1024),v=Q(i+1n,1024),powers=[Q(1),v,sq(v),mult(v,v,v),mult(v,v,v,v)];
  const g=up(suma(cells.flatMap((row,j)=>row.map((x,k)=>mult(x,powers[j+k])))));
  const p=up(add(sq(add(az,mult(b,sub(Q(1),sq(u))))),sq(mult(P,v))));
  c=add(c,mult(Q(24,1024),p,g));
 }
 return c;
}
const x1=integrate(A1),x2=integrate(A2);
ck(lt(x1,decimal(".00116"))&&lt(x2,decimal(".01448"))&&lt(add(x1,x2),decimal(".01565")),"strict arbitrary-contraction caustic bound");
const pr=x=>Number(x[0]*10n**15n/x[1])/1e15;
const print=typeof text==="function"?text:console.log;
print({one:pr(x1),multi:pr(x2),sum:pr(add(x1,x2)),strict:".01565"});
const REG=[[".000000003384701",".000000002930912",".00000002472750"],[".000000002930912",".00000002336854",".00000005392854"],[".00000002472750",".00000005392854",".0000007852655"]];
const reg=integrate(REG);
ck(lt(reg,decimal(".0140")),"strict regular grade-five guard, using higher rounded directed receipt");
const floors=[4748n,4747n,4862n,5079n],w=[3600n,19600n,11664n,784n],qsource=[8853n,9869n,10885n,12066n];
const scale=156000000n;
const bridge=20600n*12n+(15785n+23364n+14000n+7720n+3460n+15650n)*13n;
const q=floors.map((a,i)=>a*15600n-BigInt(i+11)*bridge-(qsource[i]+1n)*156n);
ck(q.every(v=>v>0n),"strict demodulated clock bounds");
const frac=Q(q.reduce((a,v,i)=>a+v*v*w[i],0n),1681n*scale**2n);
ck(lt(Q(8,3),frac),"strict actual finite canonical sign");
ck(frac[0]===3668326628445241703n&&frac[1]===1278400500000000000n,"normalized aggregate audit");
print({regular:pr(reg),q:q.map(v=>pr(Q(v,scale))),V:pr(frac),numerator:String(frac[0]),denominator:String(frac[1])});
