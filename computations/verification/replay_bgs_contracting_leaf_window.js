#!/usr/bin/env node
"use strict";
// Exact finite checks for true contracting-leaf Weyl dispersion. No native simulation.
const need=(b,msg)=>{if(!b) throw new Error(msg);};
const abs=a=>a<0n?-a:a;
const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a;};
const F=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);need(b>0n,"denominator");const g=gcd(a,b);return [a/g,b/g];};
const add=(a,b)=>F(a[0]*b[1]+a[1]*b[0],a[1]*b[1]);
const sub=(a,b)=>add(a,[-b[0],b[1]]);
const mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]);
const div=(a,b)=>{need(b[0]>0n,"positive divisor");return F(a[0]*b[1],a[1]*b[0]);};
const lt=(a,b)=>a[0]*b[1]<a[1]*b[0];
function lnBracket(x,J=96) {
  const a=div(sub(x,F(1)),add(x,F(1))), a2=mul(a,a);
  let p=a, S=F(0);
  for(let j=0;j<J;j++) {S=add(S,div(p,F(2*j+1)));p=mul(p,a2);}
  S=mul(F(2),S);
  // p is now a^(2J+1), the first omitted power.
  const T=div(mul(F(2),p),mul(F(2*J+1),sub(F(1),a2)));
  return [S,add(S,T)];
}
const ln6=lnBracket(F(6)), ln2=lnBracket(F(2)), ln41=lnBracket(F(41));
need(lt(ln6[1],F(1792,1000)),"log 6 upper");
need(lt(ln2[1],F(694,1000)),"log 2 upper");
need(lt(F(37,10),ln41[0]),"log 41 lower");
const slack=sub(sub(sub(F(2,3),F(1,100)),F(51,100)),
                mul(F(163,2000),F(1792,1000)));
const logFixed=add(F(694,1000),F(896,1000));
need(lt(F(618,1000000),slack),"positive per-half .163 exponent slack");
need(lt(logFixed,mul(mul(F(700),F(37,10)),slack)),
     "absorb 2 sqrt(6) at every 41^n, n>=700");
const lo=F(58,10), hi=F(583,100), eps=F(1,10000), slope=F(1,100);
need(lt(mul(F(14,10),F(14,10)),F(2)) &&
     lt(F(2),mul(F(1415,1000),F(1415,1000))),"sqrt(2) bracket");
need(lt(add(hi,mul(F(2),eps)),F(6)),"adapted first derivative cap");
const onePlusSlope=add(F(1),slope);
const x=mul(eps,onePlusSlope);
const de=sub(lo,x);
const horizontal=div(add(F(1),x),lo);
const vertNum=add(div(slope,lo),x);
const graphContraction=add(add(div(F(1),lo),eps),mul(vertNum,div(eps,de)));
need(lt(horizontal,F(1,4))&&lt(add(div(F(1),lo),x),F(1,4)),"horizontal quarter");
need(lt(div(vertNum,de),slope)&&lt(graphContraction,F(1,4)),"holomorphic graph transform");
need(lt(F(25),mul(de,de))&&lt(F(6,25),F(1)),"C1 line-field contraction");
const sqrt2Upper=F(1414215,1000000);
need(lt(F(2),mul(sqrt2Upper,sqrt2Upper)),"sharper sqrt2 upper");
const lnLambdaUpper=add(lnBracket(add(F(3),mul(F(2),sqrt2Upper)))[1],F(9000,10n**80n));
need(lt(lnLambdaUpper,F(1763,1000)),"TRACE-843 log Lambda");
need(lt(add(F(501,1000),mul(F(560,2000),lnLambdaUpper)),F(99464,100000)),
     ".560 TRACE-843 half-cover strict margin");
function mod(a,m){return (a%m+m)%m;}
function phase(a,b,j){return a*(2*j+b);}
let productChecks=0, aliasChecks=0;
for(const N of [3,5,41]){
  const modPhase=2*N;
  for(let a=-3;a<=3;a++) for(let b=-3;b<=3;b++) {
    for(let c=-3;c<=3;c++) for(let d=-3;d<=3;d++) {
      for(const j of [0,1,N-1]){
        const left=phase(a,b,j)+phase(c,d,mod(j+b,N));
        const right=phase(a+c,b+d,j)+b*c-a*d;
        need(mod(left-right,modPhase)===0,"ordinary Weyl multiplication");
        productChecks++;
      }
    }
    for(let r=-2;r<=2;r++) for(let s=-2;s<=2;s++) for(const j of [0,1,N-1]){
      const left=phase(a+N*r,b+N*s,j)-phase(a,b,j);
      const right=N*(a*s+b*r+r*s);
      need(mod(left-right,modPhase)===0,"odd alias sign");
      aliasChecks++;
    }
  }
}
console.log(JSON.stringify({result:"PASS", rationalLogTerms:96, exactExplicitPlanckClock:"0.163", minimumTowerDepth:700, productChecks,aliasChecks, scope:"finite arithmetic only"}));
