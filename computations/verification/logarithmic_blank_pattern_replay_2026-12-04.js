// Node.js dependency-free finite exact replay. Does not check the analytic estimates.
let words=0,intersections=0;
for(let m=2;m<=12;m++)for(let word=0;word<(1<<m);word++)for(let B=1;B<m;B++){
 const at=j=>(word>>((j+m)%m))&1;
 let union=false;let starts=[];
 for(let j=0;j<m;j++){
  let blank=true;
  for(let s=0;s<B;s++)if(at(j+s))blank=false;
  if(blank && word!==0)union=true;
  if(blank&&at(j-1))starts.push(j);
 }
 for(let i=0;i<starts.length;i++)for(let h=i+1;h<starts.length;h++){
  const d=starts[h]-starts[i];if(d<=B||m-d<=B)throw Error("overlap");
 }
 if(starts.length*(B+1)>m)throw Error("count");
 let IE=0;
 for(let set=1;set<(1<<starts.length);set++){
  const q=set.toString(2).split("1").length-1;IE+=(q%2?1:-1);intersections++;
 }
 if(IE!==+union)throw Error("union");
 words++;
}
const A=[[3n,2n],[4n,3n]],L=[[3n,-4n],[-2n,3n]], I=[[1n,0n],[0n,1n]],J=([x,y])=>[y,-x];
const add=(a,b)=>a.map((x,j)=>x+b[j]),sub=(a,b)=>a.map((x,j)=>x-b[j]);
const sc=(k,x)=>x.map(a=>k*a),mv=(M,x)=>M.map(r=>r[0]*x[0]+r[1]*x[1]);
const mm=(a,b)=>a.map(r=>[r[0]*b[0][0]+r[1]*b[1][0],r[0]*b[0][1]+r[1]*b[1][1]]);
const pw=(M,m)=>{let p=I;for(let i=0;i<m;i++)p=mm(M,p);return p;};
const ab=x=>x<0n?-x:x,center=(x,D)=>x.map(z=>((z%D+D+D/2n)%D)-D/2n);
const isSmall=(x,D)=>x.every(z=>2n*ab(z)<D);
let central=0,nonzeroDeck=0,zeroIntervals=0;
for(let m of [40,55,71,90])for(const N of [3n,9n,27n,81n])for(const d of [[1n,0n],[1n,1n],[-1n,1n]]){
 const LP=pw(L,m),M=LP.map((r,i)=>sub(r,I[i]));const [[a,b],[c,e]]=M;
 let det=a*e-b*c;
 const k=add(mv(pw(L,Math.floor(m/4)),d),mv(pw(L,Math.floor(3*m/4)),[0n,1n]));
 let z=[e*k[0]-b*k[1],-c*k[0]+a*k[1]];
 if(det<0n){det=-det;z=sc(-1n,z);}
 let orbit=[];
 for(let t=0;t<m;t++){z=center(z,det);orbit.push(z);z=mv(L,z);}
 const cut=orbit.findIndex(x=>isSmall(sc(N,J(x)),det));
 if(cut<0)throw Error("cut");
 orbit=orbit.slice(cut).concat(orbit.slice(0,cut));
 const v=orbit.map(x=>center(sc(N,J(x)),det));let w=v[0];
 for(let t=0;t<m;t++){
  const scaled=sc(N,J(orbit[t])),deck=sub(v[t],w);
  if(isSmall(scaled,det)){
   if(deck.some(y=>y%(N*det)!==0n))throw Error("deck");
   central++;if(deck.some(y=>y!==0n))nonzeroDeck++;
   if(t+1<m&&isSmall(sc(N,J(orbit[t+1])),det)&&sub(orbit[t+1],mv(L,orbit[t])).every(x=>x===0n)){
    if(sub(v[t+1],mv(A,v[t])).some(x=>x!==0n))throw Error("zero");
    zeroIntervals++;
   }
  }
  w=mv(A,w);
 }
}
if(words!==81924||intersections!==86815||central!==2760||nonzeroDeck!==2040||zeroIntervals!==2616)
 throw Error("unexpected replay count");
console.log({words,intersections,central,nonzeroDeck,zeroIntervals});
