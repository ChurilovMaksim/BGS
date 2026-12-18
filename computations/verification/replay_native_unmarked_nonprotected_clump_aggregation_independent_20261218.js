"use strict";
// Exact finite check of marked-start aggregation incl. full cyclic coverage.
const ck=(b,m)=>{if(!b)throw Error(m)}, mod=(a,m)=>(a%m+m)%m;
const bits=(n,x)=>Array.from({length:n},(_,i)=>(x>>i)&1);
let words=0,events=0,properGroups=0,fullGroups=0,adjacentCover=0;
function rec(first,last,r,ok){
 const hit=[-1],C=[-1];for(let j=1;j<=last-first;j++){
  const get=t=>t>=0?C[t]:0;
  C[j]=ok(first+j)?get(j-r):C[j-1];hit[j]=C[j]-C[j-1];
  ck(C[j]===0||C[j]===-1,"prefix recurrence range");
 }
 return {hit,C};
}
for(let m=4;m<=9;m++)for(let r=2;r<=Math.min(4,m-1);r++)for(let w=0;w<(1<<r);w++)for(let x=0;x<(1<<m);x++){
 const X=bits(m,x),W=bits(r,w),matches=i=>W.every((v,j)=>X[mod(i+j,m)]===v);
 const S=Array.from({length:m},(_,i)=>i).filter(matches);
 const full=new Map(),proper=new Map();let exact=0;
 for(let mask=1;mask<(1<<S.length);mask++){
  const picked=S.filter((_,i)=>mask&(1<<i)),c=picked.length,sign=(c%2?-1:1);exact+=sign;events++;
  const gap=picked.map((p,j)=>j+1<c?picked[j+1]-p:picked[0]+m-p);
  if(gap.every(q=>q<r)){
   const i=picked[0];full.set(i,(full.get(i)||0)+sign);continue;
  }
  const ends=[];
  for(let j=0;j<c;j++)if(gap[mod(j-1,c)]>=r){
   const first=picked[j];let k=j,last=first;
   while(gap[k]<r){last+=gap[k];k=mod(k+1,c);}
   ends.push([first,last]);
  }
  ends.sort((a,b)=>a[0]-b[0]);
  const key=JSON.stringify(ends);
  proper.set(key,(proper.get(key)||0)+sign);
 }
 ck(exact===(S.length?-1:0),"unaggregated IE exact");
 let agg=0;
 for(const [key,value] of proper){
  const ends=JSON.parse(key);
  let score=1;for(const [a,b] of ends)score*=rec(a,b,r,matches).hit[b-a];
  ck(value===score,"proper clump coefficient");
  if(ends.length===1&&ends[0][1]-ends[0][0]+r===m)adjacentCover++;
  agg+=score;properGroups++;
 }
 for(const [i,value] of full){
  const last=m-1,lo=i+m-r+1,{C}=rec(i,last,r,matches);
  const score=(C[last-i]||0)-(C[lo-i-1]||0);
  ck(value===score&&Math.abs(score)<=1,"cyclic full cover, least raw indexed start");
  agg+=score;fullGroups++;
 }
 ck(agg===exact,"all aggregated exact event characteristic");words++;
}
ck(fullGroups>0&&adjacentCover>0,"nonvacuous full and exact-r wrap cases");
console.log("PASS exact unmarked clump aggregation",JSON.stringify({words,events,properGroups,fullGroups,adjacentCover}));
