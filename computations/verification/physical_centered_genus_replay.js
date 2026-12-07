// Exact finite recontractions for the centered leaf and genus-one identities.
// Independent finite evidence, not a replacement for the analytic proof.
console.log((() => {
const N=3,M=[[-2n,3n,-6n],[-3n,-6n,-2n],[6n,-2n,-3n]],I=[[1n,0n,0n],[0n,1n,0n],[0n,0n,1n]];
const prod=(a,b)=>a.map(row=>b[0].map((_,j)=>row.reduce((s,v,k)=>s+v*b[k][j],0n))),trans=a=>a[0].map((_,i)=>a.map(r=>r[i])),pow=(a,e)=>!e?I:e<0?pow(trans(a),-e):prod(a,pow(a,e-1));
if(String(prod(M,trans(M)))!=String(I.map(row=>row.map(n=>n*49n))))throw Error('unitary');
const P3=pow(M.map(r=>r.map(v=>v*v)),3),E=P3.map(r=>r.map(v=>49n**3n-3n*v)),mat={};for(let t=-12;t<=12;t++)mat[t]=pow(M,t);
const dG=t=>E.reduce((z,r,u)=>z+r.reduce((w,e,v)=>w+e*mat[t][v][u]**2n,0n),0n);
const words=(k,A)=>k===0?[[]]:words(k-1,A).flatMap(v=>A.map(a=>[...v,a]));
const colors={};for(let d=0;d<=5;d++)colors[d]=words(d,[0,1,2]);
let loops=0,nonzero=0,maxD=0,source=0,target=0;
for(let d=3;d<=5;d++)for(let i=2;i<d;i++)for(const j of words(d-1,[-1,0,1]))for(let r=2;r<=4;r++)for(let s=2;s<=4;s++){
if(j.reduce((t,n)=>t+n,r-s)!==0)continue;
const t=r+j.slice(i-1).reduce((a,b)=>a+b,0);let L=r+s+j.reduce((a,b)=>a+Math.abs(b),0);
let got=0n;
for(const c of colors[d]){let core=1n;for(let h=1;h<d;h++)core*=mat[j[h-1]][c[(h+1)%d]][c[h]];for(let v=0;v<N;v++)got+=core*E[c[i]][v]*mat[r][v][c[0]]*mat[s][v][c[1]];}
const want=dG(t)*7n**BigInt(L-2*Math.abs(t));if(got!==want)throw Error(['loop',d,i,j,r,s,t,String(got),String(want)]);loops++;if(got!==0n)nonzero++;maxD=Math.max(d,maxD);}
for(let d=2;d<=4;d++){
for(let k of words(d,[-1,0,1])){if(k.reduce((a,b)=>a+b,0)!==0)continue;
for(let v=0;v<3;v++){let got=0n;for(let c of colors[d]){let p=E[c[0]][v];for(let j=0;j<d;j++)p*=mat[k[j]][c[(j+1)%d]][c[j]];got+=p;}if(got!==0n)throw Error('source');source++;}}
for(let k of words(d-1,[-1,0,1]))for(let r=2;r<=4;r++)for(let s=2;s<=4;s++){if(k.reduce((a,b)=>a+b,r-s)!==0)continue;for(let u=0;u<3;u++){let got=0n;for(let c of colors[d])for(let v=0;v<3;v++){let p=E[u][v]*mat[r][v][c[0]]*mat[s][v][c[1]];for(let j=1;j<d;j++)p*=mat[k[j-1]][c[(j+1)%d]][c[j]];got+=p;}if(got!==0n)throw Error('target');target++;}}}
return {loops,nonzero,maxD,source,target,firstMarkMatrix:E.map(r=>r.map(String))}})());
console.log((()=>{const A=(a,b)=>[a[0]+b[0],a[1]+b[1]],M=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],C=a=>[a[0],-a[1]],zero=[0n,0n],one=[1n,0n];const base=[[-2n,3n,-6n],[-3n,-6n,-2n],[6n,-2n,-3n]].map(r=>r.map((v,k)=>M([v,0n],[one,[0n,1n],[-1n,0n]][k]))),I=base.map((r,i)=>r.map((_,j)=>i===j?one:zero)),mul=(a,b)=>a.map(row=>b[0].map((_,j)=>row.reduce((s,v,k)=>A(s,M(v,b[k][j])),zero))),star=a=>a[0].map((_,i)=>a.map(r=>C(r[i]))),powers={0:I};for(let t=1;t<50;t++){powers[t]=mul(powers[t-1],base);powers[-t]=star(powers[t]);}const eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];const words=k=>k===0?[[]]:words(k-1).flatMap(v=>[0,1,2].map(a=>[...v,a]));let z=84921;const rand=n=>((z=(Math.imul(z,1664525)+1013904223)>>>0)%n);const all={};for(let l=2;l<=5;l++)all[l]=words(l);
let cnt=0,nz=0,sc=0,dd={},shapes=new Set();for(let rep=0;rep<18000&&cnt<4000;rep++){let l=2+rand(4), slots=[],bal=0,rawden=0,degree=0;for(let i=0;i<l;i++){let sn=(rand(7)<3)?rand(3):null,tn=(rand(7)<3)?rand(3):null;degree+=(sn!==null)+(tn!==null);let j=rand(5)-2,r=2+rand(3),s=2+rand(3);if(tn!==null){bal+=r-s;rawden+=r+s;}else{bal+=j;rawden+=Math.abs(j);}slots.push({sn,tn,j,r,s});}
if(bal||degree<1)continue;
let brute=zero;for(let c of all[l]){let w=one;for(let i=0;i<l;i++){let {sn,tn,j,r,s}=slots[i],a=c[i],b=c[(i+1)%l];if(sn!==null&&sn!==a){w=zero;break;}if(tn!==null)w=M(w,M(powers[r][tn][a],powers[-s][b][tn]));else w=M(w,powers[j][b][a]);}brute=A(brute,w);}
let ops=[];for(let {sn,tn,j,r,s} of slots){if(sn!==null)ops.push({c:sn});if(tn!==null){ops.push({t:r},{c:tn},{t:-s});}else ops.push({t:j});}let pos=ops.findIndex(v=>'c' in v);ops=[...ops.slice(pos),...ops.slice(0,pos),ops[pos]];
let prev=ops[0].c,t=0,normdeg=0,w=one;for(let o of ops.slice(1)){if('t' in o)t+=o.t;else{w=M(w,powers[t][o.c][prev]);prev=o.c;normdeg+=Math.abs(t);t=0;}}w=M(w,[7n**BigInt(rawden-normdeg),0n]);if(!eq(w,brute))throw Error('graph contraction');if(degree===2&&w[1]!==0n)throw Error('intensity');cnt++;if(!eq(w,zero))nz++;if(w[1]!==0n)sc++;dd[degree]=(dd[degree]||0)+1;shapes.add(slots.map(o=>(o.sn===null?'':'S')+(o.tn===null?'':'T')+'|').join(''));}return {cases:cnt,nonzero:nz,complex:sc,degrees:dd,shapes:shapes.size}})());
const verifyGenus=((N,certR=true)=>{const prime=n=>{if(n<2)return false;for(let j=2;j*j<=n;j++)if(n%j===0)return false;return true;};let p=1;do{p+=4*N;}while(!prime(p));const mod=x=>(x%p+p)%p,wrap=x=>(x%N+N)%N,pow=(x,e)=>!e?1:e%2?mod(x*pow(x,e-1)):pow(mod(x*x),e/2),iv=x=>{if(!mod(x))throw Error('div');return pow(mod(x),p-2);},fac=n=>{let d=[];for(let j=2;j<=n;j++)if(n%j===0){d.push(j);while(n%j===0)n/=j;}return d;};let gen=2;while(!fac(p-1).every(q=>pow(gen,(p-1)/q)!==1))gen++;const i=pow(gen,(p-1)/4),w=pow(gen,(p-1)/N),S=Array.from({length:p},(_,j)=>j).find(x=>mod(x*x)===N),root=new Array(N);for(let k=0;k<N;k++)root[k]=pow(w,k);const e=k=>root[wrap(k)],cos=k=>mod((e(k)+e(-k))*iv(2)),sin=k=>mod((e(k)-e(-k))*iv(2*i)),r=k=>mod((1-cos(7*k))*(1+cos(k))),I2=(N+1)/2,I4=Array.from({length:N},(_,j)=>j).find(x=>4*x%N===1),I8=Array.from({length:N},(_,j)=>j).find(x=>8*x%N===1),alpha=mod((-3-4*i)*iv(1000)),alphac=mod((-3+4*i)*iv(1000)),M=(x,y,sign)=>mod(iv(S)*e(sign*-I8*(3*x*x-2*x*y+3*y*y))),K=[],pars=Array.from({length:N},(_,j)=>j),H=Array.from({length:2},()=>[0,0]),B=mod(-N*alpha*sin(I8)),Bc=mod(-N*alphac*sin(I8));for(let x=0;x<N;x++){K[x]=[];for(let y=0;y<N;y++){
let aplus=mod(alpha*r(x+I2)),aminus=mod(alphac*r(x-I2)),caplus=mod(alphac*r(x+I2)),caminus=mod(alpha*r(x-I2));
let dmx=mod(aplus*M((x+1)%N,y,1)+aminus*M(wrap(x-1),y,1)),cdmx=mod(caplus*M((x+1)%N,y,-1)+caminus*M(wrap(x-1),y,-1));
K[x][y]=mod(i*N*mod(dmx*M(x,y,-1)-cdmx*M(x,y,1)));
}}
for(let j=0;j<2;j++)for(let k=0;k<2;k++){let u=0;for(let x=0;x<N;x++)for(let y=0;y<N;y++)u=mod(u+e(-(1-2*j)*I4*x+(1-2*k)*I4*y)*K[x][y]);H[j][k]=mod(u*iv(N));}
if(H[0][0]||H[1][1]||H[0][1]!==B||H[1][0]!==Bc)throw Error([N,p,i,H,B,Bc]);let range=0;for(let j=0;j<N;j++)if(j!==I4&&j!==N-I4){for(let x=0;x<N;x++){
let s=0;for(let y=0;y<N;y++)s=mod(s+K[x][y]*e(j*y));if(s)throw Error('support');range++;
}}
let count=0,T=4*N/3;let charged=[];if(certR){const Id=pars.map(x=>pars.map(y=>+(x===y))),mf=pars.map(x=>pars.map(y=>M(x,y,1))),mc=pars.map(x=>pars.map(y=>M(x,y,-1))),mm=(a,b)=>{let ans=Array.from({length:N},()=>Array(N).fill(0));for(let x=0;x<N;x++)for(let k=0;k<N;k++){let u=a[x][k];for(let y=0;y<N;y++)ans[x][y]+=u*b[k][y];}for(let x=0;x<N;x++)for(let y=0;y<N;y++)ans[x][y]%=p;return ans;};let F=Id,C=Id;
for(let t=0;t<T;t++){let cf=0;for(let u=0;u<N;u++)for(let v=0;v<N;v++)cf=mod(cf+K[u][v]*mod(F[v][u]*C[v][u]));charged.push(cf);for(let x=0;x<N;x++)for(let sg of [1,-1]){let v=0;for(let y=0;y<N;y++)v+=mod(F[x][y]*C[x][y])*e(sg*I4*y);v%=p;let g=t===0?e(sg*I4*x):t===T/2?e(-sg*I4*x):0;if(v!==g)throw Error(['bare',N,x,sg,t,g,v]);count++;}F=mm(F,mf);C=mm(C,mc);}}
let hs=2+Math.ceil(Math.log(N)/8);let clockCount=0,first=[],coverage=0;for(let m=N+1;m<2*N;m++){let n=m-3*hs, brute=0,amb=0;for(let j=-n;j<=n;j++)for(let k=-n;k<=n;k++){let r=n-Math.max(0,j)-Math.max(0,k),s=n-Math.max(0,-j)-Math.max(0,-k);if(r<0||s<0)continue;let ts=r+2+j;let res=charged[((ts%T)+T)%T];brute=mod(brute-res);amb++;}clockCount+=amb;let ct=t=>t<=1?Math.max(0,m-3*hs-1+t):n-t+2<0?0:n-t+2===0?(t-1)**2:2*(t-1)+n-t+1;let pred=mod(-(B+Bc)*(ct(T/2)+ct(-T/2)));if(brute!==pred)throw Error(['clocks',N,m,brute,pred]);if(brute)coverage++;if(first.length<5)first.push(mod(brute*iv(N)**2));}return {N,p,clockCount,coverage,compared:N-1,first,nonzeroBareCharges:charged.map((v,j)=>v?[j,v]:null).filter(Boolean)};});
for (const N of [27,81]) console.log(verifyGenus(N));
