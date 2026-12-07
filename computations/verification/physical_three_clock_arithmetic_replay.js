// Node 18+, no dependencies. Exact finite regression for the lattice resonances.
// L here is S, diagonal-sign conjugate to S^{-1}, so indices coincide.
const I=[1n,0n,0n,1n],L=[3n,4n,2n,3n],Li=[3n,-4n,-2n,3n],B=[1n,2n,1n,1n],Bi=[-1n,2n,1n,-1n];
const mul=(A,B)=>[A[0]*B[0]+A[1]*B[2],A[0]*B[1]+A[1]*B[3],A[2]*B[0]+A[3]*B[2],A[2]*B[1]+A[3]*B[3]];
const sum=(...m)=>m.reduce((A,B)=>A.map((x,i)=>x+B[i])),neg=A=>A.map(x=>-x),scale=(A,a)=>A.map(x=>x*a);
const powers=(A,n)=>{const p=[I];for(let i=0;i<n;i++)p.push(mul(p.at(-1),A));return p;};
const pp=powers(L,160),nn=powers(Li,160),bp=powers(B,12),bn=powers(Bi,12),mp=n=>n>=0?pp[n]:nn[-n];
const abs=x=>x<0n?-x:x,gcd=(a,b)=>{a=abs(a);b=abs(b);while(b!=0n)[a,b]=[b,a%b];return a;},gi=(a,b)=>{a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a;};
function Nk(...ms){const rows=ms.flatMap(A=>[[A[0],A[1]],[A[2],A[3]]]);let g=0n;for(let i=0;i<rows.length;i++)for(let j=0;j<i;j++)g=gcd(g,rows[i][0]*rows[j][1]-rows[i][1]*rows[j][0]);return g;}
function check(b,ctx){if(!b)throw Error(JSON.stringify(ctx,(k,v)=>typeof v==="bigint"?v.toString():v));}
let twoClockSigns=0,activeSigns=0,ternary=0,activeTernary=0,oddUnit=0,large=0;
for(let m=1;m<=45;m++)for(let j=0;j<m;j++)for(let k=j;k<m;k++){
 const D=sum(mp(m),neg(I));
 for(let t=-3;t<=3;t++){const h=j-t,l=k+t,g=gi(m,gi(h,l)),ok=(m/g)%2===0&&Math.abs(h/g)%2===1&&Math.abs(l/g)%2===1;
 const expected=ok?2n+mp(g)[0]+mp(g)[3]:4n;
 const actual=Nk(D,sum(I,mp(h)),sum(I,mp(l)));check(actual===expected,[m,j,k,t,actual,expected]);twoClockSigns++;if(ok)activeSigns++;}
 const g=gi(m,gi(k-2*j,3*j)),h=gi(g,j),actual=Nk(D,sum(I,mp(j),mp(k)),sum(I,mp(j),mp(2*j)));
 const expected=g==h?Nk(sum(mp(g),neg(I)),scale(I,3n)):Nk(sum(I,mp(h),mp(2*h)));
 check(actual===expected,[m,j,k,g,h,actual,expected]);ternary++;if(g!=h)activeTernary++;
 if(m<=40)for(const n of [3,5,7]){const a=bp[n][0]+bp[n][3],P=sum(scale(I,a),mp(j),mp(k));for(const z of [bp[n],neg(bn[n])]){check(Nk(D,P,sum(mp(j),z))===2n,[m,j,k,n]);oddUnit++;}}
}
for(let m=1;m<=40;m++){const D=sum(mp(m),neg(I));if(m%2===0)for(let t=0;t<=2;t++){const a=mp(t)[0]+mp(t)[3],j=(m/2+t)%m,k=(m/2-t+m)%m,P=sum(scale(I,a),mp(j),mp(k)),Q=sum(I,mp(m/2));check(Nk(D,P)%Nk(Q)===0n,[m,t]);large++;}if(m%3===0){const P=sum(I,mp(m/3),mp(2*m/3));check(Nk(D,P)===Nk(P),[m]);large++;}}
console.log({twoClockSigns,activeSigns,ternary,activeTernary,oddUnit,large});
// Expected: 113505, 16261, 16215, 1296, 68880, 73. These tests do not imply the asymptotic theorem.
