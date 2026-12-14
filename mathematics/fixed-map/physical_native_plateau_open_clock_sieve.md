# Critical-energy characterization of the unit clock

**BGS-TRACE-720.** Quantitative equivalence for general unitary spectra.

Use [(O1)–(O5)](physical_native_plateau_open_derivative.md), with c any fixed positive constant. Place the physical
points \(x_j\bmod N\) by \(\lambda_j=e(x_j/N)\),
\(e(t)=\exp(2\pi it)\), and continue them periodically, including
multiplicities. Let
\[
 X(u)=\#\{x_j\in[u,u+1)\},\qquad
 D_N=\mathbb E_u (X(u)-1)^2 ,
\]
where u is uniform on the N-circle. Then, for arbitrary finite unitary
spectra along \(N\to\infty\),
\[
 \boxed{
 E_N(c)\to0\quad\Longleftrightarrow\quad D_N\to0
 \quad\Longleftrightarrow\quad
 \begin{gathered}
 \text{the random-origin point process tends to the uniformly}\\
 \text{translated unit lattice, with uniformly integrable}\\
 \text{squares of counts on bounded intervals}.
 \end{gathered}}                                                   \tag{O6}
\]
In particular the first condition is independent of the chosen fixed c.
This characterizes a **clock extreme**, not the CUE band and not
the behavior of every spectrum having \(V_N\to0\), as the comparison
in O4 shows. The theorem does not establish any of these conditions
for the physical kicked family.

### Open energy controls the closed counts

In addition to the one-cell difference (O2), the open energy
controls the full low clock range:
\[
    \sum_{1\le m\le N/3} r^{2m}|z_m|^2
                         \le(9+6/c)^2 E_N(c).                      \tag{O7}
\]
Indeed for \(N\ge3\) put \(h=\lfloor N/3\rfloor\) and on the
radius r use \(B_0=(2F_{2h}-F_h)*B\), where \(F_j\) is the
nonnegative mean-one Fejér kernel of Fourier coefficients
\((1-|m|/j)_+\). The multiplier is one through degree h,
between zero and one thereafter and zero from degree \(2h\).
In particular \(\|B_0\|_\infty\le3\).
By (O4), the m-th coefficient of \((1-B)L\) is
\((1-m/N)\widehat B(m)\). Thus
\(\|B_0\|_2\le3\|(1-B)L\|_2\le6\|L\|_2\).
Analyticity gives exact agreement of S and \(ZB_0\) through
degree h because \(S=ZB\). Finally
\[
  \|Z B_0\|_2\le \|Z-L\|_\infty\|B_0\|_2+
                       \|L\|_2\|B_0\|_\infty\le(9+6/c)\|L\|_2
\]
by (O5). This proves (O7); for \(N=2\) it is empty.

By Parseval,
\(D_N=2\sum_{m\ge1}\operatorname{sinc}^2(m/N)|z_m|^2\)
with normalized sinc. For every integer \(K\ge1\) we claim
\[
 D_N\le 2 e^{2cK}\left((9+6/c)^2+\frac{9 A_c}{4\pi^2}\right)E_N(c)
       + C_c(1+E_N(c))/K .                                         \tag{O8}
\]
Through KN apply (O7) and, when \(m/N>1/3\),
\(\operatorname{sinc}^2(m/N)\le 9\sin^2(\pi m/N)/\pi^2\)
with (O2). For the tail use, uniformly in any integer A,
\[
 \sum_{m=A}^{A+N}|z_m|^2
       \le 2\sum_{|m|<2N}(1-|m|/(2N))|z_m|^2
       \le 2\left(1+2 e^{4c}(\sqrt{E_N(c)}+1/c)^2\right).          \tag{O9}
\]
Indeed the Fejér weights shifted by A majorize one-half on the
indicated interval, and integrating the modulated Fejér kernel against
two copies of the spectral probability measure is bounded in absolute
value by the integral of the unmodulated nonnegative kernel.
The last inequality uses \(\|S\|_2\le\|L\|_2+1/c\) by (O5).
Multiply by the squared sinc tail and sum consecutive N-blocks.
This proves (O8), so if \(E_N(c)\to0\), take K arbitrarily large
after the limit to obtain \(D_N\to0\).

