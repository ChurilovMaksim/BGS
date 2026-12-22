'use strict';
// Finite companion for the alternating depth-nine pure inverse pair and the synthesis.
function qAssert(x,msg){if(!x)throw Error(msg);}
function unitCensus(){
const p=41,f=x=>(x%p+p)%p,S=Array.from({length:p},(_,x)=>f(x*x)),C=S.map((x,i)=>f(x*i)),I=S.map((_,x)=>{if(!x)return 0;for(let i=1;i<p;i++)if(f(i*x)===1)return i});
const by=Array(p).fill(0),T=Array(p).fill(0);
const pr=v=>v[0]-v[1]+v[2]-v[3]+v[4]-v[5];
const critical=v=>{
 const ids=[0];for(let j=1;j<6&&ids.length<3;j++)if(ids.every(i=>v[j]!==v[i]))ids.push(j);
 if(ids.length<3)throw Error("C unit implies >=3 distinct");
 const H=v.map((x,i)=>{let b=0;for(let j=0;j<i;j++)b+=(j%2?-1:1)*S[f(x-v[j])];return f(b);});
 const K=ids.map((i,j)=>f(H[i]*I[f((v[i]-v[ids[(j+1)%3]])*(v[i]-v[ids[(j+2)%3]]))]));
 return v.every((x,j)=>f(K.reduce((a,t,i)=>a+t*(x-v[ids[(i+1)%3]])*(x-v[ids[(i+2)%3]]),0)-H[j])===0);
};
for(let a=0;a<p;a++)for(let b=0;b<p;b++)for(let c=0;c<p;c++)for(let d=0;d<p;d++){
 const A=f(a-b+c-d),B=f(S[a]-S[b]+S[c]-S[d]);if(!A)continue;
 const u=f((B*I[A]-A)*21),v=[a,b,c,d,u,f(u+A)],s=f(pr(v.map(x=>C[x])));if(!s)continue;
 T[s]++; if(critical(v))by[s]++;
}
if(T.slice(1).some(n=>n!==62361)||by.some(n=>n!==0))throw Error("native cubic census");
return {unitCHistogram:T.slice(1),unitCCritical:by.slice(1)};
}

function jetGuards(){
 const p=41n;
 function g(a,b){while(b)[a,b]=[b,a%b];return a<0n?-a:a;}
 function R(a,b=1n){if(b<0n){a=-a;b=-b;}const d=g(a,b);return[a/d,b/d];}
 function add([a,b],[c,d]){return R(a*d+b*c,b*d);}
 function neg([a,b]){return[-a,b];}
 function mul([a,b],[c,d]){return R(a*c,b*d);}
 function scale(x,n){return mul(x,R(n));}
 const zero=R(0n);
 const perms=['012','021','102','120','201','210'];
 function coeff(t,perm){
 const rs=[0n,1n,t];
 const J=rs.map((r,i)=>{
  const P=rs.reduce((s,v,j)=>i===j?s:s*(r-v),1n), S=6n*r-2n*(1n+t);
  return [R(r),R(-1n,3n*P),R(-S,18n*P**3n)];
 });
 const Z=[];for(let i=0;i<3;i++){Z.push([R(rs[i]),zero,zero],J[Number(perm[i])]);}
 let C=[zero,zero,zero];
 for(let i=0;i<6;i++)for(let j=i+1;j<6;j++){
 const [d0,d1,d2]=Z[i].map((x,k)=>add(x,neg(Z[j][k])));
 const s=(i+j)%2?-1n:1n;
 C[0]=add(C[0],scale(mul(mul(d0,d0),d0),s));
 C[1]=add(C[1],scale(mul(mul(d0,d0),d1),3n*s));
 C[2]=add(C[2],scale(add(mul(mul(d0,d0),d2),mul(d0,mul(d1,d1))),3n*s));
 }return C;
 }
 function mod([u,v]){let inv=1n;while(u!==0n&&((v*inv)%p)!==1n)inv++;if(inv===p)throw Error('pole');
 return ((u*inv)%p+p)%p;}
 for(let t=2n;t<=6n;t++){
 for(const perm of perms)if(perm!=='201')qAssert(coeff(t,perm)[0][0]===0n,'identically zero constant');
 qAssert(coeff(t,'012')[1][0]===0n&&coeff(t,'120')[1].join()===R(-2n).join(),'identically constant first jets');
 }
 let checked=0;
 for(let t=2n;t<p;t++){
 const exp={ '021':R(-2n*t+2n,t),'102':R(2n,t-1n),'210':R(-2n*t) };
 for(const perm of perms){
 const C=coeff(t,perm);
 qAssert((mod(C[0])!==0n)===(perm==='201'),'zero or Vandermonde constant');
 if(perm in exp)qAssert(mod(C[1])===mod(exp[perm]),'first root jet');
 if(perm==='012'||perm==='120')qAssert(mod(C[2])===mod(R(-2n,3n*t*(t-1n))),'second root jet');
 checked++;
 }
 }
 return checked;
}

