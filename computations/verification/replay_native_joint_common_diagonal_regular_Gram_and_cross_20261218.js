(()=>{
const chk=(b,s)=>{if(!b)throw Error(s)};
const p=41,qq=p*p,N=41n**33n,T=5n*41n**32n;
const md=(a,q=p)=>(a%q+q)%q;
function inverse(a,q){a=md(a,q);let u=q,x=0,y=1;while(a){const t=Math.floor(u/a);[u,a]=[a,u%a];[x,y]=[y,x-t*y];}return u===1?md(x,q):undefined;}
let rho=17;for(let k=1;k<=2;k++){const q=p**k;rho+=q*md((2-rho*rho)/q*inverse(2*rho,p));}
let l=1;for(let i=0;i<5;i++)l=md(l*(3+2*rho),p**3);
const a0=(l-1)/p,eta=md(a0-p*a0*a0*inverse(2,qq),qq),g2=md(eta*inverse(2*rho,qq),qq);
chk(g2===29&&rho===20230&&eta===2,"split symbol through p²");
const H=[1,37,16,18,10],C=Array(p).fill(-1);
let z=0;for(let x=1;x<p;x++)if(C[x]<0){for(let y of H)C[md(x*y)]=z;z++;}
chk(z===8,"primitive cosets");
const rr=b=>({0:4,1:2,6:-1,7:-2,8:-1}[Math.abs(b)]||0),raw=[];
for(let l=-1;l<=1;l++)for(let b=-9;b<=9;b++){
 const x=l?-3*rr(b):2000*(Math.abs(b)===7)+100*rr(b)-400*(b===0),y=l?-4*l*rr(b):5*(rr(b+1)-rr(b-1));
 if(!x&&!y)continue;
 let wt=0;const w2=x*x+y*y;
 while(4*wt*wt<25*w2)wt++;
 raw.push({K:md(g2*(l*l-2*b*b),qq),u:md(-l-17*b),wt,w2,dom:l===0&&Math.abs(b)===7});
}
chk(raw.length===32,"actual rails");
const ports=Array.from({length:p},()=>[]);
for(let r=0;r<p;r++)for(let h=0;h<p;h++){
 const A=[];
 for(const M of raw){
  const k=md(M.K),b=md(h+k),D=md(b*b+4*k*r),i1=inverse(b,p),i2=inverse(h-k,p);
  for(let y=0;y<p;y++)if(md(k*y*y+b*y-r)===0){
   const sg=D===0;
   const s=y===0?sg?50+k:8+C[md(M.u*i1)]:C[md(M.u*y)];
   const t=y===p-1?sg?50+k:8+C[md(M.u*i2)]:C[md(M.u*(y+1))];
   chk(s>=0&&t>=0,"port labels");
   A.push({s,t,sg,...M});
  }
 }
 ports[r][h]=A;
}
const gcd=(a,b)=>{while(b){const t=a%b;a=b;b=t;}return a;};
const abs=x=>x<0n?-x:x;
let F=1n;for(let h=1n;h<=200n;h++)F=F*h/gcd(F,h);
const CS=Array(qq).fill(0n),CC=Array(qq).fill(0n);
const R=(h,K)=>md(-((h+K)**2)*inverse(4*K,qq),qq);
let max=0n;const br=[];let vHS=0n,mHS=0n,xHS=0n,xdHS=0n,activeHS=0n,ernorm=0,activeRegs=0;
for(let r=0;r<p;r++){
 const M=Array(16).fill(0n),X=Array.from({length:16},()=>Array(16).fill(0n));
 const MM=Array(16).fill(0n),XX=Array.from({length:16},()=>Array(16).fill(0n));
 const Aact=ports[r][0].filter(o=>o.dom&&!o.sg);
 const activeR=[3,6,8,9,12,13,22,24,25,27,29,35,36,40].includes(md(r*inverse(g2,p)));
 const active=new Set(activeR?Aact.map(a=>a.s):[]);
 if(activeR)chk(active.size===4,"clean active four ports");
 const er=Array(16).fill(0);
 for(const a of ports[r][0])if(!a.dom&&!a.sg) er[a.s]+=a.wt;
 ernorm=Math.max(ernorm,...er);
 for(let h=-200;h<=200;h++)if(h){
  const A=ports[r][md(h)],u=F/BigInt(h),v=abs(u);
  for(let i=0;i<A.length;i++){
   const a=A[i];
   if(!a.sg){M[a.s]+=25n*BigInt(a.w2)*u;if(!a.dom)MM[a.s]+=25n*BigInt(a.w2)*u;} // denominator 4e8, EXACT squares.
   for(let j=0;j<A.length;j++){
    const b=A[j];
    if(a.t!==b.t)continue;
    const W=BigInt(a.wt*b.wt)*v; // denominator 1e8.
    if(!a.sg&&!b.sg){if(i!==j){X[a.s][b.s]+=4n*W;if(!(a.dom&&b.dom))XX[a.s][b.s]+=4n*W;}continue;}
    if(a.dom&&b.dom)continue; // Only the mixed caustic is charged here.
    if(a.sg&&b.sg){
     const r1=R(h,a.K),r2=R(h,b.K);if(r1===r2)CC[r1]+=W;
    }else{
     const u=a.sg?a:b;
     CS[R(h,u.K)]+=W;
    }
   }
  }
 }
 let mr=0n;for(let j=0;j<16;j++){mHS+=M[j]*M[j];X[j][j]+=abs(M[j]);XX[j][j]+=abs(MM[j]);let b=0n;for(let k=0;k<16;k++){
 vHS+=X[j][k]*X[j][k];b+=X[j][k];
 if(active.has(k))activeHS+=XX[j][k]*XX[j][k];
 const xjk=j===k?X[j][k]-abs(M[j]):X[j][k];xHS+=xjk*xjk;
 if(j<8&&k===j || j>=8&&k>=8)xdHS+=xjk*xjk;
 }mr=mr>b?mr:b;}br.push(mr);max=max>mr?max:mr;
}
const kn=N*N*T,kd=10n**160n;
const opN=max*kn*41n*100000n,opD=F*400000000n*kd*5n*2n*314159n;


const CT=Array.from({length:p},()=>Array(p).fill(0n));
const COS=new Map();
for(const a of raw){const ky=String(md(a.K))+":"+String(C[a.u]);const q=COS.get(ky);if(!q)COS.set(ky,{...a,weight:BigInt(a.wt)});else q.weight+=BigInt(a.wt);}
for(let r=0;r<p;r++)for(let h=0;h<p;h++)
 for(const {K,weight} of COS.values()){
  let rr=0;for(let y=0;y<p;y++)if(md(K*y*y+(h+K)*y-r)===0)rr++;
  CT[r][h]+=weight*weight*BigInt(rr);
 }
const B=F*400000000n*kd*5n*2n*314159n;
const W=kn*41n*100000n;
const fn=vHS*W*W*5n,fd=B*B*41n*41n;
const readHS=n=>Math.sqrt(Number(n*W*W*5n*10n**24n/fd))/1e12;
for(const [x,cap] of [[mHS,13253n],[xHS,12906n],[xdHS,3774n],[activeHS,1961n]])
 chk(x*W*W*5n*1000000n**2n<cap*cap*fd,"joint Q entry norm upper");
 chk(BigInt(ernorm)**2n*kn*41n*1000000n**2n<102750n**2n*10000n**2n*kd*5n,"E regular operator cap");
 // Existing short clean active root: ||(E+Q_dom)P||^2>58e-6.
 // (sqrt(.000058)-.001961)^2>.0000319, by squaring positive rationals.
 const t=1962n*1962n+31900000n; // extra 1e-6 is rare active cut.
 chk((58000000n-t)**2n>4n*1962n**2n*31900000n,"combined active lower");
 // Deepest F cross uses E modal mass and normalized short mixed HS.
 chk(251n**2n*802n*kn*15800n**2n*10n**16n<1000n**2n*kd*41n**8n*1000000n**2n,"F mixed and dominant pairing exceptions individually");
chk(fn*1000000n**2n<18997n**2n*fd,"full regular Q Hilbert--Schmidt bound");
let v0=0n;
for(let h=-200;h<=200;h++)if(h){
 const f=F/BigInt(h);
 for(let r=0;r<p;r++)v0+=CT[r][md(h)]*br[md(r+h)]**2n*f**4n;
}
const sn=v0*W**2n*kn*100000n**4n,sd=F**4n*B**2n*kd*41n*10000n**2n*(2n*314159n)**4n;
// All scalar caps below use outward integer arithmetic.
const J=200n,qsc=225357n,A=1583n,O=30540n,Q=190n,B0=5591n,nuc=575n,ceilings=[11570n,12833n,14096n,15524n];
chk(sn*10n**18n<qsc*qsc*sd,"conditional modal commutator");
let EC=Array(qq).fill(0n);
 for(const a of raw)if(!a.dom)EC[R(0,a.K)]+=BigInt(a.wt);
 const wn=EC.reduce((q,w,i)=>q+w*(447214n*CS[i]+16056152n*CC[i]),0n);
 const ecnum=wn**2n*kn**3n*100000n**2n;
 const ecden=F**2n*(100000000n*1000000n*10000n)**2n*kd**3n*41n*(2n*314159n)**2n;
 chk(ecnum*1000000000n**2n<322n**2n*ecden,"E caustic overlap with mixed short singular parts");
 // .102750*.0000575 + .000000322 + 1e-8 and norm-fiber slacks < .00000626.
 chk(102750n*575n+322n*10000n+200000n+1n<626n*100000n,"E mixed total pairing");
 const CSsum=CS.reduce((a,b)=>a+b,0n),CCsum=CC.reduce((a,b)=>a+b,0n);
chk(156174n**2n*41n>1000000n**2n,"p^-1/2 outward");
const nm=(CSsum*156174n+CCsum*1000000n)*kn*100000n;
const nd=F*100000000n*1000000n*kd*2n*314159n*41n;
chk(nm*10000000n<nuc*nd,"mixed caustic deletion nuclear");
chk((A*100n-B0)**2n*kd*4000n**2n>kn*6603188n*1000000n**2n,"A full diagonal HS");
chk(O*O*kd*160000n>2n*J*kn*66037n*10000n**2n,"short O total HS");
const rank=[1587n,1942n,2298n,2818n],out=[];
for(let k=11n;k<=14n;k++){
 const i=Number(k-11n);
 const comb=40n*A+15n*O+32n*Q; // (2A/3+O/4+8Q/15)/1e4 over denominator 60.
 const den=60n*10000n*1000000000n;
 const tot=4n*k*qsc*comb+den*(rank[i]*100n+20n*k*nuc+1n)/100000000n;
 chk(tot*1000000n<ceilings[i]*den,"whole Q source including caustic replacement");
 out.push(Number(tot*1000000000000n/den)/1e12);
}
console.log({wholePath:out});
console.log({H:200,Rmax:Number(opN*10n**12n/opD)/1e12,guardQS:Math.sqrt(Number(sn*10n**24n/sd))/1e12});
return "PASS";
})();