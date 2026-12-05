// Exact modular check of unequal x/y dirty group chain counts with mixed full- and baseline-gap transfer matrices.

const p0=1009,n=3,L=2;
const md=x=>((x%p0)+p0)%p0;
function pow(x,k){let a=1;for(;k;k>>=1,x=md(x*x))if(k&1)a=md(a*x);return a}
const inv=x=>pow(x,p0-2);
const seq=n=>Array.from({length:n},(_,i)=>i);
const matrix=f=>seq(n).map(i=>seq(n).map(j=>md(f(i,j))));
const I=matrix((i,j)=>+(i===j));
const Z=matrix(()=>0);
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
function* sizeProfiles(m,p){for(let a=0;a<=(m-p*L)/(L+1);a++)for(let q of comps(a,p,0))yield q.map(x=>L-1+x*(L+1))}
function cyc(o){let q=[];for(let i=0;i<o.length;i++)q[o[i]]=o[(i+1)%o.length];return q}
function cycles(pm){let seen={},out=[];for(let i=0;i<pm.length;i++)if(!seen[i]){let c=[],j=i;do{c.push(j);seen[j]=true;j=pm[j];}while(j!==i);out.push(c)}return out}
const conv=(p,q)=>{let o=Array(p.length+q.length-1).fill(0);for(let i of seq(p.length))for(let j of seq(q.length))o[i+j]=md(o[i+j]+p[i]*q[j]);return o};
const choose=(n,k)=>{let r=1;for(let i=1;i<=k;i++)r=r*(n-i+1)/i;return r};
const f=r=>seq(r+1).map(j=>md((-1)**j*(choose(r,j)-(j===r?1:0))));
const weight=cs=>md(cs.map(a=>f(a.length)).reduce(conv,[1]).reduce((s,x,i)=>s+x*inv(i+1),0));
const A=(M,s,t)=>md(seq(n).reduce((r,b)=>r+md(seq(n).reduce((r,e)=>r+md(M[b][e]*u(s)[b][b]*u(t)[e][e]),0)),0));
const B=(M,s,t)=>md(seq(n).reduce((r,b)=>r+md(seq(n).reduce((r,e)=>r+md(M[b][e]*u(s)[e][b]*u(t)[b][e]),0)),0));
function old(m){
 let ans=0,gct=0;
 for(let p=2;p<=Math.floor(m/L);p++){
  let alpha=cyc(seq(p)),sg=md((-1)**p*pow(inv(n),p-1));
  for(let pr of perms(seq(p).slice(1))){
   let beta=cyc([0,...pr]);
   for(let ns of sizeProfiles(m,p)){
    let work=m-ns.reduce((x,y)=>x+y,0);
    for(let gx of comps(work,p,1))for(let gy of comps(work,p,1)){
      let ok=true;let mr=0;
      for(let i=0;i<p;i++){
       let common=alpha[i]===beta[i], seam=common&&gx[i]===2&&gy[i]===2;
       let elig=gx[i]>=2&&gy[i]>=2&&!seam;
       if(common&&gx[i]===1&&gy[i]===1||i>0&&elig){ok=false;break}
       if(i===0&&elig)mr=1;
      }
      if(!ok)continue;
      if(alpha.every((x,i)=>x===beta[i]&&gx[i]===gy[i]))continue;
      gct++;
      let a=0;
      for(let b of tuples(n,p)){
       let pr=1;
       for(let i=1;i<p;i++)pr=md(pr*u(gx[i]-gy[i])[b[beta[i]]][b[alpha[i]]]);
       for(let e=0;e<n;e++)for(let h=0;h<=mr;h++){
        let y=md(ep[ns[0]+h][b[0]][e]*up[gx[0]-h][e][b[alpha[0]]]*up[gy[0]-h][e][b[beta[0]]]);
        a=md(a+pr*y*(1-2*h));
       }
      }
      ans=md(ans+sg*a);
    }
   }
  }
 }
 return [ans,gct];
}
function fromShortened(m){
 let ans=0,gct=0;
 for(let q=1;(q+1)*L<=m;q++){
  let sg=md((-1)**(q+1)*pow(inv(n),q)*inv(q));
  for(let sigma of perms(seq(q))){
   let cs=cycles(sigma),cw=weight(cs);if(!cw)continue;
   for(let a of seq(q))for(let b of seq(q)){
    let ia=cs.findIndex(c=>c.includes(a)),ib=cs.findIndex(c=>c.includes(b));
    let idx=q,ca=cs[ia],cb=cs[ib];
    for(let n0=L-1;n0<=m-(q+1)*(L-1)-(q+1)+L-1;n0+=L+1){
     let work=m-n0-q*(L-1);
     for(let gx of comps(work,q+1,1))for(let gy of comps(work,q+1,1)){
      let ds=gx.map((x,i)=>x-gy[i]);let ok=true;
      for(let z=0;z<q;z++){
       if(Math.min(gx[z],gy[z])!==1){ok=false;break}
       if(ds[z]===0&&(a===b&&z===a || z!==a&&z!==b&&sigma[z]===z)){ok=false;break}
      }
      if(!ok)continue;
      gct++;
      let pref=1;
      for(let cc=0;cc<cs.length;cc++)if(cc!==ia&&cc!==ib)pref=md(pref*tr(u(cs[cc].reduce((s,j)=>s+ds[j],0))));
      let val=0;
      for(let sh=0;sh<=+(gx[idx]>=2&&gy[idx]>=2);sh++){
       let ex=gx[idx]-sh,ey=gy[idx]-sh,epm=ep[n0+sh], vv;
       if(ia!==ib){
        vv=B(epm,ca.reduce((s,j)=>s+ds[j],ex),cb.reduce((s,j)=>s+ds[j],-ey));
       }else if(a===b){
        vv=A(epm,ds[a],ca.reduce((s,j)=>s+ds[j],ex-ey-ds[a]));
       }else{
        let d=0;for(let i=sigma[a];i!==b;i=sigma[i])d+=ds[i];
        vv=A(epm,ca.reduce((s,j)=>s+ds[j],-d),d+ex-ey);
       }
       val=md(val+(1-2*sh)*vv);
      }
      ans=md(ans+sg*cw*pref*val);
     }
    }
   }
  }
 }
 return [ans,gct];
}

