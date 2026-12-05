// Exact modular replay of signed isolated spectral coordinate welds.
// Run: node isolated_signed_spectral_cycles_replay.js

const P=1009,mod=x=>((x%P)+P)%P;
const seq=n=>Array.from({length:n},(_,i)=>i);
function pw(x,n){if(n<0)return pw(pw(x,P-2),-n);let a=1;for(;n;n>>=1,x=mod(x*x))if(n&1)a=mod(a*x);return a}
const inv=x=>{x=mod(x);if(!x)throw Error('zero divisor');return pw(x,P-2);};
const mt=(n,m,f)=>seq(n).map(i=>seq(m).map(j=>mod(f(i,j))));
const mm=(a,b)=>mt(a.length,b[0].length,(i,j)=>seq(b.length).reduce((t,k)=>t+a[i][k]*b[k][j],0));
const I=n=>mt(n,n,(a,b)=>+(a===b));
function inverse(a){let n=a.length,r=a.map((x,i)=>x.concat(I(n)[i]));for(let i=0;i<n;i++){let j=i;while(j<n&&!r[j][i])j++;if(j===n)throw Error('singular');[r[i],r[j]]=[r[j],r[i]];let s=inv(r[i][i]);r[i]=r[i].map(x=>mod(s*x));for(let j=0;j<n;j++)if(i!==j){let f=r[j][i];r[j]=r[j].map((x,k)=>mod(x-f*r[i][k]));}}return r.map(x=>x.slice(n));}
function* perms(xs){if(!xs.length)yield [];else for(let i=0;i<xs.length;i++)for(let q of perms(xs.slice(0,i).concat(xs.slice(i+1))))yield [xs[i],...q]}
function sign(a){let s=1;for(let i=0;i<a.length;i++)for(let j=i+1;j<a.length;j++)if(a[i]>a[j])s=-s;return s;}
const sI=seq(P).find(i=>mod(i*i)===P-1), w=[1,2,3], Q=mt(3,3,(i,j)=>+(i===j)-2*w[i]*w[j]*inv(14));
const V=mm(Q,[[1,1,0],[-sI,sI,0],[0,0,1]]),Vi=inverse(V),ev=[mod((3+4*sI)*inv(5)),mod((3-4*sI)*inv(5)),1];
function mkRoles(types,rE){
 let u=[],v=[],frozen=0,last=0;
 const push=(b,us,vs)=>{const e=b===0?0:-1,ee=b===1?1:0;u.push([us,b,e]);v.push([vs,b,ee]);};
 for(let t of types){let b=last,c=last+1,e=last+2;last+=3;
   if(t==="x") {push(0,b,e);push(1,c,b);push(1,e,c);}
   else {push(1,e,b);push(0,b,c);push(0,c,e);}
 }
 frozen=last;
 for(let i=0;i<rE;i++){let b=last,e=last+1;last+=2;push(0,b,e);push(1,e,b);}
 return [u,v,frozen];
}
// Block index 0 lower(x), index1 upper(y).
function spectralMatrices(x,y,t,k,nu){
 return [k-1,k].map((s,isden)=>ev.map((a,j)=>{
  let dx=mod(1-x*a),dy=mod(1-y*inv(a)),la=11,Z=mod(x*y),cc=mod(t*(1-Z)),ss=mod(s),d=isden?0:nu[j];
  return inverse([[mod(dx+d),la],[-mod(ss*cc*inv(la)),mod(dy+d)]]);
 }));
}
function templates(h){
 let o=[];
 for(let ms=0;ms<2**h;ms++){
  const a=seq(h).filter(j=>(ms>>j)&1),b=seq(h).filter(j=>!((ms>>j)&1));
  for(let p of perms(a))for(let q of perms(b)){
   let pi=[];a.forEach((x,i)=>pi[x]=p[i]);b.forEach((x,i)=>pi[x]=q[i]);
   o.push([ms,pi,(-1)**a.length*sign(p)]);
  }
 }
 return o;
}
function* assignments(n,a=[]){if(!n)yield a;else for(let z=0;z<3;z++)yield* assignments(n-1,a.concat(z));}
function check(types,rE,pars,freeze){
 let [u,v,m0]=mkRoles(types,rE),h=u.length;if(freeze!==undefined)m0=freeze;
 let nus=pars.slice(4),K=spectralMatrices(...pars.slice(0,4),nus),ts=templates(h),totalDirect=0,totalSpec=0,cells=0;
 let fcoords=seq(h-m0).map(j=>(j+2)%3),byV=[];for(let i=0;i<h;i++)byV[v[i][0]]=i;
 for(let aa of assignments(m0)){
  let as=aa.concat(fcoords);
  let B=K.map(Km=>mt(h,h,(i,j)=>ev.reduce((a,w,p)=>{
   let [vv,br,phv]=v[i],[uu,bc,phu]=u[j];
   return a+mod(V[as[vv]][p]*Vi[p][as[uu]])*mod(Km[p][br][bc]*pw(w,phv+phu));},0)));
  for(let [ms,pi,sg] of ts){
   let pro=sg;
   for(let i=0;i<h;i++)pro=mod(pro*B[((ms>>i)&1)?0:1][i][pi[i]]);
   totalDirect=mod(totalDirect+pro);
  }
 }
 for(let [ms,pi,sg] of ts){
  const out=seq(h).map(a=>u[pi[byV[a]]][0]),inn=[];for(let a=0;a<h;a++)inn[out[a]]=a;
  let marked={},pieces=[];
  for(let a=m0;a<h;a++){
   let aa=[],j=a;do{aa.push(j);marked[j]=true;j=out[j];}while(j<m0);
   pieces.push([aa,a,j]);
  }
  for(let a=0;a<h;a++)if(!marked[a]){
    let ar=[],j=a;do{ar.push(j);marked[j]=true;j=out[j];}while(j!==a);
    pieces.push([ar,-1,-1]);
  }
  let pro=sg;
  for(let [ar,b,e] of pieces){
   let t=0;
   for(let p=0;p<3;p++){
    let w=ev[p], vv=b<0?1:mod(V[fcoords[b-m0]][p]*Vi[p][fcoords[e-m0]]);
    for(let a of ar){
     let i=byV[a],j=pi[i],bb=((ms>>i)&1)?0:1;
     vv=mod(vv*mod(K[bb][p][v[i][1]][u[j][1]]*pw(w,v[i][2]+u[j][2])));
    }
    t=mod(t+vv);
   }
   pro=mod(pro*t);
  }
  totalSpec=mod(totalSpec+pro);
 }
 if(totalDirect!==totalSpec)throw Error('weld mismatch '+[types,rE,m0,totalDirect,totalSpec]);
 return [types.join(''),rE,m0,totalDirect,ts.length];
}
const cases=[];
for(let ty of [["x"],["y"],["x","y"],["x","x"]]) for(let p of [[4,7,19,71,0,0,0],[2,16,41,28,0,13,0]]){
 cases.push(check(ty,0,p));
 if(ty.length===2)cases.push(check(ty,0,p,3));
}
for(let ty of [["x"],["y"]])cases.push(check(ty,1,[4,7,19,71,0,0,0]));

console.log(JSON.stringify(cases,null,2));
