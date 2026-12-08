#!/usr/bin/env node
"use strict";

// Fourier coefficients of (B'/7)^2 and B B''/49, where
// B=(1+cos(7 theta))(1-cos(theta)). All coefficients use one denominator.
const DEN = 1568n;
const terms = [[0, 4], [1, -4], [6, -2], [7, 4], [8, -2]];
const A = Array(17).fill(0n);
const C = Array(17).fill(0n);
const abs = x => x < 0n ? -x : x;
for (const [k, a] of terms) {
    for (const [l, b] of terms) {
        const s = BigInt(a * b);
        const d = Math.abs(k - l);
        const j = k + l;
        const p = s * BigInt(k * l);
        const q = -s * BigInt(l * l);
        A[d] += p;
        A[j] -= p;
        C[d] += q;
        C[j] += q;
    }
}
const table = [A, C];
const lipschitz = table.map(xs => [1, 3].map(n =>
    xs.reduce((sum, a, k) => sum + abs(a) * BigInt(k) ** BigInt(n), 0n)
));

let cells = 0, leaves = 0, depth = 0;
// Use theta=2 atan(s/H)+0 or +pi. The chart interval has radius 1/H.
function certify(s, H, sign, level) {
    ++cells;
    depth = Math.max(depth, level);
    const d = H * H + s * s;
    const c = sign * (H * H - s * s);
    const z = sign * 2n * H * s;
    let x = 1n, y = 0n;
    const values = [0n, 0n], seconds = [0n, 0n];
    for (let k = 0; k <= 16; ++k) {
        if (k) [x, y] = [c * x - z * y, z * x + c * y];
        for (let j = 0; j < 2; ++j) {
            values[j] = d * values[j] + table[j][k] * x;
            seconds[j] = d * seconds[j] - BigInt(k * k) * table[j][k] * x;
        }
    }
    const p = d ** 16n;
    const strong = values.some((v, j) =>
        10n ** 10n * (H * abs(v) - 2n * p * lipschitz[j][0]) > H * p * DEN);
    const curved = seconds.every((v, j) =>
        10n ** 6n * (H * v - 2n * p * lipschitz[j][1]) > H * p * DEN);
    if (strong || curved) {
        ++leaves;
        return;
    }
    if (level >= 30) throw new Error(`unresolved interval at ${s}/${H}`);
    certify(2n * s - 1n, 2n * H, sign, level + 1);
    certify(2n * s + 1n, 2n * H, sign, level + 1);
}
for (const sign of [-1n, 1n]) certify(0n, 1n, sign, 0);
if (cells !== 100330 || leaves !== 50166 || depth !== 20) {
    throw new Error(`unexpected certificate counts: ${cells}/${leaves}/${depth}`);
}
console.log({ cells, leaves, depth });
