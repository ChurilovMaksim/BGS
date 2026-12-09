"use strict";

// Exact arithmetic for the compatible Bloch fibres and small insertion labels.
// This does not evaluate any physical trace or the Fourier-filter approximation.

const S = [[3n, 4n], [2n, 3n]];
const L = [[3n, -4n], [-2n, 3n]];
const Id = [[1n, 0n], [0n, 1n]];

function mul(A, B) {
  return A.map((row) => [0, 1].map((j) => row[0] * B[0][j] + row[1] * B[1][j]));
}

function power(A, n) {
  let result = Id;
  let base = A;
  for (; n > 0; n >>= 1, base = mul(base, base)) {
    if (n & 1) result = mul(result, base);
  }
  return result;
}

function tr(A) {
  return [[A[0][0], A[1][0]], [A[0][1], A[1][1]]];
}

function sub(A, B) {
  return A.map((row, i) => row.map((x, j) => x - B[i][j]));
}

function apply(A, x) {
  return A.map((row) => row[0] * x[0] + row[1] * x[1]);
}

function eq(x, y, message) {
  if (x !== y) throw new Error(message + ": " + x + " != " + y);
}

let checks = 0;
for (let m = 5; m <= 143; m += 1) {
  const r = Math.floor(m / 2);
  const Sr = power(S, r);
  const Cr = tr(Sr);
  const Cm = tr(power(S, m));
  const A = sub(power(S, m - r), power(L, r));
  const a = Sr[0][0];
  const b = Sr[1][0];
  const odd = m % 2 !== 0;
  const qs = odd ? [2n * (a + 2n * b), 2n * (a + 2n * b)] : [4n * b, 2n * b];
  for (let i = 0; i < 2; i += 1) {
    const q = qs[i];
    for (let j = -5n; j <= 5n; j += 1n) {
      const y = i === 0 ? [j, 0n] : [0n, j];
      const z = i === 0 ? [0n, -j] : [j, 0n];
      const x = apply(Cr, y);
      const shift = apply(sub(Cm, Id), x);
      const v = apply(A, z);
      const expected = odd ? (i === 0 ? [-2n * j, -j] : [j, j])
                           : (i === 0 ? [-j, 0n] : [0n, j]);
      for (let k = 0; k < 2; k += 1) {
        eq(shift[k] % q, 0n, "compatible fibre");
        eq(v[k], q * expected[k], "integer Weyl charge");
      }
      if (j !== 0n && x.every((a) => a % q === 0n)) throw new Error("central sample");
      checks += 1;
    }
  }
}

console.log("Exact compatible-grid and charge cases: " + checks + ".");
