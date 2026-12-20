// V8/Node exact Gaussian-integer test. U=M/5; omit all common denominators.
const Z=[0n,0n], I=[1n,0n], add=([a,b],[c,d])=>[a+c,b+d], mul=([a,b],[c,d])=>[a*c-b*d,a*d+b*c], conj=([a,b])=>[a,-b], mag=([a,b])=>a*a+b*b, eq=([a,b],[c,d])=>a===c&&b===d, C=[[[3n,0n],[0n,4n]],[[-4n,0n],[0n,3n]]];
const bit=(x,j)=>(x>>j)&1, pc=x=>x.toString(2).replaceAll("0","").length, ok=(p,s)=>{if(!p)throw Error(s)};
function weight(x,m){let z=I;for(let i=0;i<m;i++)z=mul(z,C[bit(x,(i+1)%m)][bit(x,i)]);return z}
function seam(s,g){let z=0;for(let r=0;r<g;r++)for(let shore=0;shore<2;shore++)z|=bit(s,(r+1)%g+shore*g)<<(r+shore*g);return z}
function step(a,b,g){let t=I;for(let r=0;r<g;r++)t=mul(t,mul(C[bit(b,r)][bit(a,r)],conj(C[bit(b,g+r)][bit(a,g+r)])));return t}
function word(c,g,d,s){let z=0;for(let k=0;k<d;k++)for(let l=0;l<g;l++)z|=bit(c[k],l+s*g)<<(k+d*l);return z}
function edges(g,s){return Array.from({length:2*g},(_,r)=>[r%g,g+(r%g+(r>=g?s:0))%g])}
function pairCount(x,y,m,s){let h=0;for(let i=0;i<m;i++)h+=bit(x,i)!==bit(y,(i+s)%m);return h}
function foldCount(cols,g,s){let h=0;for(let k=0;k<cols.length;k++)for(let l=0;l<g;l++)h+=bit(cols[k],l)!==bit(cols[k],g+(l+s)%g);return h}
function selectedPartition(g,es,e,extras=[],mask=0){
 const par=Array.from({length:2*g},(_,i)=>i), f=i=>par[i]===i?i:f(par[i]);
 [es,extras].forEach((list,k)=>list.forEach(([u,v],i)=>{if(bit(k?mask:e,i))par[f(u)]=f(v)}));
 const sz=i=>par.filter((_,j)=>f(j)===f(i)).length;
 return ([u,v])=>(sz(u)===1&&sz(v)===1)||(f(u)===f(v)&&sz(u)===2);
}
let n2=0,n3=0,strong=0,additional=0,grams=0,intersections=0;
for(const [g,d,S,h] of [[2,2,[0,1],2],[2,3,[0,1],2],[3,2,[0,1],2],[3,2,[0,2],2],[3,3,[0,1],4],[3,2,[0,1,2],2],[3,3,[0,1,2],4],[4,2,[0,2,1],3],[4,2,[0,2,1,3],3]]){
 const m=g*d, n=S.length, X=Array.from({length:1<<m},(_,x)=>weight(x,m)), Y=X.map(conj), direct=new Map(), fold=new Map(), joint=new Map();
 for(let z=0;z<(1<<(2*m));z++){
  const x=z&((1<<m)-1),y=z>>m;
  let code=0;for(let a=0;a<n;a++)if(pairCount(x,y,m,S[a]*d)<=h)code|=1<<a;
  direct.set(code,add(direct.get(code)||Z,mul(X[x],Y[y])));
  const cols=Array.from({length:d},(_,k)=>(z>>(2*g*k))&((1<<(2*g))-1));
  let v=I, mask=0;for(let k=0;k<d;k++)v=mul(v,step(cols[k],k+1<d?cols[k+1]:seam(cols[0],g),g));
  const xf=word(cols,g,d,0),yf=word(cols,g,d,1);
  ok(eq(v,mul(X[xf],Y[yf])),"folded seam weight");
  for(let a=0;a<n;a++){const f=foldCount(cols,g,S[a]);ok(f===pairCount(xf,yf,m,S[a]*d),"folded mismatch count");if(f<=h)mask|=1<<a}
  fold.set(mask,add(fold.get(mask)||Z,v));
  if(n===2)n2++;else n3++;
 }
 for(let q=1;q<(1<<n);q++){let a=Z,b=Z;for(const [k,v] of direct)if((k&q)===q){a=add(a,v);b=add(b,fold.get(k)||Z)}ok(eq(a,b),"joint signed intersection");joint.set(q,b);if(n>=3)intersections++}
 let once=Z, inc=Z;for(const [k,v] of direct)if(k)once=add(once,v);
 for(const [k,v] of joint)inc=add(inc,pc(k)%2?v:[-v[0],-v[1]]);
 ok(eq(once,inc),"coset inclusion–exclusion");
 if(n===2){
  const es=edges(g,S[1]);
  for(let a=0;a<(1<<(2*g));a++)if(pc(a)>g){
   const safe=selectedPartition(g,es,a);
   for(let b=0;b<(1<<(2*g));b++)if(pc(b)>g){ok(es.some((e,i)=>bit(b,i)&&!safe(e)),"strong connected");strong++}
  }
 }
}
for(const [g,s] of [[3,1],[4,2],[5,1],[6,2],[6,3]]){
 const es=edges(g,s), extras=Array.from({length:g},(_,r)=>[r,g+(r+(s===1?2:1))%g]);
 let z=1234567; const next=()=>{z=(Math.imul(z,1664525)+1013904223)|0;return z>>>7};
 for(let trial=0;trial<10000;trial++){
  let a=next()&((1<<(2*g))-1), b=next()&((1<<(2*g))-1), c=next()&((1<<g)-1);
  if(pc(a)<=g||pc(b)<=g)continue;
  const safe=selectedPartition(g,es,a,extras,c);
  ok(es.some((e,i)=>bit(b,i)&&!safe(e)),"strong with disconnected cycles and merges");additional++;
 }
}
let P=C; const mm=(X,Y)=>Array.from({length:2},(_,i)=>Array.from({length:2},(_,j)=>add(mul(X[i][0],Y[0][j]),mul(X[i][1],Y[1][j]))));
for(let pow=1;pow<=4;pow++,P=mm(P,C))for(let g=2;g<=5;g++)for(let s=0;s<(1<<g);s++)for(const type of g<=2?["cross-0","cross-1"]:["cross-0","cross-1","inside"]){
 let Gram=[[Z,Z],[Z,Z]];
 for(let x=0;x<(1<<g);x++){
  if(type==="inside"?bit(x,0)!==bit(x,1):bit(x,0)!==Number(type.at(-1)))continue;
  const e=[0,1].map(a=>{let v=I;for(let k=0;k<g;k++){const w=P[bit(x,k)][a];v=mul(v,bit(s,k)?conj(w):w)}return v});
  for(let a=0;a<2;a++)for(let b=0;b<2;b++)Gram[a][b]=add(Gram[a][b],mul(conj(e[a]),e[b]));
 }
 let den=5n**BigInt(2*pow);
 for(let a=0;a<2;a++)for(let b=0;b<2;b++){
  const exp=a!==b?0n:type==="inside"?(mag(P[0][a])**2n+mag(P[1][a])**2n)*den**BigInt(g-2):mag(P[Number(type.at(-1))][a])*den**BigInt(g-1);
  ok(eq(Gram[a][b],[exp,0n]),"companion Gram");grams++;
 }
}
ok(2n**200n<10n**63n,"integer Ward rate");
console.log(JSON.stringify({folded_two_shift_paths:n2,folded_multi_shift_paths:n3,strong_connected_checks:strong,strong_extra_disconnected_checks:additional,companion_gram_entries:grams,exact_multi_shift_intersections:intersections,ward_rate_integer:"PASS"}));
