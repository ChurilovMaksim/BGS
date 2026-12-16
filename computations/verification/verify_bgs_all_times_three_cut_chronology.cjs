'use strict';
// Exact finite chronology only. No statistical or physical limiting inference.
function check(ok, label) { if (!ok) throw Error(label); }
function mod(x, m) { return ((x % m) + m) % m; }
let recovered = 0, seams = 0, ties = 0, overlaps = 0;
for (let m = 6; m <= 48; ++m) {
  let triples = 0;
  for (let A = 2; A <= m-4; ++A)
    for (let B = 2; B <= m-A-2; ++B) {
      const C = m-A-B;
      ++triples;
      if (A === B || B === C || C === A) ++ties;
      for (let o = 0; o < m; ++o) {
        const offsets = [o, mod(o+B,m), mod(o+A+B,m)]; // A,C,B
        const lengths = [A,C,B];
        for (let j = 0; j < 3; ++j)
          check(mod(offsets[(j+2)%3]-offsets[(j+1)%3],m)===lengths[j], 'opposite gap');
        ++recovered;
        if (offsets[2] < offsets[0]) ++seams;
      }
    }
  check(triples === (m-4)*(m-5)/2, 'large timing count');
  for (let d=1; 3*d<=m; ++d)
    for (let e=-Math.floor(m/2); e<=Math.floor(m/2); ++e) {
      const o = m-1;
      let loss=0;
      for (let v=0; v<d; ++v) if (mod(o+v-(o+e),m)>=d) ++loss;
      check(loss === Math.min(Math.abs(e), d),'shortest interval recovery');
      ++overlaps;
    }
}
// 3 equal-weight time-cut parameters and two distinct orientations yield leading t^4.
const pow=(x,n)=>x**BigInt(n);
const gcd=(x,y)=>y===0n?(x<0n?-x:x):gcd(y,x%y);
function add(a,b) {const x=a[0]*b[1]+b[0]*a[1], y=a[1]*b[1], g=gcd(x,y); return [x/g,y/g];}
function integrate(coeff,L,R) {return coeff.reduce((v,c,i)=>{
  const n=5+i; return add(v,[16n*c*(pow(R,n)-pow(L,n)),BigInt(n)*pow(4n,n)]);
},[0n,1n]);}
const moment=add(integrate([25n,-40n,16n],5n,6n),integrate([49n,-56n,16n],6n,7n));
check(moment[0]===46117n && moment[1]===3360n, 'canonical clock moment');
console.log({recovered,seams,ties,overlaps,canonicalMoment:moment.join('/')});
