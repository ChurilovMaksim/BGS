// Exact finite checks of the kernel and parity ingredients, not the analytic bound.
console.log((function(){

const L=[3n,-4n,-2n,3n], li=[3n,4n,2n,3n], I=[1n,0n,0n,1n],zero=[0n,0n,0n,0n], ab=x=>x<0n?-x:x;
function mat(a,b){return [a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3]];}
function pw(a,n){let r=I;for(;n;n=Math.floor(n/2)){if(n%2)r=mat(r,a);a=mat(a,a);}return r;}
function sm(a,b,f=1n){return a.map((v,i)=>v+f*b[i]);}
function gcd(a,b){for(a=ab(a),b=ab(b);b;){let c=a%b;a=b;b=c}return a;}
function det(a){return a[0]*a[3]-a[1]*a[2];}
function card(a,b){const r=[[a[0],a[1]],[a[2],a[3]],[b[0],b[1]],[b[2],b[3]]];let g=0n;for(let i=0;i<4;i++)for(let j=0;j<i;j++)g=gcd(g,r[i][0]*r[j][1]-r[i][1]*r[j][0]);return g;}
let count=0,odd=0,direct=0,forced=0,largest=0n;
const mats=[sm(I,I),sm(I,I,2n),sm(I,L,2n),sm(L,I,-2n),sm(L,I,-1n),sm(L,I,5n)];
for(let m=1;m<=65;m++){const q=sm(pw(L,m),I,-1n);
for(let j=0;j<m;j++){const v=pw(L,j);
if(m%2){const n=card(q,sm(I,v));if(n!==4n)throw Error('odd');odd++;}
for(const a of mats){if(ab(det(a))<=1n)throw Error('input');const p=sm(a,v),n=card(q,p);if(n>largest)largest=n;
const H=Math.log(2+Math.max(...a.map(v=>Number(ab(v)))));const Q=Math.max(1,Math.floor(Math.sqrt(m/H)));let l=1,s=m+1;for(let t=1;t<=Q;t++){const w=(j*t)%m,c=w>m/2?w-m:w;if(Math.abs(c)<Math.abs(s)){l=t;s=c;}}if(Math.abs(s)>Math.ceil(m/Q))throw Error('Dirichlet');
const minus=a.map(x=>-x), d=ab(det(sm(pw(s<0?li:L,Math.abs(s)),pw(minus,l),-1n)));if(!d||d%n)throw Error('witness');count++;
if(m<=5){const den=ab(det(q)),mod=x=>((x%den)+den)%den,keys=new Set(['0,0']),arr=[[0n,0n]],g=[[q[3],-q[2]],[-q[1],q[0]]];let brute=0n;
for(let h=0;h<arr.length;h++){const [x,y]=arr[h];if(mod(p[0]*x+p[1]*y)===0n&&mod(p[2]*x+p[3]*y)===0n)brute++;for(const [r,s] of g){let X=mod(x+r),Y=mod(y+s),k=X+','+Y;if(!keys.has(k)){keys.add(k);arr.push([X,Y]);}}}
if(brute!==n||BigInt(keys.size)!==den)throw Error('brute');direct++;}
if(a.every(z=>z%2n===0n))for(const x of [0n,1n])for(const y of [0n,1n]){if((p[0]*x+p[1]*y+1n-x)%2n===0n)throw Error('parity');forced++;}
}}}
return {count,odd,direct,forced,largest:String(largest)};
})());
