"use strict";
// Tiny exact finite-field Weyl/tensor checks, no native matrix or production.
const ck=(b,m)=>{if(!b)throw Error(m)};
const P=1009,n=3;
const mod=(a,p=P)=>(a%p+p)%p;
function pow(x,k,p=P){let r=1;while(k){if(k&1)r=r*x%p;x=x*x%p;k>>=1;}return r;}
let zeta=1;for(let x=2;zeta===1;x++)zeta=pow(x,(P-1)/n);
ck(pow(zeta,n)===1 && zeta!==1,"exact cubic root");
const inv=x=>pow(x,P-2);
const tr=X=>mod(X.reduce((a,r,i)=>a+r[i],0));
const mm=(X,Y)=>{const a=X.length,b=Y[0].length,C=Array.from({length:a},()=>Array(b).fill(0));
 for(let i=0;i<a;i++)for(let k=0;k<Y.length;k++)if(X[i][k])for(let j=0;j<b;j++)if(Y[k][j])
   C[i][j]=(C[i][j]+X[i][k]*Y[k][j])%P;
 return C;
};
const eq=(a,b)=>a.length===b.length&&a.every((x,j)=>x===b[j]);
const add=(A,B,k=1)=>A.map((a,i)=>a.map((v,j)=>mod(v+k*B[i][j])));
const eye=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>i===j?1:0));
const mat=(d)=>Array.from({length:d},()=>Array(d).fill(0));
const ix=(a,b,c,d)=>( (a*n+b)*n+c)*n+d;
const un=i=>[Math.floor(i/n**3),Math.floor(i/n**2)%n,Math.floor(i/n)%n,i%n];
const F=(u,v,x)=>{const x1=2*x%n;return[mod(x1+u,n),mod(v*(x1+2*u),n)];};
const alphabet=[[0,0],[1,1],[2,1],[1,2]];
const weights=[1,2,3,4].map(t=>t*inv(10)%P);
const d=n**4;
function superterm(tup){
 const V=mat(d);
 for(let i=0;i<d;i++){
  const xs=un(i), ys=tup.map((k,r)=>F(alphabet[k][0],alphabet[k][1],xs[r]));
  V[ix(...ys.map(v=>v[0]))][i]=pow(zeta,mod(ys[0][1]+ys[1][1]-ys[2][1]-ys[3][1],n));
 }
 return V;
}
let D0=mat(d), Dswap=mat(d), E=mat(d);
for(let i=0;i<alphabet.length;i++)for(let j=0;j<alphabet.length;j++){
 const p=weights[i]*weights[j]%P, X=superterm([i,j,i,j]),Y=superterm([i,j,j,i]);
 D0=add(D0,X,p);Dswap=add(Dswap,Y,p);if(i===j)E=add(E,X,p);
}
const S=mat(d),R=mat(d);
for(let i=0;i<d;i++){let [a,b,c,e]=un(i);S[ix(a,b,e,c)][i]=1;R[ix(b,a,e,c)][i]=1;}
const same=(A,B)=>A.every((r,i)=>eq(r,B[i]));
ck(same(mm(mm(S,D0),S),Dswap),"lower swap correctly places the two factors");
ck(same(mm(R,D0),mm(D0,R))&&same(mm(S,E),mm(E,S)),"swap seams intertwine");
const direct=add(D0,E,-1),exchange=add(Dswap,E,-1);
const wt=(x)=>x.reduce((s,j)=>s*weights[j]%P,1);
function traceWord(x,sgn){
 let r=0;
 for(let j=0;j<n;j++){
  let v=j,ph=0;
  for(let t=x.length-1;t>=0;t--){
   let out=F(...alphabet[x[t]],v);
   v=out[0];ph+=out[1];
  }
  if(v===j) r=mod(r+pow(zeta,mod(sgn*ph,n)));
 }
 return r;
}
let checks=0,loops=0;
for(let g=1;g<=3;g++)for(let zeroL=1;zeroL<=4;zeroL++){
 const m=2*g,out=Array(g+1).fill(0),x=Array(m).fill(0);
 function rigid(x){
  for(let t=0;t<m;t++){let cnt=0;while(cnt<zeroL&&x[(t+cnt)%m]===0)cnt++;if(cnt===zeroL)return false;}
  return true;
 }
 function walk(i){
  if(i<m){for(x[i]=0;x[i]<alphabet.length;x[i]++)walk(i+1);return;}
  if(x.slice(0,g).some((j,t)=>j===x[t+g]))return;
  for(let s=0;s<(1<<g);s++){
   const y=x.slice();
   let h=0;
   for(let j=0;j<g;j++)if(s&(1<<j)){[y[j],y[j+g]]=[y[j+g],y[j]];h++;}
   if(zeroL<=m&&(!rigid(x)||!rigid(y)))continue;
   out[h]=mod(out[h]+mod(wt(x)*traceWord(x,1))*traceWord(y,-1));
   loops++;
  }
 }
 walk(0);
 // Independently enumerate local tensor choices and apply seam.
 const cross=Array(g+1).fill(0),D=Array.from({length:g},()=>[0,0,0,0]);
 const rs=Array.from({length:d},(_,i)=>{const [a,b,c,e]=un(i);return ix(b,a,e,c)});
 function records(t,h,perm,amp){
  if(t===g){
   const a=[],b=[];for(let j=0;j<g;j++){a.push(D[j][0]);b.push(D[j][2]);}
   for(let j=0;j<g;j++){a.push(D[j][1]);b.push(D[j][3]);}
   if(zeroL<=m&&(!rigid(a)||!rigid(b)))return;
   let value=0;for(let i=0;i<d;i++)if(rs[perm[i]]===i)value=(value+amp[i])%P;
   cross[h]=mod(cross[h]+value);
   return;
  }
  for(let i=0;i<alphabet.length;i++)for(let j=0;j<alphabet.length;j++)if(i!==j){
   const p=weights[i]*weights[j]%P;
   for(let v=0;v<=1;v++){
    D[t]=v?[i,j,j,i]:[i,j,i,j];
    const perm1=[],amp1=[];
    for(let i=0;i<d;i++){
     const xs=un(i),ys=D[t].map((k,r)=>F(alphabet[k][0],alphabet[k][1],xs[r]));
     const to=ix(...ys.map(v=>v[0])),phase=mod(ys[0][1]+ys[1][1]-ys[2][1]-ys[3][1],n);
     perm1[i]=perm[to];amp1[i]=mod(p*pow(zeta,phase)*amp[to]);
    }
    records(t+1,h+v,perm1,amp1);
   }
  }
 }
 records(0,0,Array.from({length:d},(_,i)=>i),Array(d).fill(1));
 ck(eq(out,cross),"direct chronological folded traces exact, including rigid and marker");
 checks++;
 if(zeroL>m){
  for(let z=0;z<4;z++){
   const C=add(direct,exchange,z);let X=eye(d);for(let i=0;i<g;i++)X=mm(X,C);
   const from=out.reduce((s,v,h)=>mod(s+v*pow(z,h)),0);
   ck(from===tr(mm(R,X)),"coefficient marker and exact bare seam");
  }
 }
}

