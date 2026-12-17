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
let F=1n;for(let h=1n;h<=100n;h++)F=F*h/gcd(F,h);
const CS=Array(qq).fill(0n),CC=Array(qq).fill(0n);
const R=(h,K)=>md(-((h+K)**2)*inverse(4*K,qq),qq);
let max=0n;
for(let r=0;r<p;r++){
 const M=Array(16).fill(0n),X=Array(16).fill(0n);
 for(let h=-100;h<=100;h++)if(h){
  const A=ports[r][md(h)],u=F/BigInt(h),v=abs(u);
  for(let i=0;i<A.length;i++){
   const a=A[i];
   if(!a.sg&&!a.dom)M[a.s]+=25n*BigInt(a.w2)*u; // denominator 4e8, EXACT squares.
   for(let j=0;j<A.length;j++){
    const b=A[j];
    if(a.t!==b.t||(a.dom&&b.dom))continue;
    const W=BigInt(a.wt*b.wt)*v; // denominator 1e8.
    if(!a.sg&&!b.sg){if(i!==j)X[a.s]+=4n*W;continue;}
    if(a.sg&&b.sg){
     const r1=R(h,a.K),r2=R(h,b.K);if(r1===r2)CC[r1]+=W;
    }else{
     const u=a.sg?a:b;
     CS[R(h,u.K)]+=W;
    }
   }
  }
 }
 for(let j=0;j<16;j++) max=max>abs(M[j])+X[j]?max:abs(M[j])+X[j];
}
const kn=N*N*T,kd=10n**160n;
const opN=max*kn*41n*100000n,opD=F*400000000n*kd*5n*2n*314159n;

chk(opN*1000000n<12375n*opD,"regular mixed op bound");
chk(447214n**2n*5n>1000000n**2n&&16056152n**2n*10n>2578n*1000000n**2n,"RMS and fourth root bounds");
let V=0n;for(let r=0;r<qq;r++)V+=(447214n*CS[r]+16056152n*CC[r])**2n;
const hsD=F*100000000n*1000000n*kd*2n*314159n,
      hsN2=V*(kn*100000n)**2n;

chk(hsN2*1000000n**2n<1816n**2n*hsD**2n,"singular mixed HS bound");
const cutN=14n*kn*1151n**2n*2n*201n*5188n*100000n,
      cutD=kd*1000n**3n*41n**8n*314159n;
chk(cutN*10000000000n<3n*cutD,"all-rail rare strip nuclear");
const excess=[1587n,1942n,2298n,2818n],bounds=[3844n,4404n,4965n,5690n];
const tot=[];
for(let k=11n;k<=14n;k++){
 const i=Number(k-11n),outn=k*((51100n+12375n)*1943n+1816n*45041n)+excess[i]*1000000n+300n;
 chk(outn<bounds[i]*1000000n,"combined strict cost");tot.push(Number(outn)/1e12);
}
console.log({regularOp:Number(opN*10n**12n/opD)/1e12,singularHS:Math.sqrt(Number(hsN2*10n**24n/hsD**2n))/1e12,combinedWithDomAndRank:tot});
return "PASS";
})();