"use strict";
// Finite exact arithmetic for the original ternary branch register.
// This does not test any semiclassical operator or exponential estimate.
const check=(b,m)=>{if(!b)throw Error(m)};
const mod=(x,p)=>(x%p+p)%p;
const id=(a,b,j)=>12*a+4*b+j;
const V=Array.from({length:36},(_,s)=>[Math.floor(s/12),Math.floor(s/4)%3,s%4]);
const A=V.map(([a,b,j])=>[0,1,2].filter(c=>1<=a+b+c&&a+b+c<=4).map(c=>id(b,c,mod(3*(j-b),4))));
let transitions=0,cover=0,unique=0,parity=0;
for(let s=0;s<36;s++){
  const [a,b,j]=V[s];
  for(const v of A[s]){
    const [bb,c,j1]=V[v], k=(j-3*j1-b)/4;
    check(bb===b&&Number.isInteger(k)&&j-3*j1-4*k===b,"integer legal winding digit");
    check(Math.abs(5-2*(a+b+c))<=3,"exact nominal residual");
    transitions++;
  }
  const seen=new Set([s]),q=[s];
  for(let i=0;i<q.length;i++)for(const t of A[q[i]])if(!seen.has(t)){seen.add(t);q.push(t);}
  check(seen.size===36,"not strongly connected");cover+=seen.size;
}
function closed(s){for(let i=0;i<s.length;i++)if(!A[s[i]].includes(s[(i+1)%s.length]))return false;return true;}
check(closed([id(1,1,0),id(1,1,1)]),"missing period two");
check(closed([id(1,0,0),id(0,1,0),id(1,1,1)]),"missing period three");
const mv=v=>A.map(es=>es.reduce((s,j)=>s+v[j],0n));
const v=mv(mv(mv(V.map(()=>1n)))), w=mv(v);
const vExpect=[14n,21n,17n,20n,21n,14n,20n,16n,8n];
check(v.every((x,i)=>x===vExpect[Math.floor(i/4)]&&2n*w[i]>=5n*x),"Perron growth witness");
for(let r=-129;r<=129;r++){
  const images=[0,1,2,3].filter(j=>mod(r+3*j,4)===0);
  check(images.length===1&&Number.isInteger((r+3*images[0])/4),"input lift choice not unique");
  unique++;
}
for(let b=-17;b<=17;b++)for(let d=-17;d<=17;d++){
  const a=3*b-4*d,c=-2*b+3*d;
  check(mod(a*c-b*d,2)===0&&(a*c-b*d)%2===0,"integer deck composition phase");
  for(const N of [1,3,41,81])check(mod(N*a*c-a*c,2)===0,"odd winding half-phase failed to cancel");
  parity++;
}
console.log("PASS actual 36-state ternary register finite guards",JSON.stringify({transitions,cover,unique,parity,v:v.map(String),w:w.map(String)}));
