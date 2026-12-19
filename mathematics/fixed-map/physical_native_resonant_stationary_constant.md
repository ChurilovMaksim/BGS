# The spectral-diagonal constant in the resonant cross-residue sector

Use the original zero-character fixed-strength \(U=KM\) with
\(\tau=10^{-80}\) on \(N=41^n\). Let \(W_v\) be the raw modular Weyl
operators, with \(M W_v M^*=W_{Tv}\) for the corresponding exact
transport convention. At a positive integer clock \(5\mid m\), write
\(g=d_m\); by [TRACE-786](physical_native_41power_two_clock_weights.md) this
is \(41^{\min(n,v_{41}(m)+1)}\). For the proof only the divisor and
its exact valuation density are needed from that result.

Split the first kick into residue classes \(K=\sum_{\rho\bmod g}K_\rho\)
by retaining the Weyl labels \(u\equiv\rho\bmod g\). Define
\[
 z_{m,\rho}=\mathrm{tr}_N(K_\rho K^* U^m),\qquad
 z_m=\sum_\rho z_{m,\rho}=\mathrm{tr}_N U^m .
\]
This is an exact decomposition on the unaveraged physical map; in
particular \(K_\rho K^*U^m=K_\rho M U^{m-1}\).
In an orthonormal eigenbasis \(U\psi_i=\lambda_i\psi_i\), write
\(a_\rho(i)=\langle\psi_i,K_\rho K^*\psi_i\rangle\). We call the terms
with the same spectral index \(i\) in
\[
 |z_m|^2-\sum_\rho |z_{m,\rho}|^2
  =N^{-2}\sum_{i,j}
     \lambda_i^m\overline{\lambda_j^m}
      \left(1-\sum_\rho a_\rho(i)\overline{a_\rho(j)}\right)
\]
the *spectral diagonal of the cross-residue sector*. This terminology
does not refer to an orbit diagonal, a Weyl-coordinate diagonal, or
the full signed sector. It refers to the displayed matrix expansion.

**Proposition.** For any nonnegative Lipschitz \(w\) compactly supported
in \((0,\infty)\), the sum of the above spectral-diagonal contributions
with weights \(w(m/N)\) at physical resonant clocks \(5\mid m\) converges to
\[
 \frac15\left(1-\frac1{41^2+41+1}\right)\int_0^\infty w(t)\,dt .
\]
The same-residue spectral-diagonal contribution converges to
\(\big(5(41^2+41+1)\big)^{-1}\int w\).
For \(w(t)=16(1-4|t-3/2|)_+^2\), the two constants are
\(4592/8615\) and \(8/25845\). No estimate of the unlike-spectral-index
terms is asserted.

## Spectral mass of a fixed residue decomposition

Let \(q=N/g\), and \(H=q(\mathbb Z/N)^2\); it has \(g^2\) elements.
The Weyl character on coefficient \(u\) under \(W_h\) conjugation is
\(e_N(\sigma(h,u))\). It is constant on each residue class modulo \(g\)
for \(h\in H\), and these characters are the full Fourier dual of
the residue classes. The exact character transform of the marks is
\[
 \sum_\rho e_N(\sigma(h,\rho))a_\rho(i)
     =\langle\psi_i,C_h\psi_i\rangle,\qquad
 C_h=W_h K W_h^*K^* .
\]
Thus the total same-residue spectral-diagonal mass per basis vector,
averaged over the basis, equals
\[
 \varepsilon_{N,g}=\frac1N\sum_{i,\rho}|a_\rho(i)|^2
   =\frac1{g^2}\sum_{h\in H}\frac1N\sum_i
              |\langle\psi_i,C_h\psi_i\rangle|^2 .
\]
In particular \(0\le\varepsilon_{N,g}\le1\) at every dimension,
because the insertions are unitary. The orthogonality identity is
algebraic; the physical trace is still at the original phase.

Fix \(g=41^e\) first. Eventually \(g^2\mid N\), so \(H\) is a fixed-order
commuting Weyl torsion group as in
[TRACE-804](physical_native_critical_directed_sector_profile.md).
The exact covariance of the bare map rewrites
\[
 U^* C_h U=U^* W_h U W_{-T^{-1}h}.
\]
Both translations belong to the same fixed torsion group, and for
\(h\ne0\) the pair is not \((0,0)\). Equation (2) of TRACE-804 therefore
gives normalized Hilbert--Schmidt self-correlation tending to zero at
each fixed nonzero adjoint time for this echo.
The commutant projection of the echo has normalized Hilbert--Schmidt
norm no larger than each finite Cesàro average of its adjoint iterates. For a fixed number \(R\)
of slots the squared mean norm tends to \(1/R\); then let \(R\) grow.
Consequently the normalized squared norm of the commutant projection
of each nonzero \(h\) echo tends to zero. The squared diagonal norm in
any eigenbasis is no larger, since that diagonal space is contained
in the commutant; simplicity is unnecessary. The \(h=0\) insertion is
exactly \(I\). It follows that
\[
 \varepsilon_{N,g}\longrightarrow g^{-2}
 \quad\text{for each fixed }g=41^e.
\]
At the same fixed \(g\) one also gets convergence, in trace norm of
the fixed-size matrix, of
\(N^{-1}\sum_i [a_\rho(i)\overline{a_\sigma(i)}]_{\rho,\sigma}\)
to the rank-one matrix with every entry \(g^{-4}\):
in the finite Fourier basis only the zero character survives in
normalized mean-square norm.

## Canonical weighting and the valuation tail

At each clock in the \(g\) shell the two spectral-diagonal
contributions are, respectively, \((1-\varepsilon_{N,g})/N\) and
\(\varepsilon_{N,g}/N\). For \(n>e\), exact shell clocks are multiples
of \(5\,41^{e-1}\) but not of \(5\,41^e\). Hence for fixed \(e\),
\[
 \frac1N\sum_{m:\,d_m=41^e,\;5\mid m} w(m/N)
  \ \longrightarrow\ \frac{8}{41^e}\int_0^\infty w(t)\,dt .
\]
This is an ordinary Riemann sum at a fixed congruence spacing.
For \(e>E\), all the corresponding clocks, including the top shell
when it occurs, are multiples of \(5\,41^E\); on the support of \(w\)
there are \(O_w(N\,41^{-E}+1)\) of them. Both spectral-diagonal terms
are in \([0,1/N]\), so the omitted total is \(O_w(41^{-E}+1/N)\).
There is no uniform-in-\(g\) Egorov or mixing estimate in this passage.

Finally,
\[
 \sum_{e\ge1}\frac{8}{41^e}=\frac15,\qquad
 \sum_{e\ge1}\frac{8}{41^e}\,41^{-2e}
    =\frac{8}{41^3-1}=\frac1{5(41^2+41+1)}.
\]
Subtract the second sum from the first and multiply by \(\int w\).

## Exact scope

The result evaluates a component of order one at original physical
times and fixed coupling. The other spectral terms are not positive
term by term: they carry \((\lambda_i\bar\lambda_j)^m\), \(i\ne j\).
They can therefore compensate the computed component. No lower bound
for the physical whole band, no sign of the full cross-residue
sum, and no implication for a one-origin weak Sine₂ law is asserted.
