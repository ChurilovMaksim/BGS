/* Exact finite guards for the all-native-rail cubic annex. Run with Node.js. */
const check = (condition, name) => {
  if (!condition) throw new Error("failed guard: " + name);
};
const abs = a => a < 0n ? -a : a;
function gcd(a, b) {
  a = abs(a); b = abs(b);
  while (b !== 0n) [a, b] = [b, a % b];
  return a;
}
function q(a, b = 1n) {
  a = BigInt(a); b = BigInt(b);
  check(b !== 0n, "nonzero rational denominator");
  if (b < 0n) { a = -a; b = -b; }
  const g = gcd(a, b);
  return [a / g, b / g];
}
const add = ([a, b], [c, d]) => q(a * d + b * c, b * d);
const sub = (A, [c, d]) => add(A, [-c, d]);
const mul = ([a, b], [c, d]) => q(a * c, b * d);
const div = (A, [c, d]) => mul(A, [d, c]);
const lt = ([a, b], [c, d]) => a * d < b * c;
const min = (A, B) => lt(A, B) ? A : B;
const sq = A => mul(A, A);
const sum = list => list.reduce(add, q(0));
const prod = list => list.reduce(mul, q(1));
function isqrt(n) {
  check(n >= 0n, "nonnegative integer square root");
  if (n === 0n) return 0n;
  let x = 1n << BigInt((n.toString(2).length + 1) >> 1);
  while (true) {
    const y = (x + n / x) >> 1n;
    if (y >= x) return x;
    x = y;
  }
}
const mod = (a, P) => (a % P + P) % P;
function inverse(a, P) {
  let x = 1n, y = 0n, b = P;
  a = mod(a, P);
  while (b !== 0n) {
    const d = a / b;
    [a, b] = [b, a % b];
    [x, y] = [y, x - d * y];
  }
  check(a === 1n, "unit inverse");
  return mod(x, P);
}
const p = 41n, N = p ** 34n, R = p ** 33n;
const k = 10n ** 160n / (42000n * N * N), m = 5n * k;
const t33 = 5n * p ** 32n, mu = q(k, R);
check(m === 25492853897873143394576969197433324306070761515n, "literal clock");
check(m < t33 - 1n, "physical interval below alias period");
const pPow = j => p ** BigInt(j);
const sqrtP = q(6403125, 1000000), sqrt5 = q(223607, 100000);
check(lt(q(p), sq(sqrtP)) && lt(q(5), sq(sqrt5)), "square-root uppers");
// Upper for p^(j/2), exact when j is even.
const halfPower = j => prod([q(pPow(Math.floor(j / 2))), j % 2 ? sqrtP : q(1)]);

function expLower(num, den, degree) {
  const x = q(num, den);
  let term = q(1), value = term;
  for (let j = 1; j <= degree; j++) {
    term = div(mul(term, x), q(j));
    value = add(value, term);
  }
  return value;
}
check(lt(q(41), expLower(15, 4, 30)), "log(41) < 15/4");
check(lt(q(2n * k), expLower(107, 1, 190)), "log(2k) < 107");

// Literal root and unit log at precision needed for all dual h tags.
let root2 = 17n, pp = p;
for (let j = 1; j < 34; j++) {
  check((root2 * root2 - 2n) % pp === 0n, "Hensel input");
  root2 += mod(-((root2 * root2 - 2n) / pp) * inverse(2n * root2, p), p) * pp;
  pp *= p;
}
check(mod(root2 * root2, N) === 2n, "lifted sqrt(2)");
const lambda = mod(3n + 2n * root2, N);
const rho = mod(lambda ** 5n, N), increment = rho - 1n;
check(mod(lambda, p) !== 1n && mod(increment, p * p) === 2n * p, "literal Cartan period lift");
let logRho = 0n, power = 1n;
for (let j = 1n; j <= 34n; j++) {
  power = mod(power * increment, N);
  logRho = mod(logRho + (j % 2n ? 1n : -1n) * power * inverse(j, N), N);
}
// Higher log terms have p-adic valuation >= j - v_p(j) >= 34 at j >= 35.
check(logRho % p === 0n, "log division");
const epsilon = logRho / p;
check(epsilon % p !== 0n, "unit epsilon");

