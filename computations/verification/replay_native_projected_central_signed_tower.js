"use strict";
const p=41n, N=1681n,T=205n,q=841n;
function mod(a,b){return (a%b+b)%b;}
function J(s){
  const u=mod(s,T);
  if(u===0n)return (p-1n)*(2n*N*N-N)/p;
  const g=u%5n===0n?p:1n;
  return 2n*(p-1n)*(N*g+g*g-g)/p;
}
const numerator=[0,0,0,0,0];
const corr=Array(33).fill(0n);
const w=s=>BigInt(s*(9-Math.abs(s)));
for(let s=-8;s<=8;s++)for(let t=-8;t<=8;t++)corr[s-t+16]+=w(s)*w(t);
for(let s=-16;s<=16;s++)numerator[(s%5+5)%5]+=Number(corr[s+16]);
if(numerator.join()!=="80,20,-60,-60,20"||corr[16]!==3936n)throw Error("autocorrelation");
const M=[0n,1n,2n].map(j=>corr.reduce((acc,h,i)=>acc+h*J(BigInt(i-16)+j*q),0n));
if(M.join()!=="21164232960,2688000,-8064000")throw Error("harmonics");
const full=2n*M[1]-M[0]-M[2];
if(full!==-5508019n*3840n||full+250920n*57600n>=-116281n*57600n)throw Error("final subtracted bound");
// Everything below is rational. The common denominator for Ward and terminal
// errors is Z^2. The IPR guard uses denominator Z^2 before squaring.
const Z=10n**80n;
for(let n=2;n<=23;n++){
  const nBig=BigInt(n),N=p**nBig,T=5n*N/p,h=8n*T,L=2n*N*N-N,F=L*40n/41n;
  const lo=2n*N,hi=2n*(N*p+p*p-p),d=8n*N,a=5n*N, x=(16n*N+68n)*d;
  const bare=40n*(3936n*(L-hi)-20n*(hi-lo)),bd=41n*57600n;
  const I0=8n*nBig+1n,C=2n*nBig*N,K=16n*T;
  // b h < .02, e^(b h) <= 1/(1-b h), b = 4604 N/(1000 Z).
  if (!(50n*4604n*h*N < 1000n*Z)) throw Error('Dyson exponent '+n);
  if (!(4604n*1000n*Z < 5000n*(1000n*Z-4604n*h*N))) throw Error('Dyson coefficient '+n);
  if (!(10n*T*d < Z)) throw Error('Riesz gap '+n);
  const w1=4n*T*I0*h*(2n*N-1n)*a;
  const w2=72n*h*T*(2n*N-1n)*a*a*64n*C;
  const te=F*16n*((x+16n*T*d)*Z+16n*T*T*d*d);
  const I=I0*(Z+3n*T*d)**2n;
  const op=4n*K*(I*I+I*Z*Z);
  const margin=bare*Z**4n-bd*((w1*Z+w2+te)*Z*Z+op);
  const den=N*N*bd*Z**4n;
  if (n>=4 && n<=23 && !(8n*margin>den)) throw Error('uniform margin '+n);
  if (n===3 && !(1000n*margin>59n*den)) throw Error('n3 margin');
  if (n===23 && !(1000000n*margin>125059n*den)) throw Error('n23 sharp margin');
}

