const assert = (ok, label) => { if (!ok) throw Error(label); };
const ceil = (a, b) => (a + b - 1n) / b;
const abs = n => n < 0n ? -n : n;
function sqrtDown(n) {
  if (n < 2n) return n;
  let x = 1n << BigInt((n.toString(2).length + 1) >> 1);
  for (;;) {
    const y = (x + n / x) / 2n;
    if (y >= x) return x;
    x = y;
  }
}
function sqrtUp(n) {
  const s = sqrtDown(n);
  return s + (s * s < n ? 1n : 0n);
}
function gcd(a, b) {
  a = abs(a);
  b = abs(b);
  while (b) [a, b] = [b, a % b];
  return a;
}
function rat(a, b = 1n) {
  a = BigInt(a);
  b = BigInt(b);
  const d = gcd(a, b);
  return [a / d, b / d];
}
const add = ([a,b],[c,d]) => rat(a*d+b*c,b*d);
const sub = ([a,b],[c,d]) => rat(a*d-b*c,b*d);
const mul = ([a,b],[c,d]) => rat(a*c,b*d);
const pow = ([a,b],k) => rat(a**BigInt(k),b**BigInt(k));
const gt = ([a,b],[c,d]) => a*d>b*c;
const rootUp = ([a,b]) => rat(sqrtUp(ceil(a*10n**18n,b)),10n**9n);
function factorial(k) {
  let f = 1n;
  for (let i = 2; i <= k; i++) f *= BigInt(i);
  return f;
}
const step = ([x,y,...tail]) => [3n*x+4n*y,2n*x+3n*y,...tail];
const R = k => ({0:4,1:2,6:-1,7:-2,8:-1}[Math.abs(k)] ?? 0);
const modes = [];
for (let l = -1; l <= 1; l++) {
  for (let k = -9; k <= 9; k++) {
    const a = l === 0 ? (Math.abs(k) === 7 ? 2000 : 0) + 100*R(k) - (k === 0 ? 400 : 0) : -3*R(k);
    const b = l === 0 ? -5*(R(k-1)-R(k+1)) : -4*l*R(k);
    if (!(a || b)) continue;
    const sign = (l*k)%2 ? -1 : 1;
    modes.push([BigInt(l),BigInt(k),sign*a,sign*b,sqrtUp(BigInt(a*a+b*b))]);
  }
}
assert(modes.length === 32, "literal support");
const lengths = [10,24,99];
const maxLength = 99;
assert(Number.isSafeInteger(8 * 2000**2 * modes.length**2 * maxLength**2), "exact coefficient range");

// Group pairs by the invariant integer x^2-2y^2. Different groups cannot share an output.
const groups = new Map();
let shifted = modes;
for (let d = 0; d < maxLength; d++) {
  for (const [a,b,e,f] of modes) for (const [c,h,g,k] of shifted) {
    const x = a+c, y = b+h, invariant = x*x-2n*y*y;
    const mult = d ? 2 : 1;
    if (!groups.has(invariant)) groups.set(invariant, []);
    groups.get(invariant).push([d,x,y,mult*(e*g-f*k),mult*(e*k+f*g)]);
  }
  shifted = shifted.map(step);
}
const energies = new Map(lengths.map(l => [l,0n]));
for (const group of groups.values()) {
  for (const l of lengths) {
    const pairs = new Map();
    for (let [d,x,y,re,im] of group) {
      for (let i = 0; i < l-d; i++) {
        const key = x.toString() + "," + y.toString();
        const coefficient = pairs.get(key);
        if (coefficient) {
          coefficient[0] += re;
          coefficient[1] += im;
        } else {
          pairs.set(key,[re,im]);
        }
        [x,y] = [3n*x+4n*y,2n*x+3n*y];
      }
    }
    let energy = energies.get(l);
    for (const [a,b] of pairs.values()) energy += BigInt(a)**2n + BigInt(b)**2n;
    energies.set(l,energy);
  }
}
assert(energies.get(10) === 12513451637588968n, "energy 10");
assert(energies.get(24) === 74013448213042992n, "energy 24");
assert(energies.get(99) === 1276609603142510292n, "energy 99");

function foldedCostLower(p) {
  let lower = rat(0);
  for (let j = 2; j <= 5; j++) {
    const pi = j%2 ? rat(3141593,1000000) : rat(3141592,1000000);
    const term = mul(rat(2n**BigInt(2*j+1)-8n, factorial(2*j+1)),
                     mul(pow(pi,2*j), pow(p,2*j+1)));
    lower = j%2 ? sub(lower,term) : add(lower,term);
  }
  return lower;
}
function residueDistance(x, n) {
  const y = (x%n+n)%n;
  return y <= n-y ? y : n-y;
}
function verify(r, g, blocks, chord, windows) {
  let u = 1n, v = 0n;
  for (let j = 0; j < r; j++) [u,v] = [u+2n*v,u+v];
  const N = BigInt(g)*u, T = BigInt(r*g), t = rat(N,10n**80n);
  assert(T*10n**8n < N, "sinc tolerance");
  assert(80n*6n**49n < N, "orthogonality");
  assert(blocks.reduce((sum,[l,m]) => sum+l*m,0) === r*g, "partition");
  const scale = 10n**9n, den = scale*4000n**2n, N2 = N*N;
  const phase = [];
  let shifted = modes;
  for (let d = 0; d < maxLength; d++) {
    let comm = 0n, err = 0n;
    for (const [x,y,,,m] of modes) for (const [a,b,,,k] of shifted) {
      const determinant = x*b-y*a;
      const D1 = residueDistance(determinant,N), D2 = residueDistance(determinant,2n*N);
      comm += m*k*(44n*D1 < 14n*N ? ceil(scale*44n*D1,7n*N) : 2n*scale);
      err += m*k*(10n*D2*D2 < 4n*N2 ? ceil(scale*10n*D2*D2,N2) : 4n*scale);
    }
    phase.push([comm,err]);
    shifted = shifted.map(step);
  }
  let bound = rat(0);
  for (const [l,m] of blocks) {
    let comm = 0n, err = BigInt(l)*phase[0][1];
    for (let d = 1; d < l; d++) {
      comm += BigInt(l-d)*phase[d][0];
      err += BigInt(l-d)*phase[d][1];
    }
    const generator = rootUp(add(rootUp(rat(energies.get(l),4000n**4n)),rat(err,den)));
    const block = add(mul(t,generator),mul(pow(t,2),rat(comm,2n*den)));
    bound = add(bound,mul(rat(m),block));
  }
  assert(gt(chord,bound), "return bound");
  for (const [b,p] of windows) {
    const rhs = mul(b,add(pow(chord,4),rat(1,10n**12n)));
    assert(!gt(p,rat(1,3)) && gt(foldedCostLower(p),rhs), "occupancy bound");
  }
}
verify(203,2,[[10,1],[99,4]],rat(18329,100000),[
  [rat(1),rat(1428,10000)], [rat(1,2),rat(1242,10000)]
]);
verify(201,8,[[24,1],[99,16]],rat(48099,100000),[
  [rat(1),rat(31471,100000)], [rat(1,2),rat(2724,10000)]
]);
const haar = rat(227,2000);
for (const [fraction, c] of [[rat(7516,10000),1],[rat(4552,10000),3]]) {
  assert(gt(mul(rat(c),pow(sub(fraction,haar),2)),mul(rat(3),haar)), "Haar spacing tail");
}
globalThis.replayResult = [...energies].map(([length,energy]) => [length,String(energy)]);
console.log(JSON.stringify(globalThis.replayResult));