### Converse: a local cancellation in the Cauchy kernel

We prove the finite reverse bound \(E_N(c)\le C_c D_N\).
For a uniform origin u, take \(a(u)\in[0,1)\) to be the coordinate
relative to u of the sole point in the initial unit cell when
\(X(u)=1\), and set \(a(u)=0\) otherwise. Compare to the regular
grid of points \(u+j+a(u)\), \(j\in\mathbb Z\).
For \(0\le t\le1\) set
\[
 D_j(t;u)=\#\{x_i\in[u+j,u+j+t)\}-{\bf1}_{a(u)<t}.
\]
Uniformly in t,
\[
 \|D_j(t;\cdot)\|_2\le(3+2|j|)\sqrt{D_N},\qquad
 \|D_j(1;\cdot)\|_2=\sqrt{D_N}.                                   \tag{O10}
\]
Indeed \(D_0\) vanishes when \(X=1\), and otherwise is bounded by
\(X+1\le3|X-1|\). The difference from j to \(j+1\) is exactly
\(X(u+j+t)-X(u+j)\), giving (O10) in either direction by stationarity.

At \(z=r e(-u/N)\) let \(T(z)=z Z'(z)/N\). Then \(S=Z-1\) and T
are the sums over the N levels of the corresponding N-periodic
kernels at \(x_i-u\):
\[
 K(y)=\frac{\zeta(y)}{N(1-\zeta(y))},\quad
 J(y)=\frac{\zeta(y)}{N^2(1-\zeta(y))^2},\qquad
 \zeta(y)=r e(y/N).
\]
Use the subtracted kernel
\(\widetilde K(y)=K(y)-\int_0^1 K(y-t)\,dt\).
For \(F=\widetilde K,J\) and \(d(y)=\operatorname{dist}(y,N\mathbb Z)\)
we have
\[
 |F(y)|\le C_c(1+d(y))^{-2},\qquad
 |F'(y)|\le C_c(1+d(y))^{-3}.
\]
Indeed \(|1-\zeta(y)|\gg_c (1+d(y))/N\).
Differentiate J directly and use \(K'=2\pi iJ\) and the corresponding
integral of the first differences for \(\widetilde K,\widetilde K'\).
The subtraction is essential to obtain the extra inverse distance.

For either F compare the actual sum and the grid sum over the N
consecutive cells with indices closest to zero (either choice of tie).
In one cell the difference is
\[
 F(j+1)D_j(1;u)-\int_0^1F'(j+t)D_j(t;u)\,dt .
\]
This follows by integrating the constant-plus-derivative expression
for F against the two counting measures. By (O10) its L² norm is
\(O_c((1+|j|)^{-2}\sqrt{D_N})\), since \(1+d(j+t)\)
is comparable to \(1+|j|\) on these cells. Summing costs
\(O_c(\sqrt{D_N})\).

For a regular grid the removed average of K sums to zero, since
the N unit intervals tile a period and K has zero integral.
For the actual configuration the same removed average is
\(\int_0^1 S(r e(-(u+t)/N))\,dt\), of squared norm
\[
             \sum_{m\ge1} r^{2m}|z_m|^2\operatorname{sinc}^2(m/N)
                         \le D_N/2
\]
by Parseval for the original unit count X. Consequently
\(\|S-S_0\|_2+\|T-T_0\|_2\ll_c\sqrt{D_N}\),
where subscript zero means the comparison grid **at that u**, with
the derivative taken at a fixed grid before evaluation. For that grid,
\(S_0-T_0/(1+S_0)=0\) exactly by (O3)–(O4), and
\(|T_0|\le e^{-c}/(1-e^{-c})^2\). Since both reciprocals
\(1/Z,\ 1/(1+S_0)\) are bounded by 2, the identity
\(L=S-T/Z\) gives \(\|L\|_2\ll_c\sqrt{D_N}\). This proves the
claimed converse and hence the equivalence of the first two
conditions of (O6).

### Local counts

If \(D_N\to0\), the law of \(a(u)\) tends to uniform on the unit
interval: for any measurable subset the discrepancy is at most
\(\mathbb E[(X+1){\bf1}_{X\ne1}]\le3D_N\) by unit intensity.
By (O10) and the same cellwise integration, the random process and
the grid of offset \(a(u)\) have evaluations differing by \(o(1)\)
in L² on each fixed smooth compactly supported test. This gives
vague convergence in distribution, for instance by joint convergence
on finite test lists and tightness on compact intervals from the
uniform unit intensity. The squares of unit counts are uniformly
integrable since \(\|X-1\|_2\to0\); covering a fixed bounded
interval by finitely many unit intervals gives the same for its
count square. Conversely the random translated lattice almost surely
has no atom at either fixed endpoint, and the unit count there
is one. Weak convergence and the stated uniform integrability thus
give \(D_N\to0\). This finishes (O6).

## Sharp finite modulus from one low-frequency measurement

The logarithmic cutoff in (O8) is not necessary. For each c set
\[
 H_c=2e^{16c}\left((9+6/c)^2+\frac{9 A_c}{4\pi^2}\right).
\]
Then every finite spectrum as above satisfies
\[
 D_N\le 2\sqrt{H_c E_N(c)}+384 H_c E_N(c).
                                                               \tag{O11}
\]
The square-root exponent at zero cannot be improved in this generality.

Use the original convention \(Y(y)=X(y)-1\), counting \([y,y+1)\)
on the N-circle, and normalized Haar measure. Put
\(f=\varphi*Y,\ \varphi(y)=F_{8N}(y/N)\), using the Fejér
normalization of (O7) in turns. The proof of (O8) through \(8N\)
immediately gives \(\|f\|_2^2\le H_c E_N(c)\).
The mass of \(\varphi\) outside radius \(1/4\) is at most \(1/4\):
on \(0<|y|\le N/2\),
\(\varphi(y)\le N/(32y^2)\) by the sine formula.

Call y bad when the more populated of the two half-cells contains
\(k\ge2\) atoms. This half-cell remains in every unit window of
start within \(1/4\) of \(y-1/4\) for the left half, or \(y+1/4\)
for the right half. Therefore
\(f(y\pm1/4)\ge 3k/4-1\ge k/4\) for the appropriate sign.
Since \(|Y(y)|\le 2k\), for the restriction \(Y_b\) to bad starts,
\[
             \|Y_b\|_1\le\|Y_b\|_2^2\le128\|f\|_2^2
\]
by integrality and translation. On the other starts \(Y_g=Y-Y_b\)
takes values \(0,\pm1\), and opposite signs are separated by at least
\(1/2\): otherwise both atoms of a positive window avoid an overlapping
empty window and lie in a single half. Truncate \(\varphi\) to
\(|y|<1/4\); the positive and negative parts convolved with this
truncation have disjoint support up to null sets. The omitted mass
costs at most \(\|Y_g\|_1/4\), so
\(\|\varphi*Y_g\|_1\ge\|Y_g\|_1/2\).
Consequently
\(\|Y_g\|_2^2=\|Y_g\|_1\le2(\|f\|_2+\|Y_b\|_1)\).
This proves (O11).

For sharpness take \(N=2q\), with points \(2j,2j+1+2\varepsilon\)
for \(0\le j<q,\ 0<\varepsilon<1/2\).
Alternating gaps \(1\pm2\varepsilon\) give \(D_N=2\varepsilon\).
Now \(Q(z)=(1-z^q)(1+e(\varepsilon)z^q)\), so (O3) gives
\(D(z)=1-(1-e(\varepsilon))z^q/2\), whence
\[
 E_N(c)=\frac{e^{-c}\sin^2(\pi\varepsilon)}
                   {4(1-e^{-c}\sin^2(\pi\varepsilon))}.
\]
This comparison proves sharpness as \(\varepsilon\to0\), not an
assertion about the original map.
