// Bare diagonal log-covariance constant: integer fixed-point and primitive counts.
const M=220, Dig=70, B=10n**BigInt(Dig);
const F=[0n],P=[0n];
let tPrev=2n,t=6n,total=0n,protectedSum=0n,protectedAbel=0n;
for(let m=1;m<=M;m++){
 F[m]=t-2n; [tPrev,t]=[t,6n*t-tPrev];
 let v=F[m],rep=0n;
 for(let d=1;d<m;d++)if(m%d===0){v-=P[d];rep+=BigInt(m-d)*P[d];}
 if(m%2===0){const k=m/2; const C=20+32*(k%2===0?1:-1)+16*([1,0,-1,0][k%4]); protectedSum+=B*BigInt(C)/(BigInt(m*m)*F[m]); protectedAbel+=B*BigInt(C)/F[m];}
 if(v<0n || v%BigInt(m)!==0n)throw Error('primitive count');
 P[m]=v;total+=B*rep/(BigInt(m*m)*F[m]);
}
const tailUp=5n*B/(2n**BigInt(M))+1n;
const dec=x=>"0."+x.toString().padStart(Dig,"0");
console.log({protectedAbelCenter:"-"+dec(-protectedAbel),protectedCenter:"-"+dec(-protectedSum), protectedError:dec(BigInt(M)+68n*tailUp), absoluteConstantLower:dec(total),absoluteConstantUpper:dec(total+BigInt(M)+tailUp),M,tailUpper:dec(tailUp)});
if(total<=0n || protectedSum>=0n || protectedAbel>=0n)throw Error('wrong sign of a verified series');
