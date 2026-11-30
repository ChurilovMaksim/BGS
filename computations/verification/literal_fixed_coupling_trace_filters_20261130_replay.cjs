"use strict";
// Exact replay for mathematics/fixed-map/literal_fixed_coupling_trace_filters_20261130.md.
const filteredRows = (() => {
const guard=(b,r)=>{if(!b)throw Error(r);};
const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a<0n?-a:a;};
function f(a,b=1n){const g=gcd(a,b);return [a/g,b/g];}
const plus=([a,b],[c,d])=>f(a*d+b*c,b*d);
const times=([a,b],[c,d])=>f(a*c,b*d);
const neg=([a,b])=>[-a,b];
const gt=([a,b],[c,d])=>a*d>c*b;
const unit=10n**250n;
function upRoot([a,b]){
 let lo=0n,hi=1n,q=a*unit*unit;
 while(hi*hi*b<q)hi*=2n;
 while(hi-lo>1n){const m=(hi+lo)/2n;if(m*m*b>=q)hi=m;else lo=m;}
 return f(hi,unit);
}
function verify(a,b,h,traceTarget,refTarget,gapTarget){
 const N=2n**a,L=2n**b;
 const B=f(N**3n,10n**160n*L),D=f(2n+a,2n);
 guard(N/L>=64n&&2n*h<=N/4n,"dim");
 const alpha=times(f(13n,20n),upRoot(B));
 const z=times(f(698n,25n),times(B,upRoot(D)));
 const deficit=times(f(22n),B);
 guard(gt(f(1n),deficit),"bare positive");
 const trace=plus(times(f(14n,5n*L),plus(f(1n),neg(deficit))),
                   neg(plus(times(f(58n,5n),times(alpha,z)),times(f(11n,4n),times(z,z)))));
 const ref=plus(upRoot(plus(f(2n,3n*L*h),f(1n,5n*h*h))),upRoot(f(1n,20n*h*h)));
 guard(gt(trace,traceTarget)&&gt(refTarget,ref)&&gt(plus(trace,neg(ref)),gapTarget),"comparison "+a);
 return {a:String(a),j:String(N/L)};
}
const rows=[
 verify(175n,5n,50000n,f(518n,10000n),f(1n,1000n),f(5n,100n)),
 verify(176n,11n,50000n,f(4552n,10000000n),f(9n,100000n),f(35n,100000n)),
];
for(let a=177n;a<=196n;a++){
 const b=9n*a-1574n,L=2n**b;
 rows.push(verify(a,b,8n*L,f(4n,5n*L),f(1n,3n*L),f(2n,5n*L)));
}
return rows;
})();
const fullCircumference = (() => {
function guard(b,label){if(!b)throw Error(label);}
const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a;};
function frac(a,b){const g=gcd(a,b);return [a/g,b/g];}
function plus([a,b],[c,d]){return frac(a*d+b*c,b*d);}
function sqrtUp(n){let a=0n,b=1n;while(b*b<n)b*=2n;while(b-a>1n){const m=(a+b)/2n;if(m*m>=n)b=m;else a=m;}return b;}
function R4(b){const j=Math.abs(b);return j===0?4:j===1?2:j===7?-2:[6,8].includes(j)?-1:0;}
function idx(a,b){return ((a%8+8)%8)*4+(b%4+4)%4;}
const den=20000000n,p=Array(32).fill(0n);
let massTotal=0n,labels=0;const groups=new Map();
for(let l=-1;l<=1;l++)for(let k=-9;k<=9;k++){
 const x=l===0?2000*Number(Math.abs(k)===7)+100*(R4(k)-(k===0?4:0)):-3*R4(k);
 const y=l===0?-5*(R4(k-1)-R4(k+1)):-4*l*R4(k);
 if(!x&&!y)continue;
 const m=sqrtUp(BigInt(x*x+y*y)*10n**6n);
 p[idx(l,k)]+=3n*m;
 p[idx(3*l+4*k,2*l+3*k)]+=3n*m;
 const tag=l===0&&Math.abs(k)===7?"peak "+k:String(l*l-2*k*k);
 groups.set(tag,(groups.get(tag)??0n)+m);
 massTotal+=m;labels++;
}
guard(labels===32&&massTotal===4603992n,"literal mass");
guard(2n**265n*5n<3n*10n**80n,"time cap");
guard(5n*p.reduce((a,b)=>a+b,0n)<7n*den,"tail mass");
let cur=Array(32).fill(0n);cur[0]=1n;
let out=[0n,1n],fac=1n;
for(let j=1;j<=8;j++){
 const next=Array(32).fill(0n);
 for(let u=0;u<32;u++)if(cur[u])for(let v=0;v<32;v++)if(p[v]){
   const w=idx(Math.floor(u/4)+Math.floor(v/4),u%4+v%4);
   next[w]+=cur[u]*p[v];
 }
 cur=next;fac*=BigInt(j);
 out=plus(out,[cur[0],den**BigInt(j)*fac]);
}
out=plus(out,[7n**9n*50n,5n**9n*362880n*43n]);
guard(10n*out[0]<3n*out[1],"trace error below 0.3");
guard(28n*28n<32n*25n&&52n*10000n<15n*187n**2n&&10000n<5n*45n**2n,"reference and bare brackets");
const lin=[...groups.values()].reduce((a,b)=>a+b*b,0n);
guard(lin===6728601176024n&&400n*lin<169n*4000000n**2n,"linear coefficient");
guard(16n*massTotal*massTotal<22n*4000000n**2n,"quadratic filter");
const tau2=10n**160n;
guard(25n*698n**2n*2n**(6n*175n)*177n>196n*25n**2n*2n*tau2**2n,"Z>14/5");
return {labels,massTotal:String(massTotal),relativeErrorUpper:Number(out[0])/Number(out[1])};
})();
console.log({count: filteredRows.length, fullCircumference});
