// Exact BigInt canonical equality coefficients at d<=3 and Borel factorial reweight.

function ufind(parent,x){while(parent[x]!==x)x=parent[x];return x;}
function merge(par,a,b){let r=ufind(par,a),s=ufind(par,b);if(r!==s)par[Math.max(r,s)]=Math.min(r,s);}
function mkKey(par){return par.map((_,x)=>String.fromCharCode(65+ufind(par,x))).join("");}
function form(m,pairs){let p=Array.from({length:2*m},(_,i)=>i);for(let [x,y] of pairs)merge(p,x,m+y);return mkKey(p)}
function join(a,b){let p=Array.from({length:a.length},(_,i)=>i);for(let i=0;i<a.length;i++){merge(p,i,a.charCodeAt(i)-65);merge(p,i,b.charCodeAt(i)-65);}return mkKey(p);}
function dKey(g){let c={};for(let x of g)c[x]=(c[x]||0)+1;return Object.values(c).reduce((s,c)=>s+Math.max(0,c-2),0);}
function add(out,k,v){let x=(out.get(k)||0n)+v;if(x)out.set(k,x);else out.delete(k);}
function starts(m,L,delta,i){return Array.from({length:L},(_,h)=>[(i+h)%m,(i+h+delta)%m]);}
function raw(m,L,T){
 let z=new Map([[form(m,[]),1n]]);
 for(let d=0;d<m;d++)for(let i=0;i<m;i++){
  let e=form(m,starts(m,L,d,i));
  let r=new Map(z);
  for(let [g,c] of z){let h=join(g,e);if(dKey(h)<=T)add(r,h,-c);}
  z=r;
 }return z;
}
function psi(s,L){return s===0?0n:s%L===0?-1n:s>=L+1&&(s-1)%L===0?1n:0n;}
function subBeta(s,L){
 let s0=[1n];for(let j=1;j<=s;j++){
  let a=0n;for(let t=L;t<=j;t++)a+=psi(t,L)*s0[j-t];
  s0.push(a);
 }return s0[s];
}
function psiShift(m,L,d){
 let out=new Map;
 for(let S=0;S<(1<<m);S++){
   let c=1n;
   if(S===(1<<m)-1)c=BigInt(-1+(m%(L+1)===0?L+1:0));
   else for(let j=0;j<m;j++)if((S>>j)&1&&!((S>>((j+m-1)%m))&1)){
     let k=1;while((S>>((j+k)%m))&1)k++;
     c*=subBeta(k,L);
   }
   if(c===0n)continue;
   let ar=[];for(let j=0;j<m;j++)if((S>>j)&1)ar.push([j,(j+d)%m]);
   add(out,form(m,ar),c);
 }return out;
}
function cooked(m,L,T){
 let z=new Map([[form(m,[]),1n]]);
 for(let d=0;d<m;d++){
  let q=psiShift(m,L,d),r=new Map;
  for(let [g,v] of z)for(let [h,w] of q){let key=join(g,h);if(dKey(key)<=T)add(r,key,v*w);}
  z=r;
 }return z;
}
const checks=[];
for(let m=3;m<=6;m++)for(let L of [2,3]){
 let x=raw(m,L,3),y=cooked(m,L,3);
 if(x.size!==y.size||Array.from(x).some(([g,w])=>y.get(g)!==w))throw Error('canonical graph disagreement '+[m,L,x.size,y.size]);
 let a=[0,0,0,0];for(let [g,w] of x)a[dKey(g)]++;
 checks.push([m,L,...a]);
}
function fac(n){let a=1n;for(let j=2n;j<=BigInt(n);j++)a*=j;return a}
let c=0;
for(let q=1;q<=51;q++)for(let j=0;j<=71;j++){
 let den=fac(q-1)*fac(j), num=fac(q+j-1), cc=1n;
 for(let k=1;k<=j;k++)cc=cc*BigInt(q+k-1)/BigInt(k);
 if(num/den!==cc||num%den)throw Error('Borel moment');
 c++;
}

console.log(JSON.stringify({checks,borel:c},null,2));
