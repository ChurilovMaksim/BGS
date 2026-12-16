const mod=(a,m)=>((a%m)+m)%m;
function inside(i,x,m){return mod(x-i.s,m)<i.l;}
function pairComponents(a,b,m){
 const v=Array.from({length:m},(_,j)=>inside(a,j,m)&&inside(b,j,m));
 const first=v.findIndex(x=>!x);
 if(first<0)return [m];
 let runs=[],len=0;
 for(let k=1;k<=m;k++){if(v[(first+k)%m])len++;else if(len){runs.push(len);len=0;}}
 return runs;
}
function test(old,fresh,m,J){
 let hits=old.map(()=>[]),rev=fresh.map(()=>[]),cross=0,wrapPairs=0;
 for(let i=0;i<old.length;i++)for(let j=0;j<fresh.length;j++){
  const c=pairComponents(old[i],fresh[j],m);
  if(c.length>1)wrapPairs++;
  if(old[i].a!==fresh[j].a&&c.length)cross++;
  if(c.some(n=>n>=J)){
   if(old[i].a!==fresh[j].a)throw Error("bad prediction overlap");
   hits[i].push(j);rev[j].push(i);
  }
 }
 if(hits.some(a=>a.length!==1)||rev.some(a=>a.length!==1))throw Error("not occurrence-wise bijection");
 for(let i=0;i<old.length;i++)if(mod(hits[(i+1)%old.length][0]-hits[i][0],fresh.length)!==1)throw Error("chronology not preserved");
 return {cross,wrapPairs};
}
let seed=123456789;
function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)|0;return (seed>>>0)%n}
let tests=0,components=0,cross=0,repeated=0,wrapstraddles=0;
for(let k=3;k<=10;k++)for(let b=0;b<180;b++){
 const long=Array.from({length:k},()=>18+rnd(6)), gap=Array.from({length:k},()=>rnd(3));
 const m=long.reduce((s,x)=>s+x,0)+gap.reduce((s,x)=>s+x,0);
 const old=[],fresh=[],starts=[];
 let start=m-4-rnd(9);
 const vals=Array.from({length:k},(_,i)=>i%2);
 if(k%2===1)vals[k-1]=2;
 for(let i=0;i<k;i++){starts.push(start);old.push({s:mod(start+gap[i],m),l:long[i],a:vals[i]});start+=long[i]+gap[i];}
 const shifts=Array.from({length:k},()=>rnd(5)-2);
 for(let i=0;i<k;i++){
  const s=starts[i]+shifts[i];
  const end=(i+1===k?starts[0]+m:starts[i+1])+shifts[(i+1)%k];
  fresh.push({s:mod(s+gap[i],m),l:end-s-gap[i],a:vals[i]});
 }
 const rot=rnd(k), f=[...fresh.slice(rot),...fresh.slice(0,rot)];
 const r=test(old,f,m,3);
 tests++;cross+=r.cross;components+=r.wrapPairs;
 if(new Set(vals).size<k)repeated++;
 if(old.some(z=>z.s+z.l>m)&&f.some(z=>z.s+z.l>m))wrapstraddles++;
}
const two=pairComponents({s:8,l:14},{s:18,l:14},20);
if(two.length!==2)throw Error("did not test seam double component");
const ambiguity=pairComponents({s:0,l:40},{s:0,l:20},60).concat(pairComponents({s:0,l:40},{s:20,l:20},60));
if(ambiguity.length!==2||ambiguity.some(x=>x!==20))throw Error("adjacent-equal counterexample");
const P={exactBijections:tests,repeatedOffsetBijections:repeated,nonDangerousWrongLabelOverlapPairs:cross,bothFamiliesStraddlingSeam:wrapstraddles,explicitTwoComponentsOneCircularPair:two,adjacentEqualAmbiguityLengths:ambiguity};
if(typeof text==="function")text(P);else console.log(P);