// Exact finite mod-41 cubic enclosure, with no floating point comparisons.
function atanLowerPart(a) {
  a = BigInt(a);
  let value = q(0);
  for (let j = 0; j < 22; j++) {
    const k = BigInt(2 * j + 1);
    value = add(value, q(j % 2 ? -1n : 1n, k * a ** k));
  }
  return [value, q(1, 45n * a ** 45n)];
}
const [atan5, err5] = atanLowerPart(5);
const [atan239, err239] = atanLowerPart(239);
const piLo = sub(mul(q(16), atan5), mul(q(4), add(atan239, err239)));
const piHi = sub(mul(q(16), add(atan5, err5)), mul(q(4), atan239));
const pi0 = q(3141592653589793n, 10n ** 15n), piError = q(1, 10n ** 14n);
check(lt(sub(pi0, piError), piLo) && lt(piHi, add(pi0, piError)), "Machin pi enclosure");
const cosineUnit = 10n ** 9n, cosTable = [];
for (let j = 0; j < 41; j++) {
  const angle0 = mul(q(2 * Math.min(j, 41 - j), 41), pi0);
  check(lt(angle0, q(4)), "cosine polynomial domain");
  const x2 = sq(angle0);
  let term = q(1), y = term;
  for (let i = 1; i <= 18; i++) {
    term = div(mul(term, mul(q(-1), x2)), q(2 * i * (2 * i - 1)));
    y = add(y, term);
  }
  cosTable.push(y[0] * cosineUnit / y[1]); // rounding error < 1 / cosineUnit
}
let factorial38 = 1n;
for (let j = 2n; j <= 38n; j++) factorial38 *= j;
const cosRemainder = q(4n ** 38n, factorial38);
check(lt(add(piError, cosRemainder), q(1, cosineUnit)), "cosine enclosure");
let cubicMaximum = 0n;
for (let A = 1; A < 41; A++) for (let B = 0; B < 41; B++) {
  let value = 0n;
  for (let x = 0; x < 41; x++) value += cosTable[(A * x * x * x + B * x) % 41];
  if (abs(value) > cubicMaximum) cubicMaximum = abs(value);
}
const cubicCap = q(12474, 1000);
check(lt(q(cubicMaximum + 82n, cosineUnit), cubicCap), "all finite cubic coefficients");

// Fourier class mass and stationary terms from the companion proof.
function W(s, d, tag = 0n) {
  let w0 = mu;
  if (d !== 0) {
    const period = pPow(d), h = mod(tag, period), nearest = h > period / 2n ? period - h : h;
    check(nearest !== 0n && s >= d, "nonzero fixed tag");
    w0 = min(w0, q(1, 2n * nearest));
  }
  const tail = div(add(q(2), mul(q(15, 4), q(33 - s))), q(pPow(s)));
  let cap = add(w0, tail);
  if (lt(mul(q(pPow(s)), mu), q(1, 4))) {
    cap = min(cap, add(mul(q(2), mu), q(108, pPow(s))));
  }
  return cap;
}
function quadraticTerms(w, v) {
  if (w === 2) return [[halfPower(3 * v + 2), v + 1]];
  check(w > 2 && w % 2 === 0, "quadric phase exponent");
  const J = Math.floor(w / 3), r = w - 3 * J;
  const terms = [[halfPower(3 * v + w), v + 1]];
  for (let j = 1; j < J; j++) {
    terms.push([mul(q(2), halfPower(3 * v + 2 * Math.ceil((w + j) / 2))), v + 2 * j]);
  }
  terms.push([mul([q(1), cubicCap, q(2n * p)][r], halfPower(3 * v + 2 * (w - J - r))), v + 2 * J]);
  return terms;
}
const primitive = sum(quadraticTerms(34, 0).map(([a, s]) => mul(a, W(s, 0))));
check(lt(primitive, q(1743n * 10n ** 26n)), "primitive interval operator");
const origin = mul(halfPower(33), W(0, 0));

// Native raw support, oriented aliases and rounded absolute weights.
const r0 = v => ({0: 4, 1: 2, 6: -1, 7: -2, 8: -1})[Math.abs(v)] || 0;
const mod41 = a => (a % 41 + 41) % 41;
const massScale = 1000000n, massDen = 4000n * massScale;
const raw = [], massByQ = new Map(), massByResidue = Array(1681).fill(0n);
for (let u = -1; u <= 1; u++) for (let v = -9; v <= 9; v++) {
  const c = r0(v);
  const re = u ? -3 * c : 2000 * Number(Math.abs(v) === 7) + 100 * c - 400 * Number(v === 0);
  const im = u ? -4 * u * c : 5 * (r0(v + 1) - r0(v - 1));
  if (re === 0 && im === 0) continue;
  const a2 = BigInt(re * re + im * im), Q = u * u - 2 * v * v;
  const Z = a2 * massScale * massScale, f = isqrt(Z);
  const ceil = f + (f * f < Z ? 1n : 0n);
  check(mod41(u + 17 * v) !== 0 && mod41(u - 17 * v) !== 0, "unit split coordinates");
  raw.push({u, v, re, im, a2, Q});
  massByQ.set(Q, (massByQ.get(Q) || 0n) + ceil);
  let x = u, y = v;
  for (let j = 0; j < 5; j++) {
    massByResidue[41 * mod41(x) + mod41(y)] += ceil;
    [x, y] = [mod41(3 * x + 4 * y), mod41(2 * x + 3 * y)];
  }
}
const qList = [-127, -97, -71, -1, 1, -162, -128, -98, -72, -50, -8, -2];
check(raw.length === 32 && massByQ.size === 12 &&
      qList.every(Q => massByQ.has(Q)) && new Set(qList.map(mod41)).size === 12,
      "exact distinct norm classes");
