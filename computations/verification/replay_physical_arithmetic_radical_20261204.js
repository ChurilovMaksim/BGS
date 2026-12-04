// Exact bounded replay; all intermediate integer magnitudes < Number.MAX_SAFE_INTEGER.
// Run: node computations/verification/replay_physical_arithmetic_radical_20261204.js. Does not verify Gibbs bounds or infinite limits.
let fails=0,total=0,totalSites=0,cycles=0;
const mod=(a,h)=>(a%h+h)%h, cent=(a,h)=>mod(a+Math.floor(h/2),h)-Math.floor(h/2);
for(let h=2;h<=85;h++){let J=0;while(5**J<=2*h)J++;
 let prev=new Set();for(let x=0;x<h;x++)for(let y=0;y<h;y++){
 if((x===0&&y===0)||prev.has(x*h+y))continue;
 let X=x,Y=y,sig=0,m=0;
 do{prev.add(X*h+Y);let nx=mod(3*X-4*Y,h),ny=mod(-2*X+3*Y,h);
 let dx=cent(nx,h)-3*cent(X,h)+4*cent(Y,h),dy=cent(ny,h)+2*cent(X,h)-3*cent(Y,h);
 if(dx%h||dy%h)fails++;sig+=Boolean(dx||dy);X=nx;Y=ny;m++;
 }while(X!==x||Y!==y);
 total+=m;cycles++;totalSites+=sig;if(2*J*sig<m)fails++;}}
const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);let rad=0,non=0,ms=[];let A=1,B=0,C=0,D=1;
for(let m=1;m<=6;m++){
 [A,B,C,D]=[3*A-2*B,-4*A+3*B,3*C-2*D,-4*C+3*D];
 let det=(A-1)*(D-1)-B*C,g=gcd(gcd(A-1,B),gcd(C,D-1)),h=Math.abs(det)/g;let F=0;
 for(let x=0;x<h;x++)for(let y=0;y<h;y++){
 let n1=((A-1)*x+B*y)/h,n2=(C*x+(D-1)*y)/h;
 if(!Number.isInteger(n1)||!Number.isInteger(n2))continue;F++;
 for(let n=3;n<=41;n+=2){
 if((n*x)%h||(n*y)%h)non++;else{rad++;if((n*(n1*y-n2*x+h*n1*n2))%(2*h)!==0)fails++;}}}
 ms.push([m,h,F]);if(F!==Math.abs(det))fails++;}
console.log({fails,total,totalSites,cycles,rad,non,ms});if(fails)process.exit(1);
const R=50;let J=0;while(5**J<=3*R**2)J++;
let words=new Set(),nc=0,collisions=0;
for(let h=1;h<=R;h++)for(let x=0;x<h;x++)for(let y=0;y<h;y++){
 if(gcd(h,gcd(x,y))!==1)continue;let X=x,Y=y,w="";
 for(let j=0;j<2*J;j++){
 let nx=mod(3*X-4*Y,h),ny=mod(-2*X+3*Y,h);
 let dx=(cent(nx,h)-3*cent(X,h)+4*cent(Y,h))/h;
 let dy=(cent(ny,h)+2*cent(X,h)-3*cent(Y,h))/h;
 w+="|"+dx+","+dy;X=nx;Y=ny;}
 if(words.has(w))collisions++;words.add(w);nc++;}
console.log({R,J,t:2*J,nc,collisions});
if(collisions||nc!==35616)process.exit(1);
