const mod=(a,m)=>((a%m)+m)%m;
const k=4,c=[1,2,3,0],sig=[2,3,0,1],t=c.map(j=>sig[j]);
const l=[400,200,170,230],d=[2,-2,0,0],a=c.map(j=>Math.max(0,-d[j])),b=c.map(j=>Math.max(0,d[j]));
const m=l.reduce((p,x)=>p+x,0)+a.reduce((p,x)=>p+x,0);
function starts(order,gaps){let s=Array(k),z=0,i=0;for(let j=0;j<k;j++){s[i]=z;z+=l[i]+gaps[i];i=order[i];}if(i!==0||z!==m||new Set(s).size!==k)throw Error("cycle");return s;}
const S=starts(c,a),T=starts(t,b),o=S.map((s,i)=>mod(s-T[i],m));
if(t.join()!=="3,0,1,2"||o.join()!=="0,602,972,372")throw Error("explicit four-track check");
let invariant=0;
for(let i=0;i<k;i++){let j=c[i];if(mod(o[sig[j]]-o[i],m)!==mod(S[sig[j]]-S[j]-d[j],m))throw Error("offset identity");}
for(const C of [[0,2],[1,3]]){
 let residue=0,net=0;for(let j of C){const i=c.indexOf(j);residue+=o[i]-o[sig[j]];net+=d[j];}
 if(mod(net-residue,m)!==0||net===0)throw Error("cycle net");
 invariant++;
}
let shifted=0;
for(let e0=-3;e0<=3;e0++)for(let e1=-3;e1<=3;e1++)for(let e2=-3;e2<=3;e2++)for(let e3=-3;e3<=3;e3++){
 const e=[e0,e1,e2,e3], newD=d.map((x,j)=>x+e[sig[j]]-e[j]), newA=c.map(j=>Math.max(0,-newD[j])),newB=c.map(j=>Math.max(0,newD[j])), eta=a.map((x,i)=>x+e[c[i]]-newA[i]);
 if(a.some((x,i)=>x+e[c[i]]-eta[i]!==newA[i])||b.some((x,i)=>x+e[t[i]]-eta[i]!==newB[i]))throw Error("redistribution identity");
 if(newD[0]+newD[2]!==2||newD[1]+newD[3]!==-2)throw Error("net under coboundary");
 const newL=l.map((r,i)=>r+eta[i]-e[i]), p=S.map((x,i)=>x+e[i]), q=T.map((x,i)=>x+e[i]);
 for(let i=0;i<4;i++){if(mod(p[i]+newL[i]+newA[i]-p[c[i]],m)!==0||mod(q[i]+newL[i]+newB[i]-q[t[i]],m)!==0||mod(p[i]-q[i],m)!==o[i])throw Error("shifted chronology");}
 shifted++;
}
function det(A){
 let B=A.map(a=>[...a]);let s=1n,p=1n,n=B.length;
 for(let k=0;k<n-1;k++){
   let j=k;while(j<n&&B[j][k]===0n)j++;if(j===n)return 0n;
   if(j!==k){[B[j],B[k]]=[B[k],B[j]];s=-s;}
   let q=B[k][k];for(let i=k+1;i<n;i++)for(let j=k+1;j<n;j++){
      const z=q*B[i][j]-B[i][k]*B[k][j];if(z%p!==0n)throw Error("Bareiss division");B[i][j]=z/p;
   }
   for(let i=k+1;i<n;i++)B[i][k]=0n;p=q;
 }
 return s*B[n-1][n-1];
}
let detChecked=0;
for(let q=1;q<=12;q++)for(let n=0;n<97;n++){
 const den=BigInt(1+n%9);
 const w=Array.from({length:q},(_,i)=>BigInt(1+(n+7*i+11*i*n)%23));
 let B=Array.from({length:q},(_,i)=>Array.from({length:q},(_,j)=>i===j?-den:0n));
 for(let j=0;j<q;j++)B[j][(j+1)%q]+=w[j];
 const rhs=(q%2?-1n:1n)*(den**BigInt(q)-w.reduce((x,y)=>x*y,1n));
 if(det(B)!==rhs)throw Error("oriented cycle determinant");
 detChecked++;
}
const out={c,sig,t,m,S,T,offsets:o,netCycleChecks:invariant,exactRedistributionAndChronologyChecks:shifted,exactCycleDeterminantChecks:detChecked};
if(typeof text==="function")text(out);else console.log(out);
