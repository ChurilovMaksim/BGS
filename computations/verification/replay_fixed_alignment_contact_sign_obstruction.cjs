'use strict';
// Exact integer replay; no FFT, floating point phases, packages, or native map.
const assert = require('node:assert/strict');
const gcd = (a,b) => b === 0n ? a : gcd(b,a%b);
const abs = a => a < 0n ? -a : a;
const mod = (a,n) => ((a%n)+n)%n;

// Ordinary cyclic monomial shift versus its closed-form phase.
// The exact cyclotomic coefficients of |N (U_s^m)[a,b]|^2
// are then checked by direct exponent multiplicities, reducing modulo Phi_(41^n).
let kernels = 0;
for (const [N, powers, differences] of [
  [41, [1,2,20,40,41,42,82], [0,1,20,40]],
  [1681, [1,41,82,1680,1681,1722], [0,1,41,1680]],
]) for (const m of powers) for (const s of [1,1681]) {
  const d = Number(gcd(BigInt(m),BigInt(N)));
  const phases = [];
  for (let q=0; q<N; q++) {
    let r=q, phase=0;
    for (let t=0; t<m; t++) {
      phase=(phase+r*r)%N;
      r=(r+s)%N;
    }
    const Q=BigInt(q), M=BigInt(m), S=BigInt(s);
    const closed=M*Q*Q+S*M*(M-1n)*Q+S*S*(M-1n)*M*(2n*M-1n)/6n;
    assert.equal(phase,Number(closed%BigInt(N)));
    assert.equal(r,(q+m*s)%N);
    phases.push(phase);
  }
  for (const b of differences) {
    const multiplicity=Array(N).fill(0), square=Array(N).fill(0);
    for (let q=0; q<N; q++) multiplicity[(phases[q]+b*q)%N]++;
    const support=multiplicity.flatMap((c,j) => c ? [[j,c]] : []);
    for (const [j,c] of support) for (const [k,v] of support)
      square[mod(j-k,N)] += c*v;
    if (b%d===0) square[0]-=N*d;
    const stride=N/41; // Phi_(41^n) = sum_{j=0}^{40} X^{j stride}.
    for (let j=0; j<N-stride; j++)
      assert.equal(square[j],square[N-stride+j%stride]);
    kernels++;
  }
}

// N=41, m=2: enumerate every pair with at least one aligned coincidence
// or both alignment tests; phase formula after completing the square.
const N=41;
const pairPhase=(a,b,c,d,s) => mod(21*((d-c)**2-(b-a)**2)+s*(c+d-a-b),N);
function exactPatterns(s) {
  const fixedOne=Array(N).fill(0), fixedTwo=Array(N).fill(0), joint=Array(N).fill(0);
  for (let a=0; a<N; a++) for (let b=0; b<N; b++) {
    fixedTwo[pairPhase(a,b,a,b,s)]++;
    for (let c=0; c<N; c++) if (c!==a) {
      const ph=pairPhase(a,b,c,b,s); fixedOne[ph]++;
      if (a===b || c===b) joint[ph]++;
    }
    for (let d=0; d<N; d++) if (d!==b) {
      const ph=pairPhase(a,b,a,d,s); fixedOne[ph]++;
      if (a===b || a===d) joint[ph]++;
    }
  }
  return {fixedOne,fixedTwo,joint};
}
const rigid=exactPatterns(1), resonance=exactPatterns(1681%N);
const red=poly=>poly.slice(0,40).map(x=>x-poly[40]);
assert.deepEqual(red(rigid.fixedOne),Array(40).fill(0));
assert.deepEqual(red(rigid.fixedOne),red(resonance.fixedOne));
assert.deepEqual(red(rigid.fixedTwo),red(resonance.fixedTwo));
for (const [s,{joint}] of [[1,rigid],[0,resonance]]) {
  const expected=Array(N).fill(0);
  for (let d=1; d<N; d++) {
    const p=mod(21*d*d+s*d,N);
    expected[p]+=2*N; expected[mod(-p,N)]+=2*N;
  }
  assert.deepEqual(joint,expected);
}
assert.notDeepEqual(red(rigid.joint),red(resonance.joint));

// Exact canonical normalization, replayed by scanning the actual integer band
// for two levels as well as by reducing it to exactly 840 clocks.
const K=1681n, num=24996053120n, den=4750104241n, far=5995636156n;
let count=0, reduced=0n;
for (let j=5n*K/4n; 4n*j<=7n*K; j++) {
  const v=K-2n*abs(2n*j-3n*K);
  if (v>0n) { count++; reduced+=16n*gcd(j,K)*v*v; }
}
assert.equal(count,840);
assert.equal(reduced,num);
assert.equal(K**3n,den);
assert.equal(num-4n*den,far);
assert(far>0n);
for (const n of [2n,3n]) {
  const dim=41n**n;
  const bandNumerator = s => {
    let acc=0n;
    for (let m=5n*dim/4n; 4n*m<=7n*dim; m++) {
      const v=dim-2n*abs(2n*m-3n*dim);
      if (v>0n && m*s%dim===0n) acc+=16n*gcd(m,dim)*v*v;
    }
    return acc;
  };
  assert.equal(bandNumerator(1n),0n);
  assert.equal(bandNumerator(K)*den,num*dim**3n);
}
console.log('PASS '+kernels+' kernel squares; distinct exact joint shifts; '+count+
  ' canonical clocks; far limits -4 and '+far+'/'+den);
