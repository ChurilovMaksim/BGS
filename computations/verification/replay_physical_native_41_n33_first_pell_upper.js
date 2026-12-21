console.log(JSON.stringify((()=>{
const F=(a,b=1n)=>[BigInt(a),BigInt(b)],add=(a,b)=>[a[0]*b[1]+b[0]*a[1],a[1]*b[1]],neg=a=>[-a[0],a[1]],sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>[a[0]*b[0],a[1]*b[1]],div=(a,b)=>[a[0]*b[1],a[1]*b[0]],lt=(a,b)=>a[0]*b[1]<b[0]*a[1];
const pow=(a,n)=>[a[0]**BigInt(n),a[1]**BigInt(n)];
const p=41n,N=p**33n,T=5n*p**32n,kappa=F(N*N*T,10n**160n),e2=mul(kappa,sub(F(6603188,16000000),F(405,1000)));
function check(v,name){if(!v)throw Error(name);}
const w2=mul(F(45*45,100*100),F(N**3n,10n**160n)),w=F(30620,100000),f=F(280,1681),SQ=F(409,1000),K=F(56467,1000000),E0=F(20851,1000000),B0=F(81166,1000000);
check(lt(kappa,K)&&lt(e2,pow(E0,2))&&lt(pow(w,2),w2)&&lt(w2,pow(F(307,1000),2))&&lt(f,pow(SQ,2)),"physical magnitudes");
const qs=[-162,-128,-127,-98,-97,-72,-71,-50,-8,-2,-1,1];let cnt=[0,0,0],sum=0;
const coeffPair=(a,b)=>a===-162&&b===-8||a===-50&&b===-8?50:a===-128&&b===-2||a===-72&&b===-2?20200:0;
for(let a of qs)for(let b of qs){const d=(-98-a-b)**2-4*a*b;if(!d){cnt[2]++;const c=coeffPair(a,b)||coeffPair(b,a);check(c>0,"tangent classes");sum+=4*c;}else if(d%41===0){check(d%(41*41)!==0,"valuation one");cnt[1]++;}else cnt[0]++;}
check(cnt.join()==="131,5,8"&&sum===324000,"census");
const pil=F(31415926,10000000),piu=F(31415927,10000000);
function fac(n){let a=1n;for(let i=2n;i<=BigInt(n);i++)a*=i;return a;}
let si=F(0);for(let j=0;j<=6;j++){const h=2*j+1,term=div(pow(j%2?pil:piu,h),F(BigInt(h)*fac(h)));si=add(si,j%2?neg(term):term);}
const small=div(piu,F(401,2)),factor=div(F(1),sub(F(1),div(pow(small,2),F(24))));
check(lt(mul(si,factor),F(186,100)),"signed sine harmonic sup");
const D=sdiv=>mul(mul(mul(SQ,K),div(F(186,100),F(314159,100000))),sdiv);
const tan=D(mul(F(324000,16000000),div(F(41),F(223606,100000))));
const un=D(mul(pow(F(1151,1000),2),F(82,p**16n)));
check(lt(add(tan,un),F(508,100000)),"signed quadratic dual");
let tr=F(0);for(const q of [F(6804,1000000),F(91,10000),F(114835,10000000),F(232372,100000000),F(115,10n**27n)])tr=add(tr,q);
check(lt(tr,F(29712,1000000)),"unitary transfer");
const witness=sub(mul(f,sub(w,div(pow(w,3),F(6)))),add(div(pow(add(E0,B0),2),F(2)),add(add(tan,un),F(29712,1000000))));
const L=F(102,10000),d=div(pow(L,2),mul(F(2),f));
check(lt(L,witness)&&lt(F(3123,10000000),d)&&lt(F(3123,100000000),div(d,F(10))),"strict dual, trace and IPR deficits");
const G=F(800,184);check(lt(G,F(9))&&lt(mul(F(4),G),pow(sub(F(9),G),2)),"strict gate ratio <10");
return {classes:cnt,tangent:sum,duallower:">0.0102",scalarDeficit:">0.0003123",IPRDeficit:">0.00003123"};

})()));
