/*
 * Exact BigInt half-angle grid certificate for uniform Hessian rank one.
 * This replay does not test the canonical-map or asymptotic trace proofs.
 */
'use strict';
const M=20000n, abs=x=>x<0n?-x:x;
let first=0,second=0;
for(const sign of [-1n,1n])for(let t=-M;t<=M;t++){
 let D=M*M+t*t, X=sign*(M*M-t*t), Y=sign*2n*M*t, C=1n,S=0n;
 for(let j=0;j<7;j++) [C,S]=[C*X-S*Y,C*Y+S*X];
 const D7=D**7n,D8=D7*D,D9=D8*D;
 const r=(D7-C)*(D+X),rp=7n*S*(D+X)-(D7-C)*Y,rpp=49n*C*(D+X)-14n*S*Y-(D7-C)*X;
 const b=(D7+C)*(D-X),bp=-7n*S*(D-X)+(D7+C)*Y,bpp=-49n*C*(D-X)-14n*S*Y+(D7+C)*X;
 const vpp=-4900n*C*D*D+rpp*(10n*D+Y)+2n*rp*X-r*Y;
 if(abs(vpp)>=abs(bpp)*D+8n*D9)first++;
 else if(50n*b>=D8&&50n*abs(bp)>=D8)second++;
 else throw Error("gap failure "+String(t));
}
if (first !== 79804 || second !== 198) throw Error('unexpected certificate counts');
console.log(`PASS: ${first} curvature cases and ${second} mixed cases.`);
