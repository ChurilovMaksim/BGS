
const L=[[3n,-4n],[-2n,3n]],I=[[1n,0n],[0n,1n]];
const abs=x=>x<0n?-x:x;
const mod=(x,d)=>((x%d)+d)%d;
const gcd=(a,b)=>{while(b){[a,b]=[b,a%b]}return a};
const mm=(a,b)=>a.map(r=>b[0].map((_,j)=>r[0]*b[0][j]+r[1]*b[1][j]));
const key=v=>v.join(",");
const dist=(a,b,d)=>{const y=a.map((x,i)=>{const s=abs(x-b[i]);return s<d-s?s:d-s});return y[0]>y[1]?y[0]:y[1]};
let count={size:0,periodic:0,multiplicity:0,distinct_pack:0,ball_bound:0,pack_fixture:0,phases:0};
function req(type,b){if(!b)throw Error(type);count[type]++}
function group(h){
  let M=I;
  for(let j=0;j<h;j++)M=mm(M,L);
  const A=M.map((r,i)=>r.map((x,j)=>x-I[i][j]));
  const d=abs(A[0][0]*A[1][1]-A[0][1]*A[1][0]);
  const gens=[[A[1][1],-A[1][0]],[-A[0][1],A[0][0]]];
  const rows=[[0n,0n]], seen=new Set([key(rows[0])]);
  for(let i=0;i<rows.length;i++)for(const g of gens){
    const v=rows[i].map((x,j)=>mod(x+g[j],d)), k=key(v);
    if(!seen.has(k)){rows.push(v);seen.add(k)}
  }
  req("size",BigInt(rows.length)===d);
  for(const x of rows)req("periodic",A.every(r=>mod(r[0]*x[0]+r[1]*x[1],d)===0n));
  return {rows,d};
}
function pair(h,k){
  const a=group(h),b=group(k),c=group(Number(gcd(BigInt(h),BigInt(k))));
  const d=a.d/gcd(a.d,b.d)*b.d;
  const lift=(x,d0)=>x.map(v=>v*(d/d0));
  const diff=new Map();
  for(const u of a.rows)for(const v of b.rows){
    const x=lift(u,a.d).map((y,i)=>mod(y-lift(v,b.d)[i],d)), s=key(x);
    if(!diff.has(s))diff.set(s,{x,c:0});
    diff.get(s).c++;
  }
  req("size",BigInt(diff.size)*c.d===a.d*b.d);
  for(const ent of diff.values())req("multiplicity",BigInt(ent.c)===c.d);
  return {rows:[...diff.values()].map(ent=>ent.x),d};
}
function pack({rows,d},num,den){
  const zero=[0n,0n];
  const ball=rows.filter(v=>den*dist(v,zero,d)<=num*d);
  const v=ball.find(x=>dist(x,zero,d)>0n);
  if(!v){
    req("ball_bound",ball.length===1);
    return;
  }
  const l=dist(v,zero,d);
  const k=(3n*num*d+den*l-1n)/(den*l);
  const M=den/(16n*num)+1n;
  const trans=Array.from({length:Number(M)},(_,j)=>v.map(x=>mod(BigInt(j)*k*x,d)));
  for(let i=1;i<trans.length;i++)for(let j=0;j<i;j++)
    req("distinct_pack",den*dist(trans[i],trans[j],d)>2n*num*d);
  const visited=new Set();
  for(const c of trans)for(const x of ball){
    const s=key(x.map((y,i)=>mod(y+c[i],d)));
    if(visited.has(s))throw Error("overlap of translates");
    visited.add(s);
  }
  req("pack_fixture",BigInt(visited.size)===M*BigInt(ball.length));
  req("ball_bound",den*BigInt(ball.length)<=16n*num*BigInt(rows.length));
}
for(const [h,k] of [[1,1],[1,2],[1,3],[2,2],[2,3],[3,3],[1,4],[2,4]]){
  const g=pair(h,k);
  for(const den of [16n,20n,24n,31n,40n,65n])pack(g,1n,den);
}
for(const d of [64n,127n,256n]){
  const g={rows:Array.from({length:Number(d)},(_,j)=>[BigInt(j),mod(3n*BigInt(j),d)]),d};
  for(const den of [16n,20n,24n,31n,40n,65n])pack(g,1n,den);
}
for(let r=1;r<=8;r++)for(let h=1;h<=5;h++)for(let k=1;k<=7;k++){
 const w=n=>Array.from({length:n*r},(_,i)=>i%r);
 req("phases",JSON.stringify([...w(h),...w(k)])===JSON.stringify([...w(k),...w(h)]));
}
console.log(JSON.stringify({count,total:Object.values(count).reduce((a,b)=>a+b,0)}));
