"use strict";

// Exact arithmetic for the common-parity primitive flux and scalar phase.
// No physical marked trace energy, QE statement, or limit is computed here.
const S = [[3n, 4n], [2n, 3n]];
const C = [[3n, 2n], [4n, 3n]];
const L = [[3n, -4n], [-2n, 3n]];
const I = [[1n, 0n], [0n, 1n]];

function mul(A, B) {
  return A.map((row) => [0, 1].map((j) => row[0] * B[0][j] + row[1] * B[1][j]));
}

function power(A, n) {
  let result = I;
  for (; n > 0; n >>= 1, A = mul(A, A)) {
    if (n & 1) result = mul(result, A);
  }
  return result;
}

function sub(A, B) {
  return A.map((row, i) => row.map((x, j) => x - B[i][j]));
}

function apply(A, x) {
  return A.map((row) => row[0] * x[0] + row[1] * x[1]);
}

function eq(x, y, context) {
  if (x !== y) throw new Error(context + ": " + x + " != " + y);
}

let cases = 0;
for (let m = 1; m <= 129; m += 1) {
  const r = Math.floor(m / 2);
  const a = power(S, r)[0][0];
  const b = power(S, r)[1][0];
  const am = power(S, m)[0][0];
  const bm = power(S, m)[1][0];
  const odd = m % 2 !== 0;
  const q = odd ? 2n * (a + 2n * b) : 4n * b;
  const J = sub(power(S, m - r), power(L, r));
  for (const j of [-7n, -3n, -1n, 1n, 3n, 7n]) {
    const y = odd ? [j, j] : [j, 0n];
    const z = [y[1], -y[0]];
    const charge = apply(J, z);
    const x = apply(power(C, r), y);
    const xRep = [x[0], x[1] - j * q];
    const defect = apply(sub(power(C, m), I), xRep);
    eq(charge[0], -j * q, "horizontal charge");
    eq(charge[1], 0n, "vertical charge");
    eq(defect[0], 0n, "primitive horizontal flux defect");
    eq(defect[1], j * q, "primitive vertical flux defect");
    eq(2n * x[1], j * q, "common vertical flux representative");
    const Lmz = apply(power(L, m), z);
    const omega = z[0] * Lmz[1] - z[1] * Lmz[0];
    eq(2n * (am - 1n) * omega, j * j * bm * q * q, "common scalar phase");
    cases += 1;
  }
}
console.log("Exact primitive two-mark grid, charge, and phase cases: " + cases + ".");
