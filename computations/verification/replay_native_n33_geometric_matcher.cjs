console.log(JSON.stringify((()=>{
const g=(a,b)=>{if(a<0n)a=-a;while(b){const t=a%b;a=b;b=t;}return a||1n;};
const Q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);const s=g(a,b);return[a/s,b/s]};
const S=(...xs)=>xs.reduce(([a,b],[c,d])=>Q(a*d+b*c,b*d),Q(0));
const M=(...xs)=>xs.reduce(([a,b],[c,d])=>Q(a*c,b*d),Q(1));
const I=([a,b])=>Q(b,a),N=([a,b])=>Q(-a,b),SQ=a=>M(a,a);
const L=([a,b],[c,d])=>a*d<b*c;
const ck=(b,s)=>{if(!b)throw Error(s)};
const kp=Q(56467,1000000), piL=Q(314,100), pp=Q(41), D=Q(41,5);
const shortInherited=M(S(Q(79979,1000000),N(Q(15785,1000000))),I(Q(12)));
const qc=S(M(Q(81,100),kp,Q(5188,1000),I(piL),I(pp)),Q(500,10000000),Q(1,1000000));
const comm=M(Q(4),Q(213568,1000000000),S(M(Q(2,3),Q(160,1000)),M(Q(1,4),Q(2159,1000)),M(Q(8,15),Q(18131,1000000))));
const sh=S(shortInherited,qc,comm);
ck(L(sh,Q(7805,1000000)),"common arbitrary-Lipschitz short budget");
const ep=S(Q(2060,1300000),Q(15785,12000000));
const micro=M(D,S(M(ep,Q(1,4)),M(sh,I(M(Q(2),piL)))));
ck(L(micro,Q(1614,100000)),"common circular unfolded matcher bound");
const upl=Q(3141592,1000000);
const er=[{a2:Q(224303,1000000000),a:Q(14978,1000000),q2:Q(141372,1000000000),ov:Q(779,100000),comb:Q(2449,100000),goal:Q(1721,1000000)},{a2:Q(74451,1000000000),a:Q(8629,1000000),q2:Q(84323,1000000000),ov:Q(4980,1000000),comb:Q(1565,100000),goal:Q(898,1000000)}];
for(const {a2,a,q2,ov,comb,goal} of er){
 ck(L(a2,SQ(a)),"E/R residual root");ck(L(S(a2,q2,M(Q(2),a,ov)),SQ(comb)),"masked first leg sum");
 ck(L(M(SQ(M(D,I(M(Q(2),upl)))),SQ(S(comb,Q(7293,1000000)))),goal),"masked unfolded residual");
}
const show=([a,b])=>Number(a*10n**15n/b)/1e15;
return {eShort:show(sh),ePre:show(ep),micro:show(micro)};
})(),null,2));
