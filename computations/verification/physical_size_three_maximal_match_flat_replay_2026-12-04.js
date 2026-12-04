// Exact Gaussian-integer check of three maximal-touch geometries for the flat two-state unitary H/sqrt(2).
const H=[[0,1],[0,3]], Hc=[[[1n,0n],[0n,1n]],[[1n,0n],[0n,-1n]]];
const mul=([a,b],[c,d])=>[a*c-b*d,a*d+b*c];
const add=([a,b],[c,d])=>[a+c,b+d];
const conj=([a,b])=>[a,-b];
const scale=([a,b],n)=>[a*n,b*n];
function tr(p){let a=[[[1n,0n],[0n,0n]],[[0n,0n],[1n,0n]]];while(p--)a=a.map((r,i)=>r.map((_,j)=>add(mul(a[i][0],Hc[0][j]),mul(a[i][1],Hc[1][j]))));return add(a[0][0],a[1][1]);}
function evaluate(t,g,u,kind){
 const m=3*t+g, xx=[0,t,2*t];
 const yy= kind==='triangle' ? [t,2*t+u,0] : kind==='tail' ? [t,0,2*t+u] : kind==='reverse' ? [2*t,t,0] : [t,0,2*t];
 const par=Array.from({length:2*m},(_,i)=>i);
 function find(i){while(i!==par[i])i=par[i];return i;}
 function uf(i,j){par[find(j)]=find(i);}
 for(let k=0;k<3;k++)for(let r=0;r<=t;r++)uf((xx[k]+r)%m,m+(yy[k]+r)%m);
 const roots=[], lab=par.map((_,j)=>{const a=find(j);if(!roots.includes(a))roots.push(a);return roots.indexOf(a);});
 const preds=xx.map((x,k)=>[lab[(x+m-1)%m],lab[m+(yy[k]+m-1)%m]]);
 const marked=Array.from({length:m},(_,j)=>[lab[j],lab[(j+1)%m],lab[m+j],lab[m+(j+1)%m]]);
 const ex=[0,0,0,0];let valid=0;
 for(let a=0;a<2**roots.length;a++){
  if(preds.some(([p,q])=>((a>>p)&1)===((a>>q)&1)))continue;
  let e=0;for(const [x,y,z,w] of marked)e+=H[(a>>x)&1][(a>>y)&1]-H[(a>>z)&1][(a>>w)&1];
  ex[e&3]++;valid++;
 }
 const obs=[BigInt(ex[0]-ex[2]),BigInt(ex[1]-ex[3])];
 let pred= kind==='triangle' ? scale(mul(tr(g),conj(mul(tr(u),tr(g-u)))),2n**BigInt(3*t-6)) : kind==='cross' ? [0n,0n] : [2n**BigInt(m-4),0n];
 if(obs.some((x,i)=>x!==pred[i]))throw Error(JSON.stringify({t,g,u,kind,obs:obs.map(String),pred:pred.map(String)}));
 return {valid,obs};
}
let checks=0,terms=0,nonzero=0;
for(let t=2;t<=4;t++)for(let g=2;g<=5;g++){
 for(let u=1;u<g;u++)for(const type of ['triangle','tail']){const r=evaluate(t,g,u,type);checks++;terms+=r.valid;nonzero+=Number(r.obs.some(x=>x!==0n));}
 for(const type of ['reverse','cross']){const r=evaluate(t,g,0,type);checks++;terms+=r.valid;nonzero+=Number(r.obs.some(x=>x!==0n));}
}
console.log({checks,terms,nonzero});
if(checks!==84||terms!==929728||nonzero!==72)throw Error('size-three replay coverage');
