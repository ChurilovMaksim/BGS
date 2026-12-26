const R=new Map([[0,4],[-1,2],[1,2],[-7,-2],[7,-2],[-6,-1],[6,-1],[-8,-1],[8,-1]]);
const rr=b=>BigInt(R.get(b)||0);
const key=(a,b)=>a+","+b;
const S=new Map();
for(let a=-1;a<=1;a++)for(let b=-9;b<=9;b++){
 let re,im;
 if(a===0){
   re=(Math.abs(b)===7?2000n:0n)+100n*rr(b)-(b===0?400n:0n);
   im=-5n*(rr(b-1)-rr(b+1));
 }else{ re=-3n*rr(b); im=-4n*BigInt(a)*rr(b); }
 if(re||im)S.set(key(a,b),{a,b,re,im});
}
function mul(u,v){return {re:u.re*v.re-u.im*v.im,im:u.re*v.im+u.im*v.re};}
function ck(x,m){if(!x)throw Error(m);}
ck(S.size===32,"support");
let min=null;
for(const v of S.values()){let n=v.re*v.re+v.im*v.im; if(min===null||n<min)min=n;}
ck(min===25n,"minimum squared modulus numerator");
ck(S.has(key(1,0))&&S.has(key(0,1)),"basis labels");
const P=new Map();
for(const u of S.values())for(const v of S.values()){
 const w=S.get(key(-u.a-v.a,-u.b-v.b)); if(!w)continue;
 const k=u.a*v.b-u.b*v.a,z=mul(mul(u,v),w),o=P.get(k)||{re:0n,im:0n};
 P.set(k,{re:o.re+z.re,im:o.im+z.im});
}
const C=new Map([[0,-10920n],[-1,9n],[1,9n],[-6,3n],[6,3n],[-7,-81n],[7,-81n],[-8,3n],[8,3n]]);
for(let k=-20;k<=20;k++){const a=P.get(k)||{re:0n,im:0n};ck(a.im===0n&&a.re===(C.get(k)||0n)*80000n,"cubic "+k);}
ck([...P.keys()].every(k=>Math.abs(k)<=9),"frequency support");
const sumsq=2n*(9n*9n+3n*3n+81n*81n+3n*3n);
ck(sumsq===13320n,"Ramanujan variance");
ck((sumsq-80n*80n)*1000n>(384n*384n-80n*80n)*49n,"positive fraction > .049");
console.log("PASS exact cubic numerator, support, variance and positive fraction");
