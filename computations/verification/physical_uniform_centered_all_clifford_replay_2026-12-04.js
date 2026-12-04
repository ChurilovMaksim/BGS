// Independent exact arithmetic replay for uniform Clifford-centering proof.
const mod=(a,n)=>((a%n)+n)%n;
const mul=(A,B)=>[[A[0][0]*B[0][0]+A[0][1]*B[1][0],A[0][0]*B[0][1]+A[0][1]*B[1][1]],
                  [A[1][0]*B[0][0]+A[1][1]*B[1][0],A[1][0]*B[0][1]+A[1][1]*B[1][1]]];
const det=A=>A[0][0]*A[1][1]-A[0][1]*A[1][0];
const adj=A=>[[A[1][1],-A[0][1]],[-A[1][0],A[0][0]]];
const scale=(a,A)=>A.map(row=>row.map(x=>a*x));
const congruent=(A,B,n)=>A.every((row,i)=>row.every((a,j)=>mod(a-B[i][j],n)===0));
function gcd(a,b){while(b)[a,b]=[b,a%b];return a<0?-a:a;}
function inv(a,n){for(let j=0;j<n;j++)if(mod(a*j,n)===1)return j;throw Error('nonunit');}
function ok(x,key){if(!x)throw Error(key);}
const I=[[1,0],[0,1]];
const powers=[I,[[3,4],[2,3]],[[-3,-4],[-2,-3]],[[1,1],[0,1]],[[0,-1],[1,0]],[[1,0],[0,1]]];
let rank2=0,even=0,near=0,annihilators=0,traceBound=0,sharp=0;
for(let N=3;N<=301;N+=2){
  for(let D=-17;D<=17;D++){
    if(D===0)continue;
    let d=gcd(D,N), step=N/d;
    const r=2*D+17;
    for(const Q of powers){
      const A=mul(Q,[[1,r*step],[0,1]]);
      ok(mod(det(A),N)===1 && congruent(scale(D,A),scale(D,Q),N),'integral congruence');
      ok(congruent(A,Q,step),'forced reduced modulus'); near++;
      for(let v1=0;v1<N;v1++){
        const chi1=mod(d*v1,N)===0;
        ok(chi1===(v1%step===0),'annihilator coordinate'); annihilators++;
      }
    }
    if(d===1){
      let c=inv(mod(D,N),N), W=[[1,2],[0,D]], A=[[1,c],[0,1]];
      const target=[[1,3],[0,D]], B=mul(target,adj(W));
      ok(det(W)===D && det(B)===D*D && congruent(mul(A,W),target,N),'rational bounded-image fixture');
      ok(congruent(scale(D,A),B,N),'two-column extraction'); rank2++;
      for(let a=-4;a<=4;a++)for(let b=-3;b<=3;b++){
        const X=mul(A,[[2*D*a],[2*D*b]].map(r=>[r[0],0]));
        const Y=mul(B,[[2*a],[2*b]].map(r=>[r[0],0]));
        ok(congruent(X,Y,N) && X.flat().every(x=>x%2===0) && Y.flat().every(x=>x%2===0),'even fixed representative');
        even++;
      }
    }
  }
  for(let s=1;s<N;s++){
    const ker=N*gcd(s,N);ok(ker<=N*N/3,'nonscalar odd shear trace upper');traceBound++;
    if(3*(N*gcd(s,N))===N*N)sharp++;
  }
}
console.log({rank2,even,near,annihilators,traceBound,sharp});
