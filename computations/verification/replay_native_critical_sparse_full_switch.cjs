#!/usr/bin/env node
'use strict';
// Exact finite arithmetic fixture for TRACE-987. No asymptotic inference.
const ck=(x,msg)=>{if(!x)throw new Error(msg);};
const mat=(d,f)=>Array.from({length:d},(_,i)=>Array.from({length:d},(_,j)=>f(i,j)));
const zero=d=>mat(d,()=>0n);
const eye=d=>mat(d,(i,j)=>i===j?1n:0n);
const mul=(a,b)=>mat(a.length,(i,j)=>a[i].reduce((s,w,k)=>s+w*b[k][j],0n));
const add=(a,b)=>mat(a.length,(i,j)=>a[i][j]+b[i][j]);
const tr=a=>a.reduce((s,v,i)=>s+v[i],0n);
const M=4,D=16;
const v=Array.from({length:D},(_,i)=>[i>>3&1,i>>2&1,i>>1&1,i&1]);
const type=v.map(([a,b,c,d])=>a===c&&b===d?1:a===d&&b===c?2:0);
const b=[[3n,4n],[4n,-3n]], A=mat(D,(i,j)=>v[i].reduce((s,a,k)=>s*b[a][v[j][k]],1n));
const hit=(i,j)=>type[i]&&type[j]&&v[i][0]===v[j][0];
const S=mat(D,(i,j)=>hit(i,j)?A[i][j]:0n);
ck(v.some((_,i)=>v.some((__,j)=>hit(i,j)&&type[i]!==type[j]&&v[i][1]!==v[j][1]&&S[i][j]!==0n)),
   'fixture must contain a nonzero single-near switch');
const F=[zero(D)], G=[zero(D)];
let least=eye(D);
const pA=mat(D,(i,j)=>type[i]?0n:A[i][j]);
for(let j=1;j<=M;++j) {
 let f=mul(A,least);
 F.push(mat(D,(i,k)=>type[i]&&type[k]?f[i][k]:0n));
 G.push(j===1?mat(D,(i,k)=>F[1][i][k]-S[i][k]):F[j]);
 least=mul(least,pA);
}
const conv=(x,y)=>Array.from({length:M+1},(_,m)=>{
 let t=zero(D);
 for(let j=1;j<m;++j)t=add(t,mul(x[j],y[m-j]));
 return t;
});
const powers=[null,F], rem=[null,G];
for(let r=2;r<=M;++r){powers[r]=conv(powers[r-1],F);rem[r]=conv(rem[r-1],G);}
let rooted=0;
for(let m=1;m<=M;++m){
  const marks=Array(m+1).fill(0n), all=Array(m+1).fill(0n), w=[];
  function rec(){
    if(w.length<m){for(let i=0;i<D;++i){w.push(i);rec();w.pop();}return;}
    let c=0,s=1n,has=false;
    for(let k=0;k<m;++k){const i=w[k],j=w[(k+1)%m];s*=A[i][j];c+=Number(!!type[i]);has||=hit(i,j);}
    all[c]+=s;if(has)marks[c]+=s;
  }
  rec();
  for(let r=1;r<=m;++r){
    const t=tr(powers[r][m]),u=tr(rem[r][m]);
    ck(BigInt(m)*t===BigInt(r)*all[r],'all cyclic count');
    ck(BigInt(m)*(t-u)===BigInt(r)*marks[r],'unmeasured switched marked cyclic count');
    rooted+=2;
  }
}
// Noncommuting polynomial inner fixture F(z)=diag(z,z²)·rotation.
// Here factors are lifted to integer numerators; constant denominator is 5 per factor.
const rotate=[[3n,-4n],[4n,3n]];
const inn=[zero(2),[[rotate[0][0],rotate[0][1]],[0n,0n]],[[0n,0n],[rotate[1][0],rotate[1][1]]]];
const ip=[Array.from({length:13},(_,k)=>k===0?eye(2):zero(2))];
for(let j=1;j<=6;++j) ip.push(Array.from({length:13},(_,m)=>{
 let s=zero(2);
 for(let t=1;t<=Math.min(m,2);++t) s=add(s,mul(ip[j-1][m-t],inn[t]));
 return s;
}));
let hardy=0;
for(let c=0;c<2;++c) for(let j=0;j<=6;++j) for(let k=0;k<=6;++k){
 let s=0n;
 for(let t=0;t<=12;++t)for(let i=0;i<2;++i)s+=ip[j][t][i][c]*ip[k][t][i][c];
 ck(s===(j===k?5n**BigInt(2*j):0n),'inner vector powers');
 ++hardy;
}
// Exact near-rectangle coverage and Fourier lag length. Test partial rectangles,
// including odd terminal blocks; no numerical matrix norm is used here.
let partial=0, full=0, lagEntries=0;
for(const n of [17,21,35,41])for(const H of [2,3,5,7])for(const K of [1,3,4,9,15]){
 let cover=0;
 for(let a=0;a<n;a+=H)for(let b=0;b<n;b+=H){
  const ne=Math.min(n,a+H),me=Math.min(n,b+H);
  const lo=a-(me-1), hi=(ne-1)-b;
  const from=Math.max(lo,-K),to=Math.min(hi,K);
  let count=0;
  for(let k=a;k<ne;++k)for(let i=b;i<me;++i){
   const reconstructed=from<=k-i&&k-i<=to;
   ck(reconstructed===(Math.abs(k-i)<=K),'rectangular lag mask');
   count+=Number(reconstructed);++lagEntries;
  }
  if(count===0)continue;
  if(count===(ne-a)*(me-b))++full;
  else{ck(to-from+1<=2*H,'Dirichlet degree bound');++partial;}
  cover+=count;
 }
 let count=0;for(let i=0;i<n;++i)count+=Math.min(n-1,i+K)-Math.max(0,i-K)+1;
 ck(cover===count,'near rectangle coverage');
}
process.stdout.write(JSON.stringify({
 status:'pass', fourfold_dimension:D, exact_root_count_checks:rooted,
 noncommuting_inner_power_checks:hardy, partial_near_rectangles:partial,
 full_near_rectangles:full, exact_rectangular_lag_entries:lagEntries,
 scope:'finite exact signed bookkeeping and rectangle structure only'
})+'\n');
