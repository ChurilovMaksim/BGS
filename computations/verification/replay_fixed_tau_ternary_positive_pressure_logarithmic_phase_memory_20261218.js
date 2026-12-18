// Exact rational guards for the true-complement ternary class and two-pulse action.
// No native/physical matrix computation. The nonzero-tau analytic proof is separate.
const must=(p,s)=>{if(!p)throw Error(s);};
const mm=(a,b)=>[a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3]];
const mv=(a,b)=>[a[0]*b[0]+a[1]*b[1],a[2]*b[0]+a[3]*b[1]];
const I=[1n,0n,0n,1n],T=[6n,-1n,1n,0n],L=[3n,-4n,-2n,3n];
const Ts=[I],Ls=[I];for(let i=1;i<=72;i++){Ts.push(mm(Ts[i-1],T));Ls.push(mm(Ls[i-1],L));}
const mod=(x,n)=>((x%n)+n)%n, plus=(x,y)=>[x[0]+y[0],x[1]+y[1]],sub=(a,b)=>a.map((x,i)=>x-b[i]);
const put=(s,p,t)=>{if(t){s[p]=0n;s[p+1]=0n;}};
const finite=(m,d,J0)=>{
 const A=sub(Ts[m],I);
 const c=d.reduce((v,z,i)=>plus(v,mv(Ts[m-1-i],[z,0n])),[0n,0n]);
 const det=A[0]*A[3]-A[1]*A[2], D=det<0n?-det:det;
 let q0=mv([A[3],-A[1],-A[2],A[0]],c).map(x=>det<0n?-x:x), v=q0.slice();
 const q=[];
 for(let i=0;i<m;i++){q.push(v[0]);v=mv(T,v);v[0]-=D*d[i];}
 must(v[0]===q0[0]&&v[1]===q0[1],"cyclic stationary positions");
 const j=[J0],k=[];
 for(let i=0;i<m;i++){j.push(mod(3n*(j[i]-d[i]),4n));const z=j[i]-3n*j[i+1]-d[i];must(z%4n===0n,"image digit");k.push(z/4n);}
 must(j[m]===j[0],"closed image state");
 let C=0n;
 for(let i=0;i<m;i++){const Q=q[i],x=q[(i+m-1)%m]+j[i]*D;C-=3n*Q*Q-2n*Q*x+3n*x*x+8n*D*k[i]*Q;}
 const z0=[4n*q[0],q[m-1]+D*j[0]-3n*q[0]], den=4n*D;
 const wind=mv(sub(Ls[m],I),z0).map(x=>{must(x%den===0n,"actual closed lift");return x/den;});
 const Qodd=z0[1]*wind[0]-z0[0]*wind[1]+den*wind[0]*wind[1];
 const diff=C- D*Qodd; // same denominator 8D^2
 must(diff%(8n*D*D)===0n,"effective odd critical phase");
 return {D,C,q,j};
};
let pulse=0,phases=0,reset=0;
for(let m=12;m<=72;m+=2)for(let b=5;b<=m/2;b++)for(let J0=0n;J0<4n;J0++){
 const a=1, dict=Array.from({length:4},(_,ix)=>{
  const word=Array(m).fill(1n);put(word,a,ix&1);put(word,b,ix&2);
  for(let i=0;i<m;i++){const v=word[(i+m-1)%m]+word[i]+word[(i+1)%m];must(v>=1n&&v<=4n,"pulse in ternary language");}
  return finite(m,word,J0);
 });
 const [z,t,u,w]=dict;phases+=4;
 for(let i=0;i<m;i++)if(i!==a+1&&i!==b+1){must(dict.every(x=>x.j[i]===z.j[i]),"pure exterior image state");reset++;}
 const mixed=w.C-t.C-u.C+z.C;
 const expected=-2n*z.D*(u.q[a]-z.q[a]+u.q[a+1]-z.q[a+1]);
 must(mixed===expected&&mixed>0n,"exact mixed bare Green action");
 pulse++;
}
const states=[];for(let a=0;a<3;a++)for(let b=0;b<3;b++)for(let n=0;n<4;n++)states.push([a,b,n]);
const M=states.map(([a,b,n])=>{const out=[];for(let c=0;c<3;c++)if(1<=a+b+c&&a+b+c<=4)out.push((b*3+c)*4+(3*n+c)%4);return out});
let B=states.map((_,i)=>1n<<BigInt(i));
for(let j=1;j<=6;j++)B=M.map(outs=>outs.reduce((r,i)=>r|B[i],0n));
must(B.every(b=>b===(1n<<36n)-1n),"ternary graph sixth power positive");
const v=[7n,10n,8n,10n,10n,7n,10n,8n,4n], vv=states.map((_,i)=>v[i>>2]);
must(M.every((out,i)=>2n*out.reduce((a,k)=>a+vv[k],0n)>=5n*vv[i]),"3-label pressure lower");
const report={pass:true,pulse,mixedOddPhaseCongruences:phases,discreteBranchResets:reset,ternaryNodes:36,booleanPositivePower:6,subeigenvalue:"5/2"};
if(typeof text==='function')text(report);else console.log(JSON.stringify(report));
