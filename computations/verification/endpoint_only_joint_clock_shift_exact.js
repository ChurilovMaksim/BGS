'use strict';
// Exact clock-shift replay over F_1009 with a nonflat rational orthogonal kernel.
// No dependencies. Run: node computations/verification/endpoint_only_joint_clock_shift_exact.js
// L=2 checks the algebra; L=3 also meets the theorem's minimum strip width.
// Pure-J comparisons use the exactly integrated relative cycle weight.
// Centered comparisons keep 1, 2, or 3 original E factors and every zero-gap pattern.
// Row/column conjugation is transpose in this real rational fixture.
function runFixture(L) {
const p0=1009,n=3;
const md=x=>((x%p0)+p0)%p0;
function pow(x,k){let a=1;for(;k;k>>=1,x=md(x*x))if(k&1)a=md(a*x);return a}
const inv=x=>pow(x,p0-2);
const seq=n=>Array.from({length:n},(_,i)=>i);
const matrix=f=>seq(n).map(i=>seq(n).map(j=>md(f(i,j))));
const I=matrix((i,j)=>+(i===j));
const MM=(A,B)=>matrix((i,j)=>seq(n).reduce((s,k)=>s+A[i][k]*B[k][j],0));
const tr=A=>A.map((r,i)=>r[i]).reduce((s,x)=>md(s+x),0);
const st=A=>matrix((i,j)=>A[j][i]);
const v=[1,2,3],Q=matrix((i,j)=>I[i][j]-2*v[i]*v[j]*inv(14));
const R=[[3*inv(5),-4*inv(5),0],[4*inv(5),3*inv(5),0],[0,0,1]];
const U=MM(MM(Q,R),Q);
const E=matrix((i,j)=>U[i][j]**2-inv(n));
const powers=(A,M)=>{let o=[I];for(let i=1;i<=M;i++)o.push(MM(o[i-1],A));return o};
const up=powers(U,100),ep=powers(E,100),u=(k)=>k<0?st(up[-k]):up[k];
function* tuples(a,b){if(!b)yield [];else for(let i=0;i<a;i++)for(let q of tuples(a,b-1))yield [i,...q]}
function* perms(xs){if(!xs.length)yield [];else for(let i=0;i<xs.length;i++)for(let q of perms(xs.slice(0,i).concat(xs.slice(i+1))))yield [xs[i],...q]}
function* comps(t,k,lo){if(k===0){if(t===0)yield [];return;}for(let a=lo;a<=t-lo*(k-1);a++)for(let q of comps(t-a,k-1,lo))yield [a,...q]}
function cyc(o){let q=[];for(let i=0;i<o.length;i++)q[o[i]]=o[(i+1)%o.length];return q}
function cycles(pm){let seen={},out=[];for(let i=0;i<pm.length;i++)if(!seen[i]){let c=[],j=i;do{c.push(j);seen[j]=true;j=pm[j];}while(j!==i);out.push(c)}return out}
const conv=(p,q)=>{let o=Array(p.length+q.length-1).fill(0);for(let i of seq(p.length))for(let j of seq(q.length))o[i+j]=md(o[i+j]+p[i]*q[j]);return o};
const choose=(n,k)=>{let r=1;for(let i=1;i<=k;i++)r=r*(n-i+1)/i;return r};
const f=r=>seq(r+1).map(j=>md((-1)**j*(choose(r,j)-(j===r?1:0))));
const weight=cs=>md(cs.map(a=>f(a.length)).reduce(conv,[1]).reduce((s,x,i)=>s+x*inv(i+1),0));
function chooseSets(p,r){let out=[];for(let mask=0;mask<2**p;mask++){let a=seq(p).filter(j=>(mask>>j)&1);if(a.length===r)out.push(a)}return out}
const fac=q=>seq(q).reduce((s,i)=>md(s*(i+1)),1);
function evalLinks(al,be,Eset,gx,gy,epn,eligible){
 let p=al.length, ans=0;
 const marks=Object.fromEntries(Eset.map((j,i)=>[j,i]));
 const jtables=seq(p).map(j=>u(gx[j]-gy[j]));
 // Endpoint tables have n² distinct target pairs.
 const et=Eset.map((j,i)=>seq(n).map(b=>seq(n*n).map(c=>{let v=0;
   for(let z=0;z<n;z++)for(let h=0;h<=+(eligible?.[i]);h++){
    v=md(v+(1-2*h)*md(ep[epn[i]+h][b][z]*md(up[gx[j]-h][z][Math.floor(c/n)]*up[gy[j]-h][z][c%n])));
   }
   return v;
 })));
 for(let b of tuples(n,p)){
   let prod=1;
   for(let j=0;j<p&&prod;j++){
    let i=marks[j], a=b[al[j]], c=b[be[j]];
    prod=md(prod*(i===undefined?jtables[j][c][a]:et[i][b[j]][n*a+c]));
   }
   ans=md(ans+prod);
 }
 return ans;
}
function bareBoth(m,R,flag){
 let ans=0,count=0; const ts=L-1;
 for(let p=Math.max(R,1);p<=Math.floor(m/ts);p++){
  let al=cyc(seq(p)),pref=md((-1)**p*inv(p)*pow(inv(n),p-R));
  for(let pr of perms(seq(p).slice(1))){
   let be=cyc([0,...pr]),bi=[];for(let i=0;i<p;i++)bi[be[i]]=i;let cs=cycles(al.map(j=>bi[j]));
   for(let Es of chooseSets(p,R))for(let j=0;j*L<=m-p*ts;j++)for(let ka of comps(j,p,0))for(let eps of tuples(2,p)){
      let ns=ka.map((a,i)=>ts+a*L+eps[i]), work=m-ns.reduce((u,v)=>u+v,0);
      for(let gx of comps(work,p,flag?0:1))for(let gy of comps(work,p,flag?0:1)){
       if(gx.some((h,i)=>h===0&&gy[i]===0&&al[i]===be[i]))continue;
       let sg=(-1)**eps.reduce((u,v)=>u+v,0);
       let val=R?evalLinks(al,be,Es,gx,gy,Es.map(i=>ns[i]),Array(R).fill(false)):
         cs.reduce((a,c)=>md(a*tr(u(c.reduce((b,i)=>b+gx[i]-gy[i],0)))),1);
       ans=md(ans+pref*sg*val);count++;
      }
   }
  }
 }
 return [ans,count];
}
function comparator(m,T0){
 let ans=0;
 for(let p=1;p<=Math.floor(m/T0);p++){
  let rem=m-p*(T0-1),sg=md((-1)**p*inv(p)*pow(inv(n),p));
  for(let sig of perms(seq(p))){
   let cs=cycles(sig),w=weight(cs);if(!w)continue;
   for(let gx of comps(rem,p,1))for(let gy of comps(rem,p,1)){
    if(gx.some((x,i)=>Math.min(x,gy[i])!==1||x===1&&gy[i]===1&&sig[i]===i))continue;
    let f=cs.reduce((a,c)=>md(a*tr(u(c.reduce((b,i)=>b+gx[i]-gy[i],0)))),1);
    ans=md(ans+sg*w*f);
   }
  }
 }
 return ans;
}
function* profiles(m,r,C){
 for(let chi of comps(C,r,0)){
   const fn=function* (i){
     if(i===r){yield [0,1,[]];return;}
     let v=chi[i]+1;
     for(let a=0;a*L<=m;a++)for(let b=0;b<=v;b++)for(let [dur,coef,es] of fn(i+1)){
       let k=a*L+b;
       if(dur+k<=m)yield[dur+k,md(coef*md((-1)**b*choose(chi[i]+a,a)*choose(v,b))),[v*(L-1)+k,...es]];
     }
   };
   for(let [dur,coef,es] of fn(0))yield[C*(L-1)+dur,coef,es];
 }
}
function dressedBoth(m,R){
 let ans=0, ct=0, chainsCt=0, diffDouble=0, sameJE=0, sameEJ=0, closed=0;
 for(let q=0;q+R<=Math.floor(m/(L-1));q++)for(let r=1;r<=R;r++){
  let C=R-r,p=q+r,Es=seq(p).slice(q),sg=md((-1)**p*pow(inv(n),q)*(q?inv(q)*inv(fac(r)):inv(r)));
  const alphaList=q?perms(seq(p).slice(1)):[seq(p).slice(1)];
  for(let pa of alphaList){
   if(q&&pa.filter(j=>j<q).some((j,i)=>j!==i+1))continue;
   let al=cyc([0,...pa]);
   for(let pb of perms(seq(p).slice(1))){
    let be=cyc([0,...pb]);
    for(let [dur,coef,es] of profiles(m-p*(L-1),r,C))
    for(let ka of comps(Math.floor((m-p*(L-1)-dur)/L),q+1,0))
    for(let eps of tuples(2,q)){
      let jj=ka.slice(0,q).reduce((a,b)=>a+b,0), work=m-p*(L-1)-dur-L*jj-eps.reduce((a,b)=>a+b,0);
      for(let gx of comps(work,p,0))for(let gy of comps(work,p,0)){
       let ok=true;
       for(let j=0;j<q;j++){
        if(gx[j]&&gy[j]&&(eps[j]||Math.min(gx[j],gy[j])>1) || !gx[j]&&!gy[j]&&al[j]===be[j]&&al[j]<q){ok=false;break;}
       }
       if(!ok)continue;
       ct++;if(C)chainsCt++;
       const dz=seq(p).filter(j=>!gx[j]&&!gy[j]);
       diffDouble+=dz.filter(j=>al[j]!==be[j]).length;
       sameJE+=dz.filter(j=>j<q&&al[j]===be[j]&&al[j]>=q).length;
       sameEJ+=dz.filter(j=>j>=q&&al[j]===be[j]&&al[j]<q).length;
       ans=md(ans+sg*coef*(-1)**eps.reduce((a,b)=>a+b,0)*evalLinks(al,be,Es,gx,gy,es,Array(r).fill(false)));
      }
    }
   }
  }
 }
 for(let a=0;R*(L-1)+L*a<=m;a++)for(let b=0;b<=R;b++){
  let m1=R*(L-1)+L*a+b;if(m1!==m)continue;
  let term=md((-1)**b*choose(R+a-1,a)*choose(R,b)*inv(R)*tr(ep[m]));
  ans=md(ans+term);closed=md(closed+term);
 }
 return [ans,ct,chainsCt,diffDouble,sameJE,sameEJ,closed];
}
const bothJ=[];
for(let m=L;m<=L+4;m++){
 let a=bareBoth(m,0,1),b=bareBoth(m,0,0);let x=comparator(m,L-1),y=comparator(m,L);
 if(md(a[0]-b[0])!==md(x-y))throw Error('both clock shift '+[m,a,b,x,y]);
 bothJ.push([m,a,b,x,y]);
}
const bothE=[];
for(let m=L;m<=L+3;m++)for(let R of [1,2,3]){
 let a=bareBoth(m,R,1),b=dressedBoth(m,R);
 if(a[0]!==b[0])throw Error('both centered '+[m,R,a,b]);
 bothE.push([m,R,a,b]);
}

return {L,bothJ,bothE};
}

console.log(JSON.stringify([runFixture(2),runFixture(3)],null,2));
