const text=(...xs)=>console.log(...xs.map(x=>typeof x==='string'?x:JSON.stringify(x)));
const gcd=(a,b)=>{if(a<0n)a=-a;while(b){let r=a%b;a=b;b=r;}return a};
const F=(a,b=1)=>{a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b;}let g=gcd(a,b);return[a/g,b/g]};
const plus=(x,y)=>F(x[0]*y[1]+x[1]*y[0],x[1]*y[1]),minus=(x,y)=>plus(x,[-y[0],y[1]]);
const times=(x,y)=>F(x[0]*y[0],x[1]*y[1]),div=(x,y)=>F(x[0]*y[1],x[1]*y[0]);
const lt=(x,y)=>x[0]*y[1]<y[0]*x[1]; const s=(xs)=>xs.reduce(plus,F(0));function p(x,n){let y=F(1);for(let i=0;i<n;i++)y=times(y,x);return y;}
const check=(x,s)=>{if(!x)throw Error(s)};const z=q=>Number(q[0])/Number(q[1]);
const D=F(41,5), piL=F(314159,100000),piU=F(3927,1250);
function cosloss(x){return s([div(p(x,2),F(2)),div(p(x,4),F(-24)),div(p(x,6),F(720)),div(p(x,8),F(-40320))]);}
function clipOrd(m,R){let h=div(times(F(2),times(piL,R)),D);return s(Array.from({length:m},(_,j)=>cosloss(times(F(Math.abs(2*j-(m-1)),2),h))));}
const poly=[F(1),F(0),F(-1,6),F(0),F(1,120),F(0),F(-1,5040)];
function cue(R){const sq=Array.from({length:13},()=>F(0));for(let i=0;i<poly.length;i++)for(let j=0;j<poly.length;j++)sq[i+j]=plus(sq[i+j],times(poly[i],poly[j]));return minus(R,s(sq.map((c,j)=>times(c,times(p(piU,j),div(p(R,j+1),F(j+1)))))));}
for(const [R,g,j,icu] of [[F(1,6),F(7254,100000),7,F(500,100000)], [F(1,4),F(2884,10000),5,F(1632,100000)], [F(1,2),F(54879,100000),3,F(11317,100000)],[F(7,10),F(63018,100000),3,F(26130,100000)]]){
 const n=times(D,minus(F(1),g)),x=minus(n,F(j)),test=div(plus(times(minus(F(1),x),clipOrd(j,R)),times(x,clipOrd(j+1,R))),D);
 check(lt(F(0),x)&&lt(x,F(1))&&lt(F(3585,100000),test),"improved gap from q1>.96415 guard");
 check(lt(cue(R),icu),"CUE intensity");
 const b=times(R,minus(F(1),g)),bcue=times(R,minus(F(1),icu));
 text({R:z(R),GstrictLower:z(g),deltaContradiction:z(test),CUEstrictUpper:z(icu),binaryGapStrictLower:z(minus(bcue,b))});
}
const q1=F(96415,100000),b=F(396,1000),w1=F(3600,1681),w2=F(19600,1681),w3=F(11664,1681);
const cap=plus(times(w2,p(b,2)),div(times(F(4),p(minus(plus(q1,b),F(1)),2)),plus(div(F(1),w1),div(F(1),w3))));
check(lt(F(8,3),cap),"new q12 threshold");text({q12Threshold:.396,conditionalV:z(cap),exact:cap.map(String)});