for (const a of raw) {
  const neg = raw.find(b => b.u === -a.u && b.v === -a.v);
  check(neg && neg.re === a.re && neg.im === -a.im, "raw Hermitian pairing");
}
const totalRawUpper = q([...massByQ.values()].reduce((a, b) => a + b, 0n), massDen);
const rawL1Cap = q(1151, 1000), linearHSCap = q(643, 1000);
check(lt(totalRawUpper, rawL1Cap), "literal raw l1");
const mass2 = raw.reduce((a, b) => a + b.a2, 0n);
const lag1 = [], lagMinus1 = [];
for (const a of raw) for (const b of raw) {
  if (a.Q !== b.Q) continue;
  let x = a.u, y = a.v;
  for (let j = 0; j < 5; j++) {
    if (mod41(x - b.u) === 0 && mod41(y - b.v) === 0) {
      if (j === 0) {
        check(a === b, "zero-lag alias is only identical");
      } else if (j === 1) {
        check(x === b.u && y === b.v, "forward alias exact over integers");
        lag1.push([a.re * b.re + a.im * b.im, a.im * b.re - a.re * b.im]);
      } else if (j === 4) {
        check(3 * a.u - 4 * a.v === b.u && -2 * a.u + 3 * a.v === b.v,
              "backward alias exact over integers");
        lagMinus1.push([a.re * b.re + a.im * b.im, a.im * b.re - a.re * b.im]);
      } else {
        throw new Error("unaccounted raw alias");
      }
    }
    [x, y] = [3 * x + 4 * y, 2 * x + 3 * y];
  }
}
for (const list of [lag1, lagMinus1]) {
  check(list.length === 2 && list.every(([re, im]) => re === -28 && Math.abs(im) === 96) &&
        list[0][1] === -list[1][1], "exact adjacent covariance");
}
check(mass2 === 6603300n && lt(q(mass2, 4000n ** 2n), sq(linearHSCap)), "linear HS");

// Actual zero-coarse nonscalar and ordinary collinear collision guards.
check(lt(add(q(1), q(2641n * k + 2640n, R)), sq(q(1001, 1000))), "zero-coarse nonscalar");
check(lt(mul(q(2), sum([q(1), q(681n * k, R), q(p ** 17n, R)])), sq(q(1422, 1000))),
      "nonzero coarse collinear");
const weightedCoarse = Array(1681).fill(0n);
const occupied = massByResidue.map((a, i) => [a, Math.floor(i / 41), i % 41])
                              .filter(([a]) => a !== 0n);
for (const [a, x, y] of occupied) for (const [b, z, w] of occupied) {
  const d = 41 * mod41(x + z) + mod41(y + w);
  const f = d === 0 ? 1001n : mod41(x * w - y * z) === 0 ? 1422n : 1000n;
  weightedCoarse[d] += a * b * f;
}
const rawPairSquare = q(weightedCoarse.reduce((acc, a) => acc + a * a, 0n),
                        25n * 1000n ** 2n * massDen ** 4n);
const cPair = q(784, 1000), cChron = q(392, 1000);
check(lt(rawPairSquare, sq(cPair)), "weighted nonscalar pair convolution");