function chooseSets(p,r){let out=[];for(let mask=0;mask<2**p;mask++){let a=seq(p).filter(j=>(mask>>j)&1);if(a.length===r)out.push(a)}return out}
const fac=q=>seq(q).reduce((s,i)=>md(s*(i+1)),1);
function evalLinks(al,be,Eset,gx,gy,epn,eligible){
 let p=al.length, e0=Eset[0], ans=0;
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
function oldAll(m,R){
 let ans=0,gct=0, eligCount=0,seamCount=0;
 for(let p=R+1;p<=Math.floor(m/L);p++){
  let alpha=cyc(seq(p)),sg=md((-1)**p*pow(inv(n),p-R)*inv(p));
  for(let pr of perms(seq(p).slice(1))){
   let beta=cyc([0,...pr]);
   for(let Es of chooseSets(p,R)){
    let eset=new Set(Es);
    for(let ns of sizeProfiles(m,p)){
     let work=m-ns.reduce((x,y)=>x+y,0);
     for(let gx of comps(work,p,1))for(let gy of comps(work,p,1)){
      let ok=true;let el=[],anyJcontact=false;let ss=0;
      for(let i=0;i<p;i++){
       let common=alpha[i]===beta[i], seam=common&&gx[i]===2&&gy[i]===2;
       let elig=gx[i]>=2&&gy[i]>=2&&!seam;
       if(common&&gx[i]===1&&gy[i]===1 || !eset.has(i)&&elig){ok=false;break}
       if(eset.has(i)){el.push(elig);if(seam)ss++;}
       else if(!seam)anyJcontact=true;
      }
      if(!ok||!anyJcontact)continue;
      gct++;eligCount+=el.filter(Boolean).length;seamCount+=ss;
      ans=md(ans+sg*evalLinks(alpha,beta,Es,gx,gy,Es.map(i=>ns[i]),el));
     }
    }
   }
  }
 }
 return [ans,gct,eligCount,seamCount];
}
function* wingProf(m,r,C){
 for(let chi of comps(C,r,0)){
   const fn=function* (i){
     if(i===r){yield [0,1,[]];return;}
     let c=chi[i], v=c+1;
     for(let a=0;a*3<=m;a++)for(let b=0;b<=v;b++)for(let [dur,coef,es] of fn(i+1)){
       let k=a*(L+1)+b;
       if(dur+k<=m)yield[dur+k,md(coef*md((-1)**b*choose(c+a,a)*choose(v,b))),[v*(L-1)+c+k,...es]];
     }
   };
   for(let [dur,coef,es] of fn(0))yield[C*L+dur,coef,es];
 }
}
function dressed(m,R){
 let ans=0,gct=0,chainTerms=0,blankCommon=0;
 for(let q=1;q<=Math.floor(m/L)-R;q++)for(let r=1;r<=R;r++){
  let C=R-r,p=q+r,Es=seq(p).slice(q),sg=md((-1)**p*pow(inv(n),q)*inv(q)*inv(fac(r)));
  for(let pa of perms(seq(p).slice(1))){
   if(pa.filter(j=>j<q).some((j,i)=>j!==i+1))continue;
   const al=cyc([0,...pa]);
   for(let pb of perms(seq(p).slice(1))){
    const be=cyc([0,...pb]);
    for(let [dur,coef,es] of wingProf(m-(q+r)*L,r,C)){
     let work=m-(q+r)*(L-1)-dur;
     for(let gx of comps(work,p,1))for(let gy of comps(work,p,1)){
      let ok=true;let bc=0;
      for(let j=0;j<q;j++){
       if(Math.min(gx[j],gy[j])>1 || al[j]===be[j] && al[j]<q && gx[j]===1 && gy[j]===1){ok=false;break}
       if(al[j]===be[j]&&al[j]>=q&&gx[j]===1&&gy[j]===1)bc++;
      }
      if(!ok)continue;
      gct++;if(C)chainTerms++;blankCommon+=bc;
      ans=md(ans+sg*coef*evalLinks(al,be,Es,gx,gy,es,Array(r).fill(false)));
     }
    }
   }
  }
 }
 return [ans,gct,chainTerms,blankCommon];
}
const testAll=[];
for(let R of [2,3])for(let m=2*(R+1);m<=10;m++){
 let a=oldAll(m,R),b=dressed(m,R); if(a[0]!==b[0])throw Error('all E mismatch '+[m,R,a,b]);testAll.push([m,R,a,b]);
}

const addM=(a,b)=>matrix((i,j)=>a[i][j]+b[i][j]);
const sclM=(a,c)=>matrix((i,j)=>a[i][j]*c);
function iMat(a){
 let q=a.map((r,i)=>r.concat(I[i]));
 for(let i=0;i<n;i++){let k=i;while(!q[k][i])k++;[q[i],q[k]]=[q[k],q[i]];
  q[i]=q[i].map(u=>md(u*inv(q[i][i])));
  for(let j=0;j<n;j++)if(j!==i){let h=q[j][i];q[j]=q[j].map((v,c)=>md(v-h*q[i][c]));}
 }
 return q.map(r=>r.slice(n));
}
function chains(q,r){let out=[];for(let pr of perms(seq(r)))for(let sz of comps(r,q,0)){
 let cur=0;out.push(sz.map(k=>{let a=pr.slice(cur,cur+k);cur+=k;return a;}));
 }return out;}
function checkLiveDet(q,r,b,e,V){
 const XX=4, YY=7, K=md(1-V);
 const Ax=MM(U,iMat(addM(I,sclM(U,-XX)))),Ay=MM(st(U),iMat(addM(I,sclM(st(U),-YY))));
 const GG=sclM(MM(iMat(addM(I,sclM(U,-XX))),iMat(addM(I,sclM(st(U),-YY)))),1-XX*YY);
 const marksX=seq(r).map(i=>MM(matrix((u,v)=>+(u===b[i]&&v===e[i])),Ax));
 const marksY=seq(r).map(i=>MM(Ay,matrix((u,v)=>+(u===e[i]&&v===b[i]))));
 const Q=2**(2*r),mf=Q-1;
 function timesM(A,B){
  let a=Array(Q).fill(null), us=A.flatMap((x,m)=>x?[m]:[]),vs=B.flatMap((x,m)=>x?[m]:[]);
  for(let u of us)for(let v of vs)if(!(u&v)){
    let m=u|v, p=MM(A[u],B[v]);a[m]=a[m]?addM(a[m],p):p;
  }return a;
 }
 function timesP(A,B){
  let a=Array(Q).fill(0);
  for(let u=0;u<Q;u++)if(A[u])for(let v=0;v<Q;v++)if(B[v]&&!(u&v))a[u|v]=md(a[u|v]+A[u]*B[v]);
  return a;
 }
 const EK=Array(Q).fill(null),EY=Array(Q).fill(null);
 EK[0]=EY[0]=I;
 for(let a=1;a<2**r;a++){
  let ap=Z, bp=Z;
  for(let j=0;j<r;j++)if((a>>j)&1){
   ap=addM(ap,MM(EK[a^(1<<j)],marksX[j]));
   bp=addM(bp,MM(EY[(a^(1<<j))<<r],marksY[j]));
  }
  EK[a]=ap; EY[a<<r]=bp;
 }
 const diag=Array(Q).fill(null);diag[0]=GG;
 const ph=timesM(timesM(EY,diag),EK);
 const coeff=[Array(Q).fill(0)];coeff[0][0]=1;
 const traces=[null];let gu=diag;gu=Array(Q).fill(null);gu[0]=I;
 for(let d=1;d<=q;d++){
  gu=timesM(gu,ph);traces[d]=gu.map(x=>x?tr(x):0);
 }
 traces[1][0]=md(traces[1][0]-n);
 for(let i=1;i<=q;i++){
  let a=Array(Q).fill(0);
  for(let j=1;j<=i;j++){
   let c=timesP(traces[j],coeff[i-j]), f=md((pow(K,j)-pow(md(-V),j))*inv(i));
   for(let h of seq(Q))a[h]=md(a[h]+f*c[h]);
  } coeff.push(a);
 }
 function chainMatrix(rr,ty){
  let a=I;
  if(ty)for(let j of rr.slice().reverse())a=MM(a,marksY[j]);
  else for(let j of rr)a=MM(a,marksX[j]);
  return a;
 }
 const all=chains(q,r);
 const axs=all.map(ar=>ar.map(rr=>chainMatrix(rr,false)));
 const ays=all.map(ar=>ar.map(rr=>chainMatrix(rr,true)));
 const alt=addM(addM(MM(Ay,U),MM(st(U),Ax)),sclM(I,-1));
 let direct=0, cnt=0;
 for(let pi of perms(seq(q))){
  let cs=cycles(pi), f=cs.reduce((s,c)=>md(s*md(pow(K,c.length)-pow(md(-V),c.length))),1);
  for(let aa of seq(all.length))for(let bb of seq(all.length)){
   let links=seq(q).map(j=>MM(MM(ays[bb][j],alt),axs[aa][j]));
   let prod=f;
   for(let c of cs){
     let a=I;for(let tail of c)a=MM(a,links[pi[tail]]);
     let value=tr(a);
     if(c.length===1 && !all[aa][c[0]].length && !all[bb][c[0]].length)value=md(value-n);
     prod=md(prod*value);
   }
   direct=md(direct+prod);cnt++;
  }
 }
 direct=md(direct*inv(fac(q)));
 if(direct!==coeff[q][mf])throw Error('live determinant mismatch '+[q,r,direct,coeff[q][mf],V]);
 return [q,r,direct,cnt];
}

function checkCompound(q,xx,yy,V){
 const XX=4, YY=7, K=md(1-V),rx=xx.length,ry=yy.length;
 const Ax=MM(U,iMat(addM(I,sclM(U,-XX)))),Ay=MM(st(U),iMat(addM(I,sclM(st(U),-YY))));
 const GG=sclM(MM(iMat(addM(I,sclM(U,-XX))),iMat(addM(I,sclM(st(U),-YY)))),1-XX*YY);
 const marksX=xx.map(([b,e,full])=>sclM(MM(matrix((u,v)=>+(u===b&&v===e)),Ax),full?XX:1));
 const marksY=yy.map(([b,e,full])=>sclM(MM(Ay,matrix((u,v)=>+(u===e&&v===b))),full?YY:1));
 const Q=2**(rx+ry),mf=Q-1;
 function timesM(A,B){
  let a=Array(Q).fill(null), us=A.flatMap((x,m)=>x?[m]:[]),vs=B.flatMap((x,m)=>x?[m]:[]);
  for(let u of us)for(let v of vs)if(!(u&v)){
    let m=u|v, p=MM(A[u],B[v]);a[m]=a[m]?addM(a[m],p):p;
  }return a;
 }
 function timesP(A,B){
  let a=Array(Q).fill(0);
  for(let u=0;u<Q;u++)if(A[u])for(let v=0;v<Q;v++)if(B[v]&&!(u&v))a[u|v]=md(a[u|v]+A[u]*B[v]);
  return a;
 }
 const EK=Array(Q).fill(null),EY=Array(Q).fill(null);
 EK[0]=EY[0]=I;
 for(let a=1;a<2**rx;a++){
  let ap=Z;for(let j=0;j<rx;j++)if((a>>j)&1)ap=addM(ap,MM(EK[a^(1<<j)],marksX[j]));
  EK[a]=ap;
 }
 for(let a=1;a<2**ry;a++){
  let bp=Z;for(let j=0;j<ry;j++)if((a>>j)&1)bp=addM(bp,MM(EY[(a^(1<<j))<<rx],marksY[j]));
  EY[a<<rx]=bp;
 }
 const diag=Array(Q).fill(null);diag[0]=GG;
 const ph=timesM(timesM(EY,diag),EK);
 const coeff=[Array(Q).fill(0)];coeff[0][0]=1;
 const traces=[null];let gu=Array(Q).fill(null);gu[0]=I;
 for(let d=1;d<=q;d++){
  gu=timesM(gu,ph);traces[d]=gu.map(x=>x?tr(x):0);
 }
 for(let i=1;i<=q;i++){
  let a=Array(Q).fill(0);
  for(let j=1;j<=i;j++){
   let c=timesP(traces[j],coeff[i-j]), f=md((pow(K,j)-pow(md(-V),j))*inv(i));
   for(let h of seq(Q))a[h]=md(a[h]+f*c[h]);
  } coeff.push(a);
 }
 function chainMatrix(rr,ty){
  let a=I;
  if(ty)for(let j of rr.slice().reverse())a=MM(a,marksY[j]);
  else for(let j of rr)a=MM(a,marksX[j]);
  return a;
 }
 const axall=chains(q,rx),ayall=chains(q,ry);
 const axs=axall.map(ar=>ar.map(rr=>chainMatrix(rr,false)));
 const ays=ayall.map(ar=>ar.map(rr=>chainMatrix(rr,true)));
 const alt=addM(addM(MM(Ay,U),MM(st(U),Ax)),sclM(I,-1));
 let direct=0, cnt=0;
 for(let pi of perms(seq(q))){
  let cs=cycles(pi), f=cs.reduce((s,c)=>md(s*md(pow(K,c.length)-pow(md(-V),c.length))),1);
  for(let aa of seq(axall.length))for(let bb of seq(ayall.length)){
   let links=seq(q).map(j=>MM(MM(ays[bb][j],alt),axs[aa][j]));
   let prod=f;
   for(let c of cs){
     let a=I;for(let tail of c)a=MM(a,links[pi[tail]]);
     prod=md(prod*tr(a));
   }
   direct=md(direct+prod);cnt++;
  }
 }
 direct=md(direct*inv(fac(q)));
 if(direct!==coeff[q][mf])throw Error('dirty compound determinant mismatch '+[q,rx,ry,direct,coeff[q][mf],V]);
 return [q,rx,ry,direct,cnt];
}
const comp=[];
for(let q of [1,2,3])for(let [rx,ry] of [[1,3],[2,1],[3,2],[2,3]])for(let k of [1,2,3]){
 let x=seq(rx).map(i=>[(2*i+k)%n,(i+k)%n,i%2===0]),y=seq(ry).map(i=>[(i+k)%n,(2*i+k)%n,(i+k)%2===0]);
 comp.push(checkCompound(q,x,y,71*k));
}

console.log(JSON.stringify(comp,null,2));
