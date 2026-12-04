// Independently bracket pi inside the interval used by binary64 cosine.
{
  const P=10n**40n;
  const n=40n;
  function atanInv(q) {
    let a=0n,b=0n;
    for(let k=0n;k<n;k++){
      const d=(2n*k+1n)*q**(2n*k+1n);
      const lo=P/d, hi=(P+d-1n)/d;
      if(k%2n===0n){a+=lo;b+=hi;}else{a-=hi;b-=lo;}
    }
    const next=(2n*n+1n)*q**(2n*n+1n);
    return [a,b+(P+next-1n)/next];
  }
  const a=atanInv(5n), b=atanInv(239n);
  const lo=16n*a[0]-4n*b[1], hi=16n*a[1]-4n*b[0];
  const innerLo=31415926535897925n*10n**24n;
  const innerHi=31415926535897945n*10n**24n;
  if(!(innerLo<lo&&lo<=hi&&hi<innerHi)) throw new Error('Machin pi enclosure failed');
}
{

const D=10n**30n;
function parse(s){return BigInt(s.replace('.','').padEnd(30,'0'))}
const xs=['.12523340851146891547','.36783149899818019375','.58731795428661744730','.76990267419430468704','.90411725637047485668','.98156063424671925069'];
const ws=['.24914704581340278500','.23349253653835480876','.20316742672306592175','.16007832854334622633','.10693932599531843096','.04717533638651182719'];
const P=[231n,0n,-18018n,0n,225225n,0n,-1021020n,0n,2078505n,0n,-1939938n,0n,676039n];
function evalExact(x){let v=P[12], d=1n;for(let i=11;i>=0;i--){d*=D;v=v*x+P[i]*d;}return v}
function floor(a,b){return a>=0n?a/b:(a-b+1n)/b}
function ceil(a,b){return -floor(-a,b)}
function mul(x,y){const as=[x[0]*y[0],x[0]*y[1],x[1]*y[0],x[1]*y[1]];let [a,b]=[as.reduce((a,b)=>a<b?a:b),as.reduce((a,b)=>a>b?a:b)];return [floor(a,D),ceil(b,D)]}
function derivEn(x){let v=[12n*P[12]*D,12n*P[12]*D];for(let i=11;i>=1;i--){v=mul(v,x);v=v.map(y=>y+BigInt(i)*P[i]*D);}return [floor(v[0],1024n),ceil(v[1],1024n)]}
let out=[];
for(let i=0;i<6;i++){
const c=parse(xs[i]), eps=10n**14n,x=[c-eps,c+eps], w=parse(ws[i]);
if(!(evalExact(x[0])*evalExact(x[1])<0n))throw 'no root isolation';
let v=derivEn(x);if(v[0]<=0n&&v[1]>=0n)throw 'no derivative isolation';
let ds=mul(v,v),xx=mul(x,x);let den=mul(ds,[D-xx[1],D-xx[0]]);
let W=[floor(2n*D*D,den[1]),ceil(2n*D*D,den[0])];
if(!(W[0]>w-10n**17n&&W[1]<w+10n**17n))throw 'weight isolation';
out.push([Number(W[0])/1e30,Number(W[1])/1e30]);
}
console.log('exact Legendre weight enclosures',out);

}
{

const xx=[.12523340851146891547,.36783149899818019375,.58731795428661744730,.76990267419430468704,.90411725637047485668,.98156063424671925069];
const ww=[.24914704581340278500,.23349253653835480876,.20316742672306592175,.16007832854334622633,.10693932599531843096,.04717533638651182719];
const EPS=2**(-50);
const Z=[0,0],O=[1,1];
function out(a,b){return [a-EPS*Math.abs(a)-1e-300,b+EPS*Math.abs(b)+1e-300]}
function V(a){return out(a,a)}
function add(x,y){return out(x[0]+y[0],x[1]+y[1])}
function ng(x){return [-x[1],-x[0]]}
function sub(x,y){return add(x,ng(y))}
function mul(x,y){const a=x[0]*y[0],b=x[0]*y[1],c=x[1]*y[0],d=x[1]*y[1];return out(Math.min(a,b,c,d),Math.max(a,b,c,d))}
function div(x,y){if(y[0]<=0&&y[1]>=0)throw 'division at zero';return mul(x,out(1/y[1],1/y[0]))}
function sc(x,y){return mul(x,V(y))}
function expNeg(S){if(S[0]>=70)return [0,5e-31];if(S[1]>71||S[0]<0)throw 'exp domain';let u=sc(S,-1/128),p=O,v=O;
for(let i=1;i<=18;++i){p=sc(mul(p,u),1/i);v=add(v,p)}
v=add(v,[-1e-21,1e-21]);for(let i=0;i<7;++i)v=mul(v,v);return v}
function cosRational(q){let x=sc([3.141592653589792,3.141592653589795],2*q);let v=O,p=O,xx=ng(mul(x,x));
for(let j=1;j<=18;++j){p=sc(mul(p,xx),1/(2*j*(2*j-1)));v=add(v,p)}return add(v,[-1e-23,1e-23]);}
const X=[],Y=[],W=[],aa=[];
let a=V(.005);while(a[1]<.5-1e-11){
 const h=a[1]*1.125<.5 ?sc(a,1/8):sub([.5,.5],a);
 for(let j=0;j<6;++j)for(let sg of [-1,1]){
 const xp=[xx[j]-2e-15,xx[j]+2e-15], wp=[ww[j]-2e-13,ww[j]+2e-13];
 const x=add(a,sc(mul(h,add(O,sc(xp,sg))),1/2)),y=sub(O,x);
 X.push(x); Y.push(y); W.push(mul(h,wp));aa.push(add(div([.5,.5],x),div([.5,.5],y)));}
 a=add(a,h);}
const fac=[1.,1.,2.,6.,24.,120.,720.];
function w(t,n=0){let b=sub([2,2],V(t)); if(b[1]<.055)return Array(n+1).fill([-1e-10,1e-10]);
const A=Array(n+1).fill(Z), E=A.slice(), S=A.slice(), iB=div(O,b);
for(let h=0;h<X.length;++h){let x=X[h],y=Y[h],k=mul(aa[h],iB),D=sub([2,2],mul(b,x)),F=sub([2,2],mul(b,y)),l=div([.5,.5],D),m=div([.5,.5],F);
A[0]=ng(add(k,add(l,m))); E[0]=expNeg(ng(A[0])); S[0]=add(S[0],mul(W[h],E[0]));
if(n===0)continue;
let s=div(x,D),r=div(y,F);
for(let j=1;j<=n;++j){k=ng(mul(k,iB));l=mul(l,s);m=mul(m,r);A[j]=ng(add(k,add(l,m)));let v=Z;
for(let i=1;i<=j;++i)v=add(v,sc(mul(A[i],E[j-i]),i));
E[j]=sc(v,1/j); S[j]=add(S[j],mul(W[h],E[j]));}
}
const c=S.slice();for(let j=0;j<=n;++j){let err=1e-19/((.149*b[0])**j); c[j]=add(add(mul(b,S[j]),j===0?Z:S[j-1]),[-err,err])}
const res=[];for(let j=0;j<=n;++j){let v=Z;for(let k=0;k<=j;++k)v=add(v,mul(c[k],c[j-k]));res.push(sc(v,(j%2?-1:1)*fac[j]))}
return res}

function absMax(x){return Math.max(-x[0],x[1])};
let n=200,nmid=500,D=[],mid=Z,lm=Z;
for(let i=0;i<=n;i++)D.push(w(1+i/n,2)[2]);
for(let i=0;i<nmid;i++) {
 let q=(i+.5)/nmid,v=w(1+q,5);mid=add(mid,sc(V(absMax(v[5])),1/nmid));lm=add(lm,sc(V(absMax(v[2])),q/nmid));}
let mCos=[Infinity,0];const N1=40;
for(let j=0;j<=4*N1;j++){let v=Z;
for(let i=0;i<=n;i++){let k=(j*i)%(N1*n);if(k>N1*n/2)k-=N1*n;
 let wt=(i===0||i===n?1:(i%2?4:2));v=add(v,sc(mul(D[i],cosRational(k/(N1*n))),wt/(3*n)))}
if(v[0]<mCos[0])mCos=[v[0],j/N1];}
let max3=[-Infinity,0];for(let i=0;i<=34;i++){let t=(83+i)/100,v=w(t,3)[3];if(v[1]>max3[0])max3=[v[1],t]}
let wp=w(1,1)[1],minG=[Infinity,0];
for(let i=0;i<=83;i++){let t=i/100,v=add(add(sub(w(t)[0],w(2-t)[0]),sc(w(1+t)[0],2)),sc(wp,2*(1-t)));if(v[0]<minG[0])minG=[v[0],t];}
let d3=w(1,3)[3];
if(!(mid[1]<.611&&lm[1]<.001148&&mCos[0]>.000098&&max3[0]<-.0137&&minG[0]>.000096&&d3[1]<-.0603)) throw new Error(JSON.stringify({mid,lm,mCos,max3,wp,minG,d3}));
console.log({mid,lm,mCos,max3,wp,minG,d3});

}
