# Totient weighting sharpens the log-free return bound

In the log-free [literal-map estimate](log_free_chronological_return_20261130.md) and its [all-odd toral extension](log_free_all_odd_toral_maps_20261130.md), replace every upper-bound factor \(d(N)\) in the moment estimate by
\[
 \mathcal D(N)=\sum_{d\mid N}\frac{\varphi(d)}d
               =\prod_{p^a\parallel N}\bigl(1+a(1-1/p)\bigr).
\]
Here \(\varphi\) is Euler's totient. The analytic constants do not change. The all-odd weak Sine₂ exclusion therefore holds under \(|\tau_N|N^{3/2}K_S(N)^{1/2}\mathcal D(N)^{1/4}\to0\) for a fixed weighted-summable real symbol, with \(K_S\) and the weight as in the general toral note. Its dimension-dependent-symbol variant acquires the same replacement. This is a sufficient condition, not an optimality statement.

## Replace the divisor majorant without changing the lag estimate

For positive integers \(m,g\), the identity \(\sum_{d\mid g}\varphi(d)=g\) gives
\[
 \min(m,g)\le \sum_{d\mid g}\varphi(d)\min(1,m/d),
\]
because every \(\min(1,m/d)\) is at least \(\min(1,m/g)\). At each Weyl output the earlier Cauchy–Schwarz argument has exactly the same multiplicity bound with the factor \(\min(m,g)\); use this new majorant when summing that bound over contributing pairs. For fixed first time \(i\), the lag bound at \(d\mid N\) is \(2(1+D_{uv}K_S(N)(N/r)m/d)\). Multiplying it by \(\varphi(d)\min(1,m/d)\) and using \(\min(1,m/d)\le m/d\) in the first term and \(\le1\) in the second gives at most
\[
 2m\bigl(1+D_{uv}K_S(N)(N/r)\bigr)\frac{\varphi(d)}d .
\]
Sum over \(m\) first times and all \(d\mid N\). This proves the replacement for the fourth moment and the chronological commutator simultaneously, including pairs whose determinant vanishes. Neither the label constants nor the bounded witness are altered.

## Explicit improvements at the literal coupling

For the maintained map, write \(K(N)=\prod_{p\mid N}(1+1/p)\) as before. Since \(a/(a+1)\ge1/2\),
\[
 K(N)^2\mathcal D(N)\le
 d(N)\prod_{p\mid N}(1+1/p)^2(1-1/(2p)).
\]
For \(0<x\le1/3\), the factor \((1+x)^2(1-x/2)\) is greater than one and increasing, with derivative \((3/2)(1+x)(1-x)\). At \(N\le10^{51}\) the existing exact enumeration bounds \(d(N)\) by 6,341,787,648 and permits at most 31 odd prime factors. The product over the smallest 31 odd primes times this divisor upper bound is strictly less than \(200600^2\), by rational arithmetic. Thus in the log-free trace inequality one can use
\[
 a\le 3.3|\tau|N^{3/2},\qquad
 z\le 54\cdot200600\,\tau^2 N^3 .
\]
The first symbol \(a\) in this display denotes the linear trace bound, not a prime exponent.

At \(\tau=10^{-80}\), the same fixed bounded modulated-count statistic on a 100,000-spacing window has an expectation larger than both the Haar CUE and Sine₂ means by the following amounts on the indicated odd range. All lower endpoints are \(10^{16}\).

| Upper endpoint | Upper bound on \(a\) | Upper bound on \(z\) | Gap strictly greater than |
|---:|---:|---:|---:|
| \(7\cdot10^{50}\) | 0.000620 | 0.371600 | 0.512 |
| \(7.8\cdot10^{50}\) | 0.000720 | 0.514100 | 0.164 |
| \(8\cdot10^{50}\) | 0.000750 | 0.555000 | 0.043 |

The [exact integer replay](../../computations/verification/log_free_return_envelope_replay.cjs) checks the product bound and the three comparisons by squaring positive leading quantities and cross-multiplying. These are finite exclusions with one fixed observable. The fixed nonzero coupling asymptotic is unchanged and remains open.