function doubleGuards(){
 const sum=(...ps)=>{let r=new Map();for(const p of ps)for(const[k,v]of p){let n=(r.get(k)||0n)+v;if(n)r.set(k,n);else r.delete(k);}return r;};
 const scale=(p,n)=>new Map([...p].map(([k,v])=>[k,v*n]).filter(([,v])=>v));
 const mono=(k,a=1n)=>new Map([[k,a]]);
 function mul(p,q){let t=[];for(const [k,v]of p)for(const[l,w]of q)t.push(mono(k.split('').map((d,i)=>Number(d)+Number(l[i])).join(''),v*w));return sum(...t);}
 function put(a,z,i){let b=a.slice();b.splice(i,0,z);return b;}
 const x=mono('1000'),y=mono('0100'),z=mono('0010'),w=mono('0001');
 const cube=p=>mul(mul(p,p),p),D=sum(y,scale(x,-1n)),S=sum(y,x);
 const same=(a,b)=>sum(a,scale(b,-1n)).size===0;
 const low=s=>new Map([...s].filter(([k])=>Number(k[0])+Number(k[1])+2*Number(k[3])<=3));
 const undo=scale(mul(w,sum(mul(sum(z,w),sum(z,w)),scale(mul(x,x),-1n))),-192n);
 // undo is 32*(2 C) where w*((z+w)^2-x^2)=-C/3.
 for(let i=0;i<3;i++)for(let j=0;j<3;j++){
  const plus=put([scale(x,2n),scale(x,-2n)],scale(z,2n),i);
  const minus=put([sum(scale(w,-1n),scale(y,2n)),sum(scale(w,-1n),scale(y,-2n))],scale(sum(w,z),2n),j);
  const seq=[];for(let l=0;l<3;l++)seq.push(plus[l],minus[l]);
  let P=new Map();for(let x=0;x<6;x++)for(let y=x+1;y<6;y++)P=sum(P,scale(cube(sum(seq[x],scale(seq[y],-1n))),(x+y)%2?-1n:1n));
  let Q=new Map();
  for(const [k,v] of P){if(Number(k[1])<2)Q=sum(Q,mono(k,4n*v));else{
   const b=k[0]+String(Number(k[1])-2)+k[2]+k[3];
   Q=sum(Q,scale(mul(mono(b,v),sum(mono('2000',4n),mono('0011',-4n),mono('0002',-3n))),1n));
  }}
  const k=3*i+j;
  const hi={1:D,5:scale(D,-1n),6:scale(S,-1n)};
  if(!(k in hi))qAssert([...Q].every(([e])=>e[3]!=='0'),'zero winding double placement');
  if(k in hi){
   const q=new Map([...Q].filter(([e])=>Number(e[0])+Number(e[1])+2*Number(e[3])<=1));
   qAssert(same(q,scale(mul(mul(z,z),hi[k]),192n)),'double leading order one '+k);
  }else{
   const want={0:scale(D,-1n),2:scale(D,-1n),3:scale(S,-1n),4:D,7:S,8:scale(D,-1n)};
   if([2,3,7].includes(k))Q=sum(Q,undo);
   qAssert(same(low(Q),scale(mul(mul(w,z),want[k]),192n)),'double leading order three '+k);
  }
 }
 return 9;
}
const p=41n,N=p**34n,k=10n**160n/(42000n*N*N),L=p**8n,P=p**16n,H=k/L;
const betaNumer=N**6n,betaDenom=10n**480n;
const jets=jetGuards(),doublePlacements=doubleGuards();
const a=[0,1,2,3,4,5], fact=[1,1,2,6,24,120,720];
const all=xs=>xs.length?xs.flatMap((x,i)=>all(xs.filter((_,j)=>i!==j)).map(t=>[x,...t])):[[]];
function cycNumerator(word){let n=0;for(let i=0;i<6;i++){let w=word.slice(i).concat(word.slice(0,i)),d=0;for(let j=1;j<6;j++)if(w[j-1]>w[j])d=j;for(let r=d;r<=6;r++)n+=(-1)**r*720/fact[r];}return n;}
const words=all(a.slice(1)).map(x=>[0,...x]).map(w=>[w,cycNumerator(w)]);
let absAll=0,T=0,Bvol={};let feasible=0;
for(let mask=0;mask<64;mask++){
 const x=a.map(i=>mask>>i&1?1:-1);if(x.reduce((s,t)=>s+t))continue;
 const X=a.slice(1).map(i=>x.slice(i).reduce((s,t)=>s+t));
 const cn=words.filter(([w])=>w.every((i,j)=>x[i]!==x[w[(j+1)%6]])).map(([,c])=>c);
 const sa=cn.reduce((s,c)=>s+c,0),ab=cn.reduce((s,c)=>s+Math.abs(c),0);absAll+=ab;
 if(!(Math.min(...X)<0&&Math.max(...X)>0))continue;
 feasible++;
 const ix=X.findIndex(a=>a&&X.filter(x=>a*x>0).length===1);qAssert(ix>=0&&Math.abs(X[ix])===1,'positive simplex elimination');
 const key=X.filter((_,j)=>j!==ix).map(a=>1-a/X[ix]).sort().join(',');
 (Bvol[key]??=[]).push([sa,ab]);
}
qAssert(absAll===21720&&feasible===10,'all orientations alternating word mass');
qAssert(Bvol['1,2,2,3'].length===4&&Bvol['1,2,2,3'].every(([s,a])=>s===-720&&a===720),'geometry A');
qAssert(Bvol['1,1,2,2'].length===6&&Bvol['1,1,2,2'].filter(([s,a])=>s===-1200&&a===1320).length===4&&Bvol['1,1,2,2'].filter(([s,a])=>s===240&&a===1440).length===2,'geometry B');
// Signed zero winding and actual simplex error.
const e=7n,pe=p**e,V=pe-pe/p, TZ=(H-1n)/P;
qAssert(TZ===10014652n&&H/P===TZ,'all zero-winding physical horizons');
const E=p*(p-1n)*(p-2n)*p**(3n*(e-1n));
const D=pe*V*(2n*((e-1n)/2n)*V+p**(2n*(e/2n)));
const Rs=5n*E+6n*D,Ra=6n*E+9n*D;
const uz=10n*L*9n**6n*betaNumer*p**36n, vz=20n**6n*betaDenom*720n;
const M=11n*Rs*TZ**5n, Er=19n*Ra*((TZ+9n)**5n-(TZ-9n)**5n);
qAssert(34432n*vz<(M-Er)*uz*10n**17n&&(M+Er)*uz*10n**17n<34434n*vz,'signed zero winding interval');
// Every nonzero winding: the cohorts are disjoint; all 20 signs are in 181/6.
const Hmax=H+1n,A=3n*Hmax/p**18n,Tnz=(Hmax+P-1n)/P+2n;
qAssert(A===17872n&&A<p**3n&&Tnz===10014655n,'winding horizon');
const un=2n*5n*L*9n**6n*betaNumer*52n*Tnz**4n*181n,vn=20n**6n*betaDenom*6n;
const unit=2n*A*62361n*p**54n, v12=(12n*(A/p)+30n*(A/(p*p)))*p**57n;
qAssert((unit+v12)*un*10n**15n<3424n*vn,'combined nonzero winding');
const dec=(u,v)=>String(u*10n**27n/v);
function strictRange(a,b,c,d){qAssert(a>c&&b<d,'outward interval');}
const Zlo=-344340000000n,Zhi=-344320000000n,NZ=3424000000000n,NA9=309310000000n;
strictRange(Zlo-NZ-NA9,Zhi+NZ+NA9,-4078000000000n,3389000000000n);
const Alt1013Lo=-79914420300000n,Alt1013Hi=-79892220000000n;
// Use the verified outward alternating 9–13 bracket, itself implied by alternating pieces.
const AltAllLo=-83682770000000n,AltAllHi=-76812530000000n;
qAssert(Alt1013Lo+Zlo-NZ>=AltAllLo&&Alt1013Hi+Zhi+NZ<=AltAllHi,'alternating 9–13 outward bracket');
const NA1013=206600000000n+53n+1n;
strictRange(AltAllLo-NA9-NA1013,AltAllHi+NA9+NA1013,-84200000000000n,-76290000000000n);
console.log(JSON.stringify({version:1,depth:9,jetPlacementsChecked:jets,doublePlacementsChecked:doublePlacements,census:unitCensus(),zeroWindings:{T:String(TZ),integerIntervalUnits1eMinus24:[String(Zlo),String(Zhi)]},nonzeroWindings:{max:String(A),T:String(Tnz),unitFloorUnits1eMinus27:dec(unit*un,vn),valuation12FloorUnits1eMinus27:dec(v12*un,vn),combinedFloorUnits1eMinus27:dec((unit+v12)*un,vn)},pureD9IntegerIntervalUnits1eMinus24:[String(Zlo-NZ-NA9),String(Zhi+NZ+NA9)],pureD9To13IntegerIntervalUnits1eMinus24:[String(AltAllLo-NA9-NA1013),String(AltAllHi+NA9+NA1013)]},null,2));
