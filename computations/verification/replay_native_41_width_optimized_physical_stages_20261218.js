
const w=(()=>{
const S=10n**105n;
function fd(n,d){if(d<=0n)throw "bad";return n>=0n?n/d:-((-n+d-1n)/d)}
const cd=(n,d)=>-fd(-n,d);
const F=(n,d=1n)=>{n=BigInt(n);d=BigInt(d);return [fd(n*S,d),cd(n*S,d)];};
const add=(...xs)=>xs.reduce((a,b)=>[a[0]+b[0],a[1]+b[1]],[0n,0n]);
const sub=(a,b)=>[a[0]-b[1],a[1]-b[0]];
function prod(...xs){let a=[S,S];for(const b of xs){let x=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]].sort((x,y)=>x<y?-1:x>y?1:0);a=[fd(x[0],S),cd(x[3],S)];}return a;}
function div(a,b){if(b[0]<=0n)throw "nonpositive";return prod(a,[fd(S*S,b[1]),cd(S*S,b[0])]);}
function sqrtI(n){if(n<2n)return n;let x=1n<<BigInt((n.toString(2).length+1)>>1);for(;;){let y=(x+n/x)>>1n;if(y>=x)return x;x=y;}}
function sqrt(a){if(a[0]<0n)throw "negative";return [sqrtI(a[0]*S),sqrtI(a[1]*S)+1n];}
const sq=a=>prod(a,a);
const mx=(a,b)=>[a[0]>b[0]?a[0]:b[0],a[1]>b[1]?a[1]:b[1]];
const p=41n,N=p**33n,T=5n*p**32n,s=F(N,10n**80n),kap=prod(s,s,F(T)),sig=F(66037,160000),a=F(1151,1000),pi=F(314,100),log2=F(694,1000),J0=2n**80n,L0=3n*10n**30n;
const cl=(n,d)=> (n+d-1n)/d;
const size=(L,J)=>BigInt((cl(L,J)-1n).toString(2).length);
const n0=size(L0,J0),M0=div(prod(F(n0),log2),pi);
const c0big=cd(prod(F(2),sq(a),sqrt(prod(F(2),add(F(2),prod(F(342),M0)))))[1],S);
const flat=prod(kap,sqrt(F(1,J0)),F(c0big+23n,2)),d=prod(kap,sqrt(F(1,J0)),F(2n*c0big+23n,3)),v=prod(s,sqrt(prod(sig,F(T*(2n*L0+1n))))),vl=prod(s,sqrt(prod(sig,F(T*(2n*J0+1n))))),k=div(prod(s,sqrt(div(prod(sig,F(T)),F(2n*J0)))),pi),bv=prod(s,sqrt(prod(sig,F(L0*(L0+1n))))),bk=div(prod(s,sqrt(prod(sig,F(n0,2),log2))),pi),bz=div(prod(flat,sqrt(F(4n*L0*2n*L0*(2n*L0+1n)))),F(T)),k2=div(prod(flat,sqrt(F(1,2n*J0))),pi);
const base=add(F(870573,10n**9n),prod(F(14),add(prod(F(2),add(prod(k,bv),prod(v,bk))),bz,prod(k,d,sqrt(F(4n*L0+1n))),prod(k2,add(prod(F(2),vl),prod(F(3),flat,sqrt(F(4n*L0+1n))))))));
const prefix=Array.from({length:10},(_,i)=>2n**BigInt(80-5*i)).concat([2n**30n,2n**25n,2n**20n]);
const profile=(M,o,r,i)=>sqrt(add(sq(o),prod(F(2n*M),sq(add(r,prod(i,sqrt(F(6,5))))))));
const coeff=J=>{const r=prod(sqrt(add(div(F(4),sq(pi)),prod(div(F(4n*p),prod(F(5),sq(pi))),add(F(16,J),F(1,40))))),sub(sq(a),sig));return [add(r,prod(F(103,10),sig)),r,F(264,1000)];};
function vheight(x){let j=0;while(x>=p){x=x/p;j++;}return j;}
function stage(L,J,e,b0,br,bi){
 if(!(1n<=J&&J<L&&L<=J0&&4n*L*L<N))throw "stage domain";
 const n=size(L,J),[c0,cr,ci]=coeff(J),alpha=prod(kap,sqrt(F(1,J)));
 const v=sqrt(prod(kap,sig,F(2n*L+1n))),vl=sqrt(prod(kap,sig,F(2n*J+1n))),k=div(sqrt(div(prod(kap,sig),F(2n*J))),pi),bv=prod(s,sqrt(prod(sig,F(L*(L+1n))))),bk=div(prod(s,sqrt(prod(sig,F(n,2),log2))),pi);
 const cap=mx(c0,add(cr,prod(ci,sqrt(F(1+8*vheight(2n*L)))))),bz=div(prod(cap,alpha,sqrt(F(4n*L*2n*L*(2n*L+1n)))),F(T)),bn=profile(L,add(b0,flat),add(br,flat),bi),q0=add(b0,prod(alpha,c0)),qr=add(br,prod(alpha,cr)),qi=add(bi,prod(alpha,ci)),zn=profile(2n*L,add(q0,flat),add(qr,flat),qi);
 const tt=add(...Array.from({length:32},(_,i)=>{let h=BigInt(i+1);return F(2,p**(2n*h)*(2n*(J/p**h)+1n));}));
 const nk=div(prod(add(qr,flat,prod(qi,sqrt(add(F(1),prod(F(8n*J),tt))))),sqrt(F(1,2n*J))),pi);
 return [add(e,prod(F(13),add(prod(F(2),add(prod(k,bv),prod(v,bk))),bz,prod(k,alpha,profile(2n*L,c0,cr,ci)),prod(F(2),k,bn),prod(nk,add(prod(F(2),vl),prod(F(3),zn)))))),q0,qr,qi];
}
function rows(paths){let ps=[prod(base,F(13,14)),F(0),F(0),F(0)];for(let j=1;j<prefix.length;j++)ps=stage(prefix[j-1],prefix[j],...ps);return paths.map(a=>{let B=ps,L=prefix.at(-1);for(let J of a.map(BigInt)){B=stage(L,J,...B);L=J;}return B;});}
function show(x){return Number(x[1])/Number(S);}
function guard(x,n,d){if(!(x[1]<F(n,d)[0]))throw {fail:show(x),n,d};}
return {rows,show,guard,base,S,kap,flat,coeff};
})();
const paths=[[38944,2048,200],[55104,3100,300],[65536,4096,400],[92672,6144,600],[110208,8192,800],[131072,9728,1000],[19456,1200],[27552,2000]];
const rows=w.rows(paths), U=[39620,31422,26896,21801,18904,16977,15575,11906];
w.guard(w.base,8706,10000000);
for(let i=0;i<paths.length;i++)w.guard(rows[i][0],U[i],1000000);
console.log(JSON.stringify({strictUpperMicros:U,paths,displays:rows.map(z=>z.map(w.show))}));
