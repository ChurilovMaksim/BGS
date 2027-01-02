# Complete signed high-occupation localization and controlled Palm multiplicity for the literal W6 pair

**Native theorem (new signed occupation mechanism).** Use the fixed physical map, literal exact W6 roots including repetitions, odd $N$, proportional $AN\le m\le BN$, and the explicit shrinking radius $\delta_N=(\log^{(5)}N)^{-1}$ (or $(\log^{(4)}N)^{-\kappa}$ for sufficiently small fixed $\kappa$) of the audited one-body moving-hole theorem b7a5a850/f0f0c22a and ef6d1d7f. There is a real one-shore cyclic-invariant weight $0\le W_{N,m}(x)\le1$ with exact support on orbits that visit **every one** of $M\asymp\delta_N^{-2}$ mesh ball cells at least $q_N+1$ times, where $q_N=\lfloor c m/(M(\log N)^3)\rfloor\to\infty$. Uniformly for every literal deck character,
\[
 \left|\sum_x \beta_{N,m}(x)\psi(x)(1-W_{N,m}(x))\right|\le C N e^{-c' m/(\log N)^3}.
\]
Consequently the complete signed pair (and fixed bounded common-clock products of full traces) equals its product-weighted version up to exponentially small canonical error. For any pair in support, the genuine all-relative encounter count
\[
 n_{m,\delta_N}(x,y)=\#\{(i,j):d(F^i x,F^j y)<\delta_N\}
\]
satisfies $n_{m,\delta_N}\ge c m^2/(M(\log N)^6)$. Thus the exact unmarked Palm rerooting for this weighted pair has **pointwise polylog-controlled multiplicity** $m^2/n_{m,\delta_N}\le C M(\log N)^6$, not the previously uncontrolled $m^2/n$ in TRACE2134. The local weighted signed sum still requires evaluation; the theorem does not impose arbitrary weights or infer J2, Half or Sine2.

## 1. Uniform complex multiple-cell marked transfer
Take the precise mesh and heat-majority bumps $f_i$ of ef6d1d7f, $r=\delta_N/20$, supports before smoothing at radius $4r$, true plateaux at $2r$, deep exterior outside $5r$, exact real [0,1] and exponentially small tail $E_N\le C e^{-c N(\log N)^2}$. The finite mesh may be chosen quasi-uniform with spacing comparable to r, so $M\asymp r^{-2}$ and every point belongs to at most fixed C of the balls of radius $5r$ (on the flat torus).

For each i define the exact Bernoulli polynomial $P_{i,x}(z)=\prod_{t=0}^{m-1}(1-f_i(F^t x)+z f_i(F^t x))$. For every nonempty $J$ and each $|z_i|\le r_0=1/2$, the whole marked one-shore sum is
\[
 \sum_x \beta_x\psi(x)\prod_{i\in J}P_{i,x}(z_i)
 =\sum_x\beta_x\psi(x)\prod_{t=0}^{m-1}g(F^t x),\qquad
 g(u)=\prod_{i\in J}(1-f_i(u)+z_i f_i(u)).
\]
We claim a uniform bound $C N\log^C N e^{-c m/(\log N)^3}$ for all these complex polydiscs and all subset sizes. First note the crucial exact **sectorial product inequality**: for a single factor $h_i=1-(1-z_i)f_i$, $|h_i|\le1-(1-r_0)f_i$, $|1-h_i|\le(1+r_0)f_i\le C_0(1-|h_i|)$; telescope the product (order arbitrary) to get
\[
 |1-g|\le\sum_i |1-h_i|\prod_{j<i}|h_j|\le C_0(1-|g|),\qquad |g|\le1 .
\]
Thus $|1-g|^2\le C_0^2(1-|g|^2)$, with NO growth in number of simultaneous cell marks. For any i∈J, $1-|g|^2\ge1-|h_i|^2\ge(1-r_0) f_i$.

Let $D_g=AW(g)$ be the actual normalized coherent anti-Wick transform, not necessarily self-adjoint. Its exact compression-of-multiplication realization $D_g=V^*M_gV$ with isometry V gives
\[
 \|D_g u\|^2\le\langle u,AW(|g|^2)u\rangle,\quad
 \|(I-D_g)u\|^2\le\langle u,AW(|1-g|^2)u\rangle\le C_0^2(\|u\|^2-\|D_g u\|^2).
\]
Using the actual observation bump inside f_i plateau, AW positivity and ordinary Weyl product estimate, its observed energy is likewise bounded by C times this loss plus $O(h\log^C N)\|u\|^2$. The audited moving-hole undamped two-sided observation from b7a5a850 §3 now gives by exactly the energy telescope of TRACE2133 a gap $1-c/L_h^2$, $L_h=O(\log N)$, for each true damped word. No assumption of positivity of the complex matrix $D_g$; the contraction and comparison inequalities above provide all required ingredients.

Analytic strip moments are uniform over all polydisc parameters: on real slice each h_i contraction, in fixed $C'\sqrt h$ strip each is within $O(\sqrt h\log^C N)$ of its real value by the verified plateau derivatives. Product sup ≤$1+o(1)$ and fixed derivatives polylog by precisely the near-unit/finite Leibniz argument of ef6d1d7f §2. Contour shift and integration by parts give weighted Fourier moments polylog, with constants independent of J and z. Thus the TRACE2133 actual guiding/packet comparison, parity-vacuum return estimate $h\log^C N$ and physical deck ratio apply uniformly to these complex contractions (equivalently the complex Bernoulli extension already used for single mark in TRACE2133 fixed-trajectory theorem). Extract one trace-class step and absorb the geometric convolution as before. The vertical ratio removal costs exponential small by $|g|\le1$ on real torus. This proves the claimed uniform complete signed multivariate generating bound.

## 2. Simultaneous high occupancy by exact signed inclusion-exclusion
Choose fixed small c_2>0 and let $q_N=\lfloor c_2 m/[M(\log N)^3]\rfloor$. Define exact real probabilities $b_i(x)=\sum_{k=0}^{q_N}[z^k]P_{i,x}(z)$, and $W^0(x)=\prod_i(1-b_i(x))$. All are [0,1] and cyclically invariant, no external randomness in defining the deterministic marks. Expanding $1-W^0$ costs at most $2^M$ subset terms. For each nonempty J its complete signed subtotal $\sum \beta_x\psi(x)\prod_{i\in J} b_i(x)$ is the indicated simultaneous coefficient sum of the actual marked polynomial. Cauchy on the product circles radius $r_0$ bounds its modulus by
\[
 C N\log^C N\ e^{-c m/(\log N)^3}\,(q_N+1)^{|J|} r_0^{-q_N |J|}.
\]
The term count and coefficient count cost $O(M\log(m+2))=o(m/(\log N)^3)$ for the explicit fourth/fifth-log radius. The factor $r_0^{-q_N M}\le \exp(c_2\log(1/r_0)m/(\log N)^3)$ is absorbed by choosing c_2 sufficiently small once. Thus complete signed removed subtotal is $O(N e^{-c'm/(\log N)^3})$ uniformly in deck characters (no rootwise absolute evaluation of low occupation).

For the actual hard visit count $c_i(x)=\#\{t:d(F^t x,i)<5r\}$, if $c_i(x)\le q_N$, then success counts inside the expanded support can be at most q_N; outside, success probability of any exterior factor is at most E_N. A union bound gives $1-b_i(x)\le mE_N$ (this is a bound on the auxiliary polynomial coefficient probabilities, not on actual signed root amplitudes). Hence $W^0(x)\le m E_N$ on the union of such bad actual visit counts. Define W=0 there and W=W^0 elsewhere. The exact pointwise change everywhere is at most m E_N; multiplying by the actual exponential full-root half-density absolute mass is superexponentially small. The exact desired marked single-shore bound follows. For pairs independently multiply W(x)W(y); the difference from unrestricted pair traces factors using the already proved one-shore small differences and exact all-character cap. This works also for any fixed number of shores and independently chosen deck phases, with at most a fixed polynomial N prefactor; canonical O(N) clock sums preserve negligible error.

## 3. Abundant actual witnesses and controlled normalization
If W(x)W(y)>0, both actual orbits have at least q_N+1 visits within radius $5r$ of EACH grid center. For each i all the $c_i(x)c_i(y)$ ordered relative dates in this cell are genuine mutual encounters with distance $<10r<\delta_N$. For any fixed pair of dates at most C grid centers can count it, since each individual point belongs to at most C expanded grid balls. Therefore
\[
 n_{m,\delta_N}(x,y)\ge C^{-1}\sum_i c_i(x)c_i(y)\ge C^{-1}M(q_N+1)^2\ge c_3 m^2/(M(\log N)^6).
\]
The exact cyclic reroot identity of TRACE2134 §4 thus applies to the actual high-occupation weighted unmarked pair (its support has positive n):
\[
 \sum_{x,y}\beta_x\bar\beta_y W(x)W(y)=m^2\sum_{d(x,y)<\delta_N}\beta_x\bar\beta_y\frac{W(x)W(y)}{n_{m,\delta_N}(x,y)},
\]
with zero fraction outside support. More general marked characters must reroot with their original character update, not kept unchanged. The coefficient $m^2W(x)W(y)/n$ is bounded pointwise by $C M(\log N)^6$, rather than growing up to $m^2$. This gives a true quantitative full signed Palm localization to a small physical region; it is still a highly coupled weight depending on all actual visits, not an arbitrary multiplier permitted in other signed estimates. The remaining analytic evaluation must explicitly handle this weight or use another exact identity. No cold pair plateau, no full Half, no $J_2$ or Sine2 is asserted.
