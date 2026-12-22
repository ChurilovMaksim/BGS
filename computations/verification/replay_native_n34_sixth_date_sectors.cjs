#!/usr/bin/env node
'use strict';
const result = (() => {
const ck=(b,s)=>{if(!b)throw Error(s)};
function words(c){let ans=new Set();function go(c,w){if(c.every(x=>x===0)){ans.add(w);return;}for(let i=0;i<3;i++)if(c[i]){c[i]--;go(c,w+"ABC"[i]);c[i]++;}}go(c.slice(),"");return [...ans]}
function F(c){let p=c.every(x=>x===1)?6:c.some(x=>x===3)?1:3;let key="A".repeat(c[0])+"B".repeat(c[1])+"C".repeat(c[2]);return words(c).map(w=>[w,(w===key?p:0)-1]);}
function shape(w){let r=[];for(let a of "ABC")for(let b of "ABC")if(a<b){let k=w.split("").filter(z=>z===a||z===b).join("");if(k===a+b+a+b||k===b+a+b+a)r.push(a+b)}return r.join("*")||"1";}
let P={},cross={},PM={};
for(let i=0;i<=2;i++)for(let j=0;j<=2;j++){
 let l=3-i-j;if(l<0||l>2)continue;
 let x=[i,j,l],y=x.map(v=>2-v);
 for(let [wx,a] of F(x))for(let [wy,b] of F(y)){
  let z=shape(wx.split("").reverse().join("")+wy);P[z]=(P[z]||0)+a*b;if(!x.every(t=>t===1))PM[z]=(PM[z]||0)+a*b;
 }
}
for(let [x,y,z] of [["A","B","ABCC"],["A","C","ABBC"],["B","C","AABC"]]){
 let a=shape(x+y+z),b=shape(y+x+z);cross[a]=(cross[a]||0)+18;cross[b]=(cross[b]||0)-18;
}
const tot={...P};for(let k of Object.keys(cross))tot[k]=(tot[k]||0)+cross[k];
const target={"1":-18,"AB":6,"AC":18,"BC":6,"AB*AC":-6,"AB*BC":6,"AC*BC":-6,"AB*AC*BC":-6};
ck(Object.keys(tot).length===8&&Object.entries(target).every(([k,v])=>tot[k]===v),"balanced factorization");
ck(Object.keys(cross).length===4&&cross["1"]===-54&&["AB","AC","BC"].every(k=>cross[k]===18),"cross words");
ck(Object.keys(PM).length===7&&PM["1"]===6&&["AB","AC","BC"].every(k=>PM[k]===-4)&&["AB*AC","AB*BC","AC*BC"].every(k=>PM[k]===2),"singleton-split E3 polynomial");
const abs=n=>n<0n?-n:n,gcd=(a,b)=>{a=abs(a);b=abs(b);for(;b;){[a,b]=[b,a%b]}return a;};
const Q=(a,b=1)=>{a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}let g=gcd(a,b);return[a/g,b/g]};
const plus=([a,b],[c,d])=>Q(a*d+b*c,b*d),minus=(a,[c,d])=>plus(a,[-c,d]),
      mul=([a,b],[c,d])=>Q(a*c,b*d),div=(a,[c,d])=>mul(a,[d,c]),lt=([a,b],[c,d])=>a*d<b*c,
      sq=x=>mul(x,x),cube=x=>mul(x,sq(x)),sum=xs=>xs.reduce(plus,Q(0)),prod=xs=>xs.reduce(mul,Q(1));
const p=41n,N=p**34n,k=10n**160n/(42000n*N*N),m=5n*k,mm=Q(m),V=Q(m*(m-1n),2),Q3=Q(m*(m-1n)*(m-2n),6),
 S=Q(6603300,2n*4000n**2n),S3=cube(S),a6=sq(cube(Q(1151,1000))),beta6=Q(N**6n,10n**480n);
const B=mul(Q(10n*p**23n),plus(Q(127),Q(m+4n,5n*p**26n))),
 D=plus(mul(V,B),mul(sq(mm),plus(Q(1),Q(m,5n*p**7n))));
const pred4=mul(Q(4),mul(S3,Q3)),pred12=mul(Q(12),mul(S3,Q3)),errCross=prod([Q(4),S3,Q(m-2n),mm,B]),errFull=prod([Q(12),S3,D]);
const gammaCross=div(mul(mm,B),V);
ck(lt(gammaCross,Q(6,100000)),"pair lag relative");
ck(lt(div(errFull,pred4),Q(27,100000)),"full lag relative");
const nonOpp=prod([Q(243,2),a6,V]);
const e3Up=mul(S3,plus(mul(Q(8),Q3),mul(Q(32,3),D)));
const crossOffLo=prod([Q(4),S3,Q(m-2n),minus(minus(mul(Q(9,10),V),Q(m,5)),prod([Q(3,2),mm,B]))]);
const offNeg=minus(crossOffLo,plus(e3Up,nonOpp));
const globalNeg=minus(pred4,plus(errFull,nonOpp));
ck(lt(div(nonOpp,pred4),Q(1,10n**41n)),"distinct-date leftover");
ck(lt(prod([Q(2797,1000),S3,Q3]),offNeg),"coarse full 3-date sign");
ck(lt(prod([Q(3998,1000),S3,Q3]),globalNeg),"global full 3-date sign");
ck(lt(Q(69n,10n**16n),mul(offNeg,beta6)),"literal sixth coefficient coarse magnitude");
ck(lt(Q(988n,10n**17n),mul(globalNeg,beta6)),"literal sixth coefficient global magnitude");
function rat([a,b]){let r=Number(a*10n**30n/b)/1e30;if(!Number.isFinite(r))r=Number((a/b).toString());return r;}

const u0=Q(56,4000n**2n), Alias=Q((m-1n)*(m-2n)*(m-3n),2), badMask=minus(mul(Q(3),Q3),Alias);
const p17=Q(p**17n), T8=Q(5n*p**7n);
ck(lt(mul(Q(2),plus(Q(1),div(mul(mm,Q(p**7n)),Q(5n*p**32n)))),mul(Q(2),p17)),"low nonzero pair bound");
const fourOther=prod([Q(6400,9),a6,plus(prod([Q(2),p17,V]),mul(sq(mm),plus(Q(1),div(mm,T8))))]);
const fourMain=prod([Q(4),u0,sq(S),Alias]);
const fourAliasErr=prod([u0,sq(S),plus(mul(Q(36),D),mul(Q(44,3),badMask))]);
const fourLo=minus(fourMain,plus(fourAliasErr,fourOther)),fourHi=plus(fourMain,plus(fourAliasErr,fourOther));
const off4Lo=minus(prod([u0,sq(S),minus(prod([Q(3),Q(2797,1000),Q3]),mul(Q(68),badMask))]),fourOther);
const off4Hi=plus(prod([u0,sq(S),plus(mul(Q(3),sum([mul(Q(32,3),Q3),prod([Q(4),Q(m-2n),mm,B]),mul(Q(4),D)])),mul(Q(68),badMask))]),fourOther);
ck(lt(Q(4998n,10n**22n),mul(beta6,fourLo))&&lt(mul(beta6,fourHi),Q(5060n,10n**22n)),"full four-date positive interval");
ck(lt(Q(348n,10n**21n),mul(beta6,off4Lo))&&lt(mul(beta6,off4Hi),Q(1345n,10n**21n)),"coarse four-date positive interval");
ck(lt(Q(98802046n,10n**22n),mul(beta6,minus(globalNeg,fourHi))),"combined three+four global, directed margin");
ck(lt(Q(69n,10n**16n),mul(beta6,minus(offNeg,off4Hi))),"combined three+four coarse");
const aa=[[1,1,-6,-8],[-1,-1,-6,8]],bb=[[-1,-1,-6,-8],[1,1,-6,8]];
let xr=0,xi=0,xc=0;
for(let [x,y,a,b] of aa)for(let [z,w,c,d] of bb)if(x+z===0&&y+w===0){xr+=a*c-b*d;xi+=a*d+b*c;xc++}
ck(xr===-56&&xi===0&&xc===2,"adjacent inverse merge scalar");
return {singletonE3:PM,fourGlobal:[rat(mul(beta6,fourLo)),rat(mul(beta6,fourHi))],fourCoarse:[rat(mul(beta6,off4Lo)),rat(mul(beta6,off4Hi))],fourMain:rat(mul(beta6,fourMain)),fourAliasErr:rat(mul(beta6,fourAliasErr)),fourOther:rat(mul(beta6,fourOther)),m:String(m),cross,full:tot,lagOverM:rat(div(B,mm)),nonOppRelative:Number(div(nonOpp,pred4)[0]*10n**60n/div(nonOpp,pred4)[1])/1e60,crossMagnitude:[rat(mul(minus(pred12,errCross),beta6)),rat(mul(plus(pred12,errCross),beta6))],fullOppMagnitude:[rat(mul(minus(pred4,errFull),beta6)),rat(mul(plus(pred4,errFull),beta6))],coarseGuaranteedNegative:rat(mul(offNeg,beta6)),globalGuaranteedNegative:rat(mul(globalNeg,beta6)),coarseFactor:rat(div(offNeg,mul(S3,Q3)))};
})();
console.log(JSON.stringify(result,null,2));
