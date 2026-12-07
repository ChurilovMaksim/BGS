// Node 18+. Exact planar arrangement, half-grid inequalities, triangle ownership,
// anchor equivalence versus direct all-relative-root wrap testing. No dependencies.
"use strict";
const I=[1n,0n,0n,1n],L=[3n,-4n,-2n,3n],Li=[3n,4n,2n,3n];
const MM=(a,b)=>[a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3]];
const pow=(n)=>{let a=I;for(let r=0;r<Math.abs(n);r++)a=MM(a,n<0?Li:L);return a;};
const mv=(A,z)=>[A[0]*z[0]+A[1]*z[1],A[2]*z[0]+A[3]*z[1]],abs=x=>x<0n?-x:x,sg=x=>x>0n?1:x<0n?-1:0;
const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a;}, eq=(a,b)=>a.toString()===b.toString();
const norm=p=>{let d=gcd(gcd(p[0],p[1]),p[2]);if(p[2]<0n)d=-d;return p.map(t=>t/d);};
const dot=(a,p)=>a[0]*p[0]+a[1]*p[1]+a[2]*p[2];
const cross=(p,q)=>[p[1]*q[2]-p[2]*q[1],p[2]*q[0]-p[0]*q[2],p[0]*q[1]-p[1]*q[0]];
const polyClean=P=>{let A=[];for(const v of P)if(!A.length||!eq(A.at(-1),v))A.push(v);if(A.length>1&&eq(A[0],A.at(-1)))A.pop();if(A.length<3)return [];
 let K=A.length;while(K--&&A.length>=3){let i=A.findIndex((q,i)=>dot(cross(A[(i+A.length-1)%A.length],q),A[(i+1)%A.length])===0n);if(i<0)break;A.splice(i,1);}return A.length<3?[]:A;};
function clip(P,l){const Q=[];for(let i=0;i<P.length;i++){let a=P[i],b=P[(i+1)%P.length],x=dot(l,a),y=dot(l,b);if(x<=0n)Q.push(a);if(x*y<0n)Q.push(norm(a.map((t,i)=>x*b[i]-y*t)));}return polyClean(Q);}
const lexSign=(line,n)=>sg(dot(line,[...n,1n]))||sg(line[0])||sg(line[1]);
const center=(a,M)=>(((a+M/2n)%M+M)%M)-M/2n, ct=(z,M)=>z.map(v=>center(v,M));
const count={fits:0,domainGrid:0,triangles:0,cells:0,tieOwnership:0,trueGood:0,trueBad:0,triangleTests:0,anchorMembership:0};
function one(mod,Y,B){
 const M=BigInt(mod),lo=-M/2n,hi=(M-1n)/2n;let m=0,A=I;do{A=MM(A,L);m++;if(m>500)throw Error("period");}while(!A.every((x,i)=>(x-I[i])%M===0n));
 const Y0=ct(Y.map(BigInt),M),Yt=[];for(let j=0,z=Y0;j<m;j++,z=ct(mv(L,z),M))Yt.push(z);
 const bel=[2n*lo-1n,2n*hi+1n],D=[[bel[0],bel[0],2n],[bel[1],bel[0],2n],[bel[1],bel[1],2n],[bel[0],bel[1],2n]].map(norm);
 let polys=[],lines=new Map();for(const y of Yt)for(let d=0;d<B;d++)for(let wx=-1n;wx<=1n;wx++)for(let wy=-1n;wy<=1n;wy++){
 const o=[y[0]+M*wx,y[1]+M*wy],R=[];for(const A of [I,pow(-d),pow(B-d)])for(let i=0;i<2;i++){let a=A[2*i],b=A[2*i+1],e=a*o[0]+b*o[1];R.push([2n*a,2n*b,-2n*(hi+e)-1n],[-2n*a,-2n*b,2n*(lo+e)-1n]);}
 let Q=D;for(const l of R){Q=clip(Q,l);if(!Q.length)break;}if(!Q.length)continue;polys.push(R);
 for(const l of R){if(!D.some(p=>dot(l,p)>0n)||!D.some(p=>dot(l,p)<0n))continue;let k=l.find(a=>a!==0n)>0n?l:l.map(x=>-x);lines.set(k.join(","),k);}
 }
 let cells=[D];for(const l of lines.values()){let C=[];for(const P of cells){const ds=P.map(p=>sg(dot(l,p)));if(ds.includes(-1)&&ds.includes(1))C.push(clip(P,l),clip(P,l.map(t=>-t)));else C.push(P);}cells=C.filter(v=>v.length);}
 let tris=[];for(const P of cells){const num=[0n,0n,0n];for(const p of P)p.forEach((z,i)=>num[i]+=z);const bad=polys.some(R=>R.every(l=>dot(l,num)<0n));for(let i=1;i<P.length-1;i++){let v=[P[0],P[i],P[i+1]],ls=v.map((p,t)=>cross(p,v[(t+1)%3]));tris.push({ls,bad});}}
 count.triangles+=tris.length;count.cells+=cells.length;const tab=new Map();
 for(let a=lo;a<=hi;a++)for(let b=lo;b<=hi;b++){let x=[a,b],actual=polys.some(R=>R.every(l=>dot(l,[a,b,1n])<0n)),hit=0,ans=false;
 for(const t of tris){count.triangleTests++;if(t.ls.every(l=>lexSign(l,x)>0)){hit++;ans=t.bad;if(t.ls.some(l=>dot(l,[a,b,1n])===0n))count.tieOwnership++;}}
 if(hit!==1||ans!==actual)throw Error("triangle ownership");tab.set(x.join(","),ans);count.domainGrid++;}
 for(let a=lo;a<=hi;a++)for(let b=lo;b<=hi;b++){let xt=[],x=[a,b];for(let t=0;t<m;t++){xt.push(x);x=ct(mv(L,x),M);}
 let gridBad=false;for(let s=0;s<m;s+=B){gridBad ||=tab.get(xt[s].join(","));count.anchorMembership++;}
 let rawBad=false;for(let i=0;i<m&&!rawBad;i++)for(let j=0;j<m&&!rawBad;j++){let ok=true;
 for(let r=0;r<B;r++){let dif=(k)=>ct(xt[(i+k)%m].map((t,e)=>t-Yt[(j+k)%m][e]),M);
 if(!eq(mv(L,dif(r)),dif(r+1))){ok=false;break;}}if(ok)rawBad=true;}
 if(rawBad!==gridBad)throw Error("anchor equivalence");if(rawBad)count.trueBad++;else count.trueGood++;
 }count.fits++;
}
for(const [m,y,b] of [[3,[1,1],2],[4,[1,2],2],[5,[1,3],2],[5,[1,1],3],[7,[2,1],2],[8,[0,3],3],[9,[2,5],4],[12,[1,5],3],[13,[3,2],3],[15,[4,7],4]])one(m,y,b);
console.log(count);