function gcf(x,y){if(x<0n)x=-x;while(y)[x,y]=[y,x%y];return x;}
function ff(x,y=1n){x=BigInt(x);y=BigInt(y);const g=gcf(x,y);return[x/g,y/g];}
const fa=([x,y],[u,v])=>ff(x*v+y*u,y*v),fm=([x,y],[u,v])=>ff(x*u,y*v);
const fp=([x,y],k)=>ff(x**BigInt(k),y**BigInt(k));
const fl=([x,y],[u,v])=>x*v<y*u;
function fac(k){let r=1n;while(k)r*=BigInt(k--);return r;}
function bin(k,j){return fac(k)/(fac(j)*fac(k-j));}
let total=ff(0),last=ff(0);
for(let ell=1;ell<=8;ell++){
 let X=ff(0),Y=ff(0),w=ell-1;
 for(let j=0;j<=w;j++){
  const term=fm(ff((j%2?-1n:1n)*2n*bin(w,j),2*j+1),fp(ff(1,4),w+j+1));
  X=fa(X,term);
 }
 const n=2*ell+1;
 for(let j=0;2*j<=n;j++){
  const moment=ff(64n,BigInt(2*j+1)*BigInt(2*j+2)*BigInt(2*j+3)*4n**BigInt(2*j+1));
  const term=fm(fm(ff(bin(n,2*j)),fp(ff(3,2),n-2*j)),moment);
  Y=fa(Y,term);
 }
 last=fm(fm(X,Y),ff(1n,4n*2n**BigInt(2*ell)*fac(ell-1)*fac(ell)));
 if(ell===1)ck(last[0]===363n&&last[1]===1280n,"exact strict lower band scalar");
 total=fa(total,last);
}
const upper=fa(total,fm(last,ff(1,300))); // ratios after ell=8 ≤49/(256·8·9)<1/376
ck(fl(ff(30264666925129n,10n**14n),total)&&fl(upper,ff(30264666925132n,10n**14n)),"band scalar rational interval");
console.log("PASS exact Weyl phases, relative lower/simultaneous swaps, tie subtraction, direct rigid folds",checks,loops);
console.log("PASS exact rational signed band scalar strictly (0.30264666925129,0.30264666925132).");
