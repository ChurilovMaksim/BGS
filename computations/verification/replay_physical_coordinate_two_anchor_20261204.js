// Standalone Node or browser JS: exact integer sums, no floating unitary operations.
const pow=(x,n)=>x**BigInt(n);
const ident=[[1n,0n],[0n,1n]];
const mul=(a,b)=>a.map(row=>b[0].map((_,j)=>row.reduce((s,v,i)=>s+v*b[i][j],0n)));
const mp=(a,n)=>{let b=ident;for(let i=0;i<n;++i)b=mul(a,b);return b};
const tr=a=>a[0][0]+a[1][1];
const cmp=(a,b,c)=>{if(a!==b)throw Error(c+': '+a+' != '+b)};
let cases=0,occ=0,diagrams=0,crossed=0,higher=0,wordPairs=0;
for(const [u,norm] of [[[[3n,4n],[-4n,3n]],25n],[[[1n,1n],[1n,-1n]],2n]])for(const [m,k,a] of [[6,2,2],[7,3,3],[8,3,4]]){
 const t=k-1,p=u.map(r=>r.map(v=>v*v)),kq=u.map((r,i)=>r.map((v,j)=>v*p[i][j]));
 const trsum=(l)=>tr(mp(u,Math.abs(l)))**2n;
 const arrays=Array.from({length:1<<m},(_,j)=>Array.from({length:m},(_,i)=>(j>>i)&1));
 const amplitudes=arrays.map(x=>x.reduce((s,v,i)=>s*u[x[(i+1)%m]][v],1n));
 const exact=Array(m).fill(0n),ex1=Array(m).fill(0n);
 let all=0n,un=0n,rot=0n,inte=0n,IE=0n,IEmult=0n, mult=0n; const hcnt=Array.from({length:m+1},()=>Array(m+1).fill(0n));
 for(let X=0;X<arrays.length;++X){const x=arrays[X]; for(let Y=0;Y<arrays.length;++Y){const y=arrays[Y],z=amplitudes[X]*amplitudes[Y]; all+=z; ++wordPairs; const ok=(i,j,n)=>{for(let q=0;q<n;q++)if(x[(i+q)%m]!==y[(j+q)%m])return false;return true};
 const B=[],D=[]; for(let q=0;q<m;q++){if(ok(0,q,k)){B.push(q);ex1[q]+=z}if(ok(a,q,k))D.push(q)}
 if(B.length||D.length)un+=z;if(B.length&&D.length)inte+=z;
 for(const d of D)if(B.includes(0))exact[d]+=z;
 if(B.some(q=>ok(0,q,m)))rot+=z;
 hcnt[B.length][D.length]+=z;
 }}
 const choose=(n,k)=>{let x=1n;for(let i=1;i<=k;i++)x=x*BigInt(n+1-i)/BigInt(i);return x};
 for(let i=1;i<=m;i++)for(let j=1;j<=m;j++)for(let h=1;h<=i;h++)for(let f=1;f<=j;f++){
 const z=choose(i,h)*choose(j,f)*hcnt[i][j]*( (h+f)%2?-1n:1n );IE+=z;if(h+f>=3)IEmult+=z;else mult+=z;++higher;
 }
 cmp(IE,inte,'joint unweighted IE');cmp(mult,BigInt(m)*exact.reduce((s,v)=>s+v,0n),'all cyclic marks');cmp(all,trsum(m),'unrestricted total');
 const pp=mp(p,t),fr=mp(u,m-t),single=tr(mul(pp,fr.map(r=>r.map(v=>v*v))));for(const e of ex1){cmp(e,single,'fixed single mark');++occ}
 for(let d=t;d<=m-t;d++){
 let sum=0n; const ax=mp(u,a-t),ay=mp(u,d-t),bx=mp(u,m-a-t),by=mp(u,m-d-t);
 for(let i=0;i<2;i++)for(let j=0;j<2;j++)for(let v=0;v<2;v++)for(let w=0;w<2;w++)
 sum+=pp[j][i]*pp[w][v]*ax[v][j]*ay[v][j]*bx[i][w]*by[i][w];
 cmp(sum,exact[d],'nonoverlap endpoint network');++diagrams;
 if(norm===2n){cmp(4n*sum,pow(norm,m-Math.abs(a-d))*trsum(a-d),'flat two-encounter scalar');}
 }
 for(let d=1;d<t;d++){const v=mp(p,d),s=t-d,ks=mp(kq,s),mid=mp(u,a-t),ox=mp(u,m-a-t),oy=mp(u,m-d-t);let z=0n;
 for(let i=0;i<2;i++)for(let j=0;j<2;j++)for(let u0=0;u0<2;u0++)for(let v0=0;v0<2;v0++)
 z+=v[u0][i]*v[j][v0]*ks[v0][u0]*mid[u0][v0]*ox[i][j]*oy[i][j];
 cmp(z,exact[d],'overlap endpoint network');++crossed;
 }
 cases++;
}
console.log(JSON.stringify({cases,wordPairs,occ,diagrams,crossed,higher}))
