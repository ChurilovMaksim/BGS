"use strict";

// Exact first-variation enclosures, reproduced with Node.js.
// Usage: node check_physical_bloch_interference.js [4096|8192]
const L = Number(process.argv[2] ?? 4096);
if (![4096, 8192].includes(L)) throw new Error("grid must be 4096 or 8192");
const Q = 100000n;
const R = 10n ** 28n;
const Z = 1000000000n;

const ceil = (a, b) => (a + b - 1n) / b; // nonnegative numerators
const floorSigned = (a, b) => (a >= 0n ? a / b : -ceil(-a, b));
const ceilSigned = (a, b) => -floorSigned(-a, b);

// Enclose Q * phi(i/L) by integers.
const phiLo = [], phiHi = [];
for (let i = 0; i <= L; i++) {
    const a = BigInt(L * L), b = BigInt(L * L - i * i);
    if (!b || a >= 16n * b) {
        phiLo.push(0);
        phiHi.push(b ? 1 : 0);
        continue;
    }
    let termLo = R, termHi = R, sumLo = R, sumHi = R;
    for (let j = 1n; j <= 100n; j++) {
        termLo = termLo * a / (b * j);
        termHi = ceil(termHi * a, b * j);
        sumLo += termLo;
        sumHi += termHi;
    }
    sumHi += 2n * ceil(termHi * a, 101n * b);
    phiLo.push(Number(Q * R / sumHi));
    phiHi.push(Number(ceil(Q * R, sumLo)));
}

// Enclose the square of the convolution with denominator (L Q²)².
const wLo = [], wHi = [];
for (let k = L; k <= 2 * L; k++) {
    let a = 0, b = 0;
    for (let j = k - L; j < L; j++) {
        a += phiLo[j + 1] * phiLo[k - j];
        b += phiHi[j] * phiHi[k - j - 1];
    }
    if (!Number.isSafeInteger(b)) throw new Error("quadrature overflow");
    wLo.push(BigInt(a) ** 2n);
    wHi.push(BigInt(b) ** 2n);
}

// Euclid in the exact safe-integer range used by all dimensions below.
function inverse(a, n) {
    let [r, s, x, y] = [n, a, 0, 1];
    while (s) {
        const q = Math.floor(r / s);
        [r, s, x, y] = [s, r - q * s, y, x - q * y];
    }
    return r === 1 ? (x % n + n) % n : -1;
}

function checkDimension(n) {
    const sinGrid = [];
    for (let j = 0; j < n; j++) {
        const quadrant = Math.floor(4 * j / n);
        let r = 4 * j % n;
        if (quadrant % 2) r = n - r;
        const v = Z * 314159265n * BigInt(r) / (200000000n * BigInt(n));
        let term = v, sum = v;
        for (let u = 1; u <= 8; u++) {
            term = term * v * v / (Z * Z * BigInt((2 * u) * (2 * u + 1)));
            sum += u % 2 ? -term : term;
        }
        sinGrid[j] = Number(quadrant >= 2 ? -sum : sum);
    }

    let a = 1, b = 0, lo = 0n, hi = 0n;
    for (let m = 1; m < 2 * n; m++) {
        [a, b] = [(3 * a + 2 * b) % n, (4 * a + 3 * b) % n];
        if (m <= n) continue;
        const v = inverse(((8 * (a - 1)) % n + n) % n, n);
        if (v < 0) continue; // exactly zero derivative at singular powers
        const h = b * v % n;
        if (!Number.isSafeInteger(b * v)) throw new Error("Cayley overflow");
        const f = -(sinGrid[71 * h % n] + 2 * sinGrid[97 * h % n] + sinGrid[127 * h % n]);
        const l = BigInt(f - 200), u = BigInt(f + 200);
        const k = Math.floor(m * L / n) - L;
        lo += BigInt(m) * l * (l < 0n ? wHi[k] : wLo[k + 1]);
        hi += BigInt(m) * u * (u > 0n ? wHi[k] : wLo[k + 1]);
    }
    const den = BigInt(n) * (BigInt(L) * Q * Q) ** 2n * 2n * Z;
    if (!(lo > 0n || hi < 0n)) throw new Error("unresolved sign at N=" + n);
    return {
        n,
        lower_numerator_over_1e9: floorSigned(lo * Z, den).toString(),
        upper_numerator_over_1e9: ceilSigned(hi * Z, den).toString(),
        sign: lo > 0n ? "+" : "-"
    };
}

const rows = [11, 121, 1331, 14641, 161051].map(checkDimension);
if (rows.map(row => row.sign).join("") !== "-+++-") throw new Error("unexpected signs");
console.log(JSON.stringify(rows, null, 2));