// Mixed Schur caps using the twelve actual norm tags, not worst-case phase weights.
const mixedByQ = new Map();
for (const Q of qList) {
  const tag = mod(BigInt(-Q) * inverse(2n * root2, N) * epsilon, R);
  const terms = [];
  for (let v = 1; v <= 33; v++) {
    const nv = 34 - v, pieces = [];
    for (let d = 0; d < Math.min(v, nv - 1); d++) {
      const c = halfPower(v + 2 * d + 2 * Math.ceil((nv - d) / 2));
      pieces.push(mul(c, W(d, d, tag)));
    }
    if (v < nv - 1) {
      for (const [c, s] of quadraticTerms(nv - v, v)) pieces.push(mul(c, W(s, v, tag)));
    } else {
      const d = nv - 1, c = halfPower(v + 2 * d);
      pieces.push(mul(c, W(d, d, tag)));
    }
    terms.push(sum(pieces));
  }
  const squareCap = add(mul(q(40), sum(terms.map(sq))), sq(origin));
  const [a, b] = squareCap, scale = 10n ** 27n;
  const cap = (isqrt(a / (b * scale * scale)) + 1n) * scale;
  check(lt(squareCap, sq(q(cap))), "each mixed norm class upper");
  mixedByQ.set(Q, cap);
}
const weightedMixed = sum(qList.map(Q => q(massByQ.get(Q) * mixedByQ.get(Q), massDen)));
check(lt(weightedMixed, q(793n * 10n ** 29n)), "actual weighted mixed sum");
const Astar = add(prod([q(5), rawL1Cap, primitive]), mul(sqrt5, weightedMixed));
check(lt(Astar, q(1785n * 10n ** 29n)), "all-raw full B norm");

// Length-capped chronological ledger; reference S4 uses the actual scalar.
const depth = 155n, split = 47n;
check(m <= (1n << depth) && m > (1n << (depth - 1n)), "binary tree depth");
const extra = (depth - split) + 4n * depth;
check(extra === 728n, "length ceiling and pair +4 ledger");
const ledge = sum([mul(q(split), Astar), mul(rawL1Cap, q(m, 1n << split)), mul(rawL1Cap, q(extra))]);
check(lt(q(1), div(ledge, Astar)) && lt(div(ledge, Astar), q(482, 10)),
      "length ledger bracket");
const m32Upper = q(m * (isqrt(m) + 1n)), mm = q(m);
const scalarDistinct = prod([q(4), q(56, 4000n ** 2n), linearHSCap, m32Upper]);
const distinct = add(scalarDistinct, prod([cChron, mm, ledge]));
const refS4 = q(89, 100);
check(lt(add(sq(mul(cPair, q(m + 4n))), sq(mul(sq(linearHSCap), mm))),
         sq(mul(refS4, mm))), "actual B_m S4");
const repeatedPair = prod([sq(rawL1Cap), linearHSCap, m32Upper]);
const repeatedSingle = prod([q(1, 6), rawL1Cap, sq(rawL1Cap), mm]);
const refCube = prod([q(1, 6), Astar, refS4, mm]);
const E3 = sum([distinct, repeatedPair, repeatedSingle, refCube]);
const distinctRMS = div(distinct, q(N)), E3RMS = div(E3, q(N));
check(lt(distinctRMS, q(126n * 10n ** 23n)), "distinct cubic theorem bound");
check(lt(E3RMS, q(127n * 10n ** 23n)), "Taylor cubic theorem bound");

// Deterministic downward decimal truncation, for diagnostics only.
function scientific([a, b], digits = 12) {
  check(a > 0n && b > 0n, "positive printable rational");
  let e = a.toString().length - b.toString().length;
  const below = e >= 0 ? a < b * (10n ** BigInt(e)) : a * (10n ** BigInt(-e)) < b;
  if (below) e--;
  const scale = digits - 1 - e;
  const floor = scale >= 0 ? a * (10n ** BigInt(scale)) / b
                           : a / (b * (10n ** BigInt(-scale)));
  const s = floor.toString();
  check(s.length === digits, "scientific output digit count");
  return s[0] + "." + s.slice(1) + "e" + e.toString();
}

console.log("N=" + N);
console.log("k=" + k);
console.log("m=" + m);
console.log("raw_l1_up=" + scientific(totalRawUpper));
console.log("primitive_schur_up=" + scientific(primitive));
console.log("mixed_caps_by_q=" + qList.map(Q => Q + ":" + mixedByQ.get(Q)).join(","));
console.log("raw_weighted_mixed_up=" + scientific(weightedMixed));
console.log("Astar=" + scientific(Astar));
console.log("weighted_nonscalar_pair_square_up=" + scientific(rawPairSquare));
console.log("dyadic_bracket_over_Astar=" + scientific(div(ledge, Astar)));
console.log("distinct_RMS_expression=" + scientific(distinctRMS));
console.log("repeated_date_RMS_expression=" + scientific(div(add(repeatedPair, repeatedSingle), q(N))));
console.log("reference_cube_RMS_expression=" + scientific(div(refCube, q(N))));
console.log("cubic_Taylor_RMS_expression=" + scientific(E3RMS));
console.log("beta_cubed_normalized_HS_expression=" + scientific(mul(E3, q(N ** 3n, 10n ** 240n))));
console.log("PASS exact guards: full all-raw cubic only");
