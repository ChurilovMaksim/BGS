const p=41,M=9;const md=x=>((x%p)+p)%p;const inv=Array.from({length:p},(_,x)=>{for(let y=1;y<p;y++)if(x*y%p===1)return y;return 0});
const coeff0=[-127,-97,-71,-1,1,-162,-128,-98,-72,-50,-8,-2].map(md);
function jet(R,H,C,z){const zz=[z],A=md(R+H),B=md(2*R+H+C),D=md(2*A*z-B),out=[];
 for(let k=1;k<=M;k++){let w=0,v=0;for(let j=1;j<k;j++)w+=zz[j]*zz[k-j];for(let j=0;j<k;j++)v+=zz[j]*zz[k-1-j];zz.push(md(-(A*w+v-2*zz[k-1]+(k===1?1:0))*inv[D]));}
 for(let j=0;j<M;j++){let p=(j+1)*zz[j+1];for(let l=1;l<=j;l++)p-=zz[l]*out[j-l];out.push(md(p*inv[z]));}return out;}
const roots=(R,H,C)=>{let list=[];for(let z=1;z<p;z++){let D=md(2*(R+H)*z-(2*R+H+C));if(!md((R+H)*z*z-(2*R+H+C)*z+R)&&D) list.push({C,z,jet:jet(R,H,C,z)});}return list}
const ords={},cases={},ex=[];let n=0,possible=0,max=0;
for(let R=1;R<p;R++)for(const top of coeff0.filter(C=>C!==md(-98)).flatMap(C=>roots(R,0,C)))for(let H=0;H<p;H++){
 if(md(R+H)===0)continue;
 const a=roots(R,H,md(-98));
 for(const u of a)for(const v of a){
 const l=md((v.jet[0]-u.jet[0])*inv[top.jet[0]]);
 let e=l>20?l-41:l;if(Math.abs(e)!==1)continue;
 possible++;let t=0;while(t<M&&!md(u.jet[t]-v.jet[t]+e*top.jet[t]))t++;
 ords[t]=(ords[t]??0)+1;if(t===M)ex.push({R,H,e,u,v,top});
 if(t>max){max=t;cases[t]={R,H,e,top,u,v};}
 }
 n++;
}

const mm=p*p, g=x=>((x%mm)+mm)%mm;const I=Array(mm);
for(let x=1;x<mm;x++)if(x%p)for(let z=1;z<mm;z++)if(x*z%mm===1){I[x]=z;break;}
let s=17;for(let k=0;k<p;k++)if((17+k*p)**2%(p*p)===2)s=17+k*p;let ss=s;for(let j=0;j<p;j++)if((s+j*p*p)**2%(p**3)===2)ss=s+j*p*p;
let lam=3+2*ss,L5=1;for(let i=0;i<5;i++)L5=(L5*lam)%(p**3);let eta=g((L5-1)/p-(p*((L5-1)/p)**2)*I[2]),cc=I[g(2*ss)], etaC=g(eta*cc), ratio=I[etaC]; 
const hl=Array.from({length:p},()=>[]);for(let h=-100;h<=100;h++)if(h)hl[md(h*ratio)].push(g(h*ratio));
function lifted(R,H,C,z){
  let D=g(2*(R+H)*z-(2*R+H+C));
  let v=g((R+H)*z*z-(2*R+H+C)*z+R);
  z+=p*md(-(v/p)*inv[md(D)]);
  D=g(2*(R+H)*z-(2*R+H+C));
  let a=g(-((z-1)**2)*I[D]); // placeholder replace below due JS exponent
  return [g(a*I[z]),z,D,a];
}

const P=41n,vn=6, MP=P**BigInt(vn);
const mod=(x,m=MP)=>(x%m+m)%m;
function ii(a,m=MP){let [r,v]=[mod(a,m),m],[x,y]=[1n,0n];while(v){const q=r/v;[r,v]=[v,r%v];[x,y]=[y,x-q*y];}if(r!==1n)throw Error("nonunit");return mod(x,m);}
function pw(a,k,m){let u=1n;for(;k;k>>=1n,a=mod(a*a,m))if(k&1n)u=mod(u*a,m);return u;}
let root=17n,jj=P;for(let k=1;k<=vn;k++,jj*=P){let z=0n;while(mod((root+jj*z)**2n-2n,jj*P))z++;root+=jj*z;}
const ell=3n+2n*root, lambda5=pw(ell,5n,P*MP), g0=(lambda5-1n)/P;
let E=0n;for(let a=1;a<=vn;a++){let t=BigInt(a),u=P**BigInt(a-1)*g0**BigInt(a);while(t%P===0n){t/=P;u/=P;}E=mod(E+BigInt(a%2===1?1:-1)*u*ii(t));}
const etaCC=mod(E*ii(2n*root)), ac=ii(etaCC);
function LX(R,H,C,z0){let z=BigInt(z0);for(let d=1,q=P;d<vn;d++,q*=P){const f=(R+H)*z*z-(2n*R+H+C)*z+R;const df=2n*(R+H)*z-(2n*R+H+C);z+=q*mod(-f/q*ii(df,P),P);}
const D=2n*(R+H)*z-(2n*R+H+C);
return mod(-((z-1n)**2n)*ii(z*D));}
const val=x=>{let j=0;while(j<vn&&x%P===0n){x/=P;j++;}return j};
let remaining=0,vs={},examples={};
for(const b of ex)for(let h=-100;h<=100;h++){
 if(!h||md(h*ratio)!==b.H)continue;const H=mod(BigInt(h)*ac);const R=BigInt(b.R);
 const C=[b.u.C,b.v.C,b.top.C].map(c=>BigInt([-127,-97,-71,-1,1,-162,-128,-98,-72,-50,-8,-2].find(x=>md(x)===c)));
 const d=r=>mod(LX(r,H,C[0],b.u.z)-LX(r,H,C[1],b.v.z)+BigInt(b.e)*LX(r,0n,C[2],b.top.z));
 const v=val(d(R));vs[v]=(vs[v]??0)+1;
 if(v>=2){
  remaining++;let rm=6,rM=0;
  for(let i=0;i<41;i++){let u=val(d(R+P*BigInt(i)));rm=Math.min(rm,u);rM=Math.max(rM,u);}
  const key=[v,rm,rM].join('/');examples[key]=(examples[key]??0)+1;
 }
}
console.log({n,possible,ords,etaC:etaCC.toString(),vs,remaining,examples});
if(n!==16720||possible!==732||ords[1]!==708||ords[2]!==24||remaining)throw Error("cross jet replay");
const num=5188n*8n*251n*81n*2864n*5646613n*238n*3n;
const den=3140n*1000n*100n*1000n*100000000n*1000n*41n**4n;
if(num*1000000000n>=111n*den)throw Error("cross strict allowance");
console.log({status:"PASS",cross:Number(num)/Number(den)});