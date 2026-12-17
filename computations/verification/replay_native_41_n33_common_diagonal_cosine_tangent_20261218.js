"use strict";
// Exact one-variable tangent certificate for TRACE-834 common diagonal.
// No native spectrum, production trace, or physical clock comparison.
const ck=(x,name)=>{if(!x)throw Error(name);};
const abs=x=>x<0n?-x:x;
const T=10n**18n,D=10n**8n,period=628318531n;
const quo=200n,step=D/quo,eps=200n;
const fact=[1n];for(let j=1n;j<=46n;j++)fact.push(j*fact.at(-1));

function logatan(a,scale){
  let s=0n;
  for(let j=0n;j<22n;j++){
    const k=2n*j+1n;
    s+=(j%2n?-1n:1n)*(scale/(k*a**k));
  }
  ck(43n*a**45n>scale,"arctan remainder bounded by two units");
  return s;
}
const P=10n**24n;
const piMid=16n*logatan(5n,P)-4n*logatan(239n,P),piErr=480n;
ck((piMid-piErr)*10n**8n>P*314159265n&&(piMid+piErr)*10n**8n<P*314159266n,"Machin enclosure");
ck(4n**42n*T<fact[42],"cos Taylor remainder below one unit");
ck(4n**43n*T<fact[43],"sin Taylor remainder below one unit");

// Reduce by the rational period 6.28318531: |period-2pi|<1.0e-8.
// With shift bound 6 its trig error is below 6e-8. 1e-7 also covers
// all exact-integer term-truncation errors and the Taylor remainder.
function trig(z,sine=false){
  const j=BigInt(Math.round(Number(z)/Number(period)));
  const a=z-j*period;
  ck(abs(j)<=6n&&abs(a)<4n*D,"range reduction checked exactly");
  let s=0n;
  for(let n=0;n<=20;n++){
    const d=2*n+Number(sine),q=(a**BigInt(d))*T/(D**BigInt(d)*fact[d]);
    s+=(n%2?-q:q);
  }
  return [s-10n**11n,s+10n**11n];
}

const angles=[33682639n,36744697n,39806755n,42868814n];
const Cs=[40n,100n,165n,232n],out=[];
const p=41n,N=p**33n,kapN=N*N*(5n*p**32n),kapD=10n**160n;
ck(5646612n*kapD<kapN*10n**8n&&kapN*10n**8n<5646613n*kapD,"kappa interval");
const ss=100n**2n*5n*100000000n,dd=10000000n;
for(let i=0;i<4;i++){
  const k=BigInt(11+i),w=angles[i],x=w*10n,c=Cs[i];
  ck((w-20n)**2n*ss<k*k*45n**2n*41n*5646612n*dd*dd
      &&(w+20n)**2n*ss>k*k*45n**2n*41n*5646613n*dd*dd,"true k w0 inside x +/- 2e-6");
  // For |u|<=1/8, the whole segment stays in (pi/2,3pi/2).
  ck(2n*(x-eps-D/8n)>314159266n&&2n*(x+eps+D/8n)<3n*314159265n,"small u via convexity");
  // For |u|>=32 use c u²-2-|u|; it is positive and increasing.
  ck(c*32n*32n>34000n&&2n*c*32n>1000n,"large u bound");
  const [co0,co1]=trig(x),[si0,si1]=trig(x,true);
  let worst=null,cells=0;
  for(let m=25n;m<=6400n;m++)for(const sgn of [-1n,1n]){
    const u=sgn*m*step,v=abs(u)+step;
    const [cj]=trig(x+u);
    const raw=(cj-co1)*D*D*1000n+(u<0n?si1:si0)*u*D*1000n+c*u*u*T;
    // |dF/du| <= (1+2c)|u| and |dF/dx| <= 2+|u|.
    const gap=raw-(1000n+2n*c)*v*step*T-eps*(2n*D+v)*T*1000n;
    ck(gap>0n,"positive full real-u cell");
    if(worst===null||gap<worst)worst=gap;
    cells++;
  }
  out.push({k:Number(k),cells,minimumDirectedMargin:Number(worst*10n**9n/(T*1000n*D*D))/1e9});
}
console.log(JSON.stringify(out));