// Independent positive rational comparisons for the enhanced n=24 guard.
function requireThat(value,label){if(!value)throw Error(label);}
{
 const n=24n,N=p**n,T=5n*N/p,h=8n*T,C=(40n*n-31n)*N/p,I0=8n*n+1n;
 const d=8n*N,b=4604n*N;
 const q=(N+1n)/2n;
 let diffs=0;
 for(let j=-2n;j<=0n;j++)for(let ell=-16n;ell<=16n;ell++){
   const shift=ell+j*q;
   requireThat((shift%T===0n)===(j===0n && ell===0n),'n24 exact scalar aperture');
   if(shift%T!==0n && shift%5n===0n)requireThat(shift%p!==0n,'n24 exact nonzero aperture depth');
   diffs++;
 }
 requireThat(diffs===99,'n24 complete aperture');
 for(const y of [1n,2n,5n,6n,7n,8n,9n])requireThat(2n*y*y%p!==0n,'n24 position unit');
 for(const y of [0n,1n,6n,7n,8n])requireThat((1n-2n*y*y)%p!==0n,'n24 nonaxis unit');
 const B=1000n*Z;
 // Exponent and split collision factor: exp(bh/B)<1.012 and HS ratio <.1.
 requireThat(b*h*100000n<1165n*B,'n24 exponent');
 requireThat(1165n*1012n<12n*100000n,'n24 exp reciprocal');
 requireThat(5n*1000n**2n<929n*74n**2n,'n24 position ratio');
 requireThat(1012n*(4444n*74n+160n*1000n)<100000n*5000n,'n24 HS ratio');
 requireThat(72n*h*T*(2n*N-1n)*1600n*C*1000n<4173n*Z*Z*N*N,'n24 Ward2 crude');
 requireThat(4n*b*(2n*N-1n)*T*(4n*h+8n*N)*1000n<28n*5n*B*N*N,'n24 Ward1 linear');
 requireThat(4n*T*I0*h*(2n*N-1n)*5n*1000n<2381n*Z*N,'n24 Ward1 crude');
 requireThat(2381n*4604n*1165n*1012n<13n*5000n*100000n*1000n*2n,'n24 Ward1 tail');
 // .028 + .013 + .04173 < .083. Pair this nuclear cap with the full
 // operator-norm terminal change, not with a Hilbert-Schmidt approximation.
 const sn=T*d, xWard=(16n*N+68n)*d;
 requireThat(10n*sn<Z,'n24 contour');
 requireThat(83n*((xWard+16n*sn)*Z+16n*sn*sn)<32n*Z*Z,'n24 cross below .008');
 // For u = j/k, an exact upper exponential is
 // E(u) = 1+u+u^2/[2(1-u/3)].
 function expUpper(j,k){return [2n*(3n*k-j)*(k+j)+3n*j*j,2n*k*(3n*k-j)];}
 requireThat(2302n*N*(9n*N+35n+4n*T)*100000n<2831n*2n*B,'n24 terminal x');
 requireThat(b*T*1000000n<1456n*B,'n24 terminal y');
 const [xe,xd]=expUpper(2831n,100000n),[ye,yd]=expUpper(1456n,1000000n);
 const num=xe*yd,den=xd*(2n*yd-ye);
 requireThat(den>0n && num*1000000n<den*1030226n,'n24 combined remainder upper');
 // Above: R < 1.030226 - 1 - .02831 - .001456 = .00046.
 requireThat(8n*(2n*N+1n)*T*(42n*N-37n)*46n*1000n<8n*5n*100000n*N**3n,'n24 terminal nonlinear below .008');
 requireThat(2n*p*p*I0*T+2n*N<N*T,'n24 nonzero D2 clock average below one');
 requireThat(8n*T*30000n*(I0*(N+1n)+N)*10n**35n<1000000n*N**3n,'n24 terminal linear below 1e-35');
 const I=I0*(Z+3n*sn)**2n;
 requireThat(64n*T*(I*I+I*Z*Z)*10n**30n<N*N*Z**4n,'n24 opposite below 1e-30');
 const hi=2n*(N*p+p*p-p),lo=2n*N;
 const BM=40n*(3936n*(2n*N*N-N-hi)-20n*(hi-lo));
 requireThat(BM*100000n>13333n*41n*57600n*N*N,'n24 bare above .13333');
 requireThat(13333n-8300n-800n-800n-1n>3300n,'n24 final margin above .033');
}
console.log(JSON.stringify({harmonic_numerators:M.map(String),denominator:57600,levels_verified:[2,24],uniform_normalized_upper:"<-0.033",levels4to23_normalized_upper:"<-0.125",level23_normalized_upper:"<-0.125059",level24_normalized_upper:"<-0.033",scope:"projected central only"}));
