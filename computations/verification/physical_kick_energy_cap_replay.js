'use strict';
// Exact finite grid for (g + g ∘ L)/2, not the quantum asymptotic proof.
// All extremum operations use exactly represented small integers.
const D = 4096, L = 1_000_000, H = 10n ** 20n;
function isqrt(x) {
  if (x < 1n) return 0n;
  let y = 1n << BigInt(Math.ceil(x.toString(2).length / 2));
  for (;;) {
    const next = (y + x / y) >> 1n;
    if (next >= y) return y;
    y = next;
  }
}
let table = [[H, H]];
for (let n = 2; n <= D; n *= 2) {
  table = Array.from({length: n}, (_, j) => {
    const [lo, hi] = table[j % (n / 2)];
    const lower = isqrt(H * (H + lo) / 2n);
    const upperRaw = isqrt((H * (H + hi) + 1n) / 2n) + 1n;
    const upper = upperRaw > H ? H : upperRaw;
    return 4*j <= n || 4*j >= 3*n ? [lower, upper] : [-upper, -lower];
  });
}
const quantized = table.map(([lo, hi]) => {
  const scale = BigInt(L);
  const a = Number((lo + hi) * scale / (2n * H));
  if (BigInt(a + 2)*H < hi*scale || BigInt(a - 2)*H > lo*scale) {
    throw Error('lookup interval too wide');
  }
  return a;
});
const maxWidth = table.reduce((x, [lo, hi]) => hi-lo > x ? hi-lo : x, 0n);
const V = [], B = [], P = [], mask = D - 1;
for (let i = 0; i < D; ++i) {
  const c = quantized[i], s = quantized[(D/4-i)&mask], h = quantized[(7*i)&mask];
  const R = Math.round((L-h)*(L+c)/L), v = Math.round((10*L+s)/100);
  V[i] = h-L/10+Math.round(R*v/L);
  B[i] = Math.round((L+h)*(L-c)/(100*L));
  P[i] = Math.round((-3*c+4*s)/5);
}
let mx = Number.NEGATIVE_INFINITY, ix, jx;
for (let i = 0; i < D; ++i) {
  for (let j = 0; j < D; ++j) {
    const k = (3*i-4*j)&mask, l = (-2*i+3*j)&mask;
    const score = (V[i]+V[k])*L + B[i]*P[j] + B[k]*P[l];
    if (score > mx) { mx = score; ix = i; jx = j; }
  }
}
if (mx !== 1867488327740 || ix !== 1755 || jx !== 1755) {
  throw Error('grid maximum changed');
}
const den = 2n*BigInt(L)**2n, interp = 100n*BigInt(8*D*D);
const secondDerivative = 40n*79n*2444n;
const numerator = (BigInt(mx)+den/50000n)*interp + secondDerivative*den;
if (numerator*100000n >= 93434n*den*interp) {
  throw Error('certified bound exceeds threshold');
}
console.log({
  grid: D, maxWidth: String(maxWidth), mx, ix, jx,
  certificate: Number(numerator)/Number(den*interp),
});
