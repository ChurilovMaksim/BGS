# Recovering the raw trace without discarding phases

This note gives a stable readout for the original fixed-strength map
and an obstruction to replacing its complex data by magnitudes. The
obstruction is for the **bare** quantization only. Neither result evaluates
the signed Heisenberg-band sum or changes the status of BGS-TRACE-005.

## 1. Readout from one adjacent centered field

Write \(\tau_N=\operatorname{Tr}/N\), \(z_j=\tau_N(U_N^j)\) and
\(B_j=U_N^j-z_j I\). For any unitary,
\[
z_m=\tau_N(U_N^*B_{m+1})+\overline{z_1}z_{m+1}.
\]
The first term follows by expanding the subtraction in \(B_{m+1}\).
The one-step formula of [TRACE-109](inserted_trace_coboundary.md)
gives \(z_1=O(N^{-1})\) for the actual map, so this is a linear
readout of \(z_m\) with uniform \(O(N^{-1})\) amplitude error.
One can remove the latter error exactly using
\[
(1-|z_1|^2)z_m
 =\tau_N(U_N^*B_{m+1})+\overline{z_1}\tau_N(U_NB_m)
\]
for nonscalar \(U_N\). Both formulas use phases.

On \(O(N)\) consecutive clocks the readout error has \(\ell^2\) norm
\(O(N^{-1/2})\). Thus the readout and the original trace sequence have
equivalent bounded squared sums and, when bounded, their smooth weighted
squared sums differ by \(o(1)\). These statements use the normalization
\(\sum_m |z_m|^2=N^{-2}\sum_m|\operatorname{Tr}U_N^m|^2\).
In contrast, a same-clock recovery by
\(|z_m|^2=1-\|B_m\|_{\mathrm{HS},\tau_N}^2\) requires \(o(N^{-1})\)
precision on the squared centered norm to resolve the CUE scale.

Traceless approximations to \(B_{m+1}\) with total squared normalized
Hilbert–Schmidt error \(o(1)\) on that band preserve the readout.
In particular, the higher-order
[cross-frame reconstruction](physical_native_raw_continuous_coherent_reconstruction.md)
with order \(d\ge3\) has adequate absolute precision: a uniform
cross-frame error \(O(N^{-d/2})\) gives squared normalized
Hilbert–Schmidt error \(O(N^{1-d})\) by the tight frame. Projection to
traceless matrices is contractive. This is a statement about precision,
not an estimate of the resulting contraction.

## 2. A sparse set of labels cannot supply the readout

In the modular Weyl basis, put \(u_a=\tau_N(W_a^*U_N)\). Uniformly in
the label, \(|u_a|\le C/N\). To see this, use the four-sheet
[one-step finite-grid parametrix](finite_grid_one_step_trace.md), (2)
and (7). Its \(O(N^{-3/2})\) unnormalized Hilbert–Schmidt error
becomes \(O(N^{-1})\) in the unnormalized trace with any unitary
insertion. On the approximant a Weyl translation replaces the diagonal
in each sheet by \(Q=q,\ s=q-t+\ell\), where \(t\) is a bounded real
lift of the fractional shift, and adds a linear phase with bounded
slope. The second derivative of the bare restricted phase is exactly
\(-1\); the kick changes it by \(O(\tau)\), uniformly over these
parameters. The deck rules allow the same smooth coordinate cutoffs
as in (8) of the finite-grid proof. Poisson summation leaves a
uniformly bounded number of near aliases, each bounded by
\(O(N^{-1/2})\) under the second-derivative estimate. Far aliases
are summable by integration by parts. The outer \(\sqrt N/2\)
factor therefore gives the stated cap.

Consequently discarding any \(o(N)\) labels in
\(\tau_N(U_N^*B_{m+1})\) changes it by \(o(N^{-1/2})\), by Weyl
Parseval and \(\|B_{m+1}\|_{\mathrm{HS},\tau_N}\le1\).
The proposed estimate must address the sum over many labels. A
collection of sparse resonances cannot account for this linear readout.

## 3. Exact obstruction to a magnitude-only readout

Let \(M_N\) be the bare quantization, \(L=\begin{pmatrix}3&-4\\-2&3\end{pmatrix}\)
and \(p\) an odd prime. Let \(b\) be the order of \(L\) modulo \(p\).
Since the discriminant 32 is nonzero modulo \(p\), the two reciprocal
eigenvalues have the same order: \(L^r-I\) is invertible modulo \(p\)
iff \(b\nmid r\). In particular \(b>2\), because \(L\not\equiv\pm I\).
Write \(L^b=\begin{pmatrix}a&2c\\ c&a\end{pmatrix}\) and
\(h=v_p(L^b-I)\), the minimum valuation of its entries. From
\(a^2-2c^2=1\) and \(a\equiv 1\bmod p\) we obtain
\(v_p(a-1)=2v_p(c)=2h\).
Thus \(C=(L^b-I)/p^h\) is invertible modulo \(p\).
Binomial lifting for odd \(p\) gives
\((L^{bp^d q}-I)/p^{h+d}\equiv qC\bmod p\) for \(p\nmid q\).

Take \(N=p^{2s}\), \(s\) sufficiently large, and \(T=bp^{2s-h}\).
Then \(T\) is the order modulo \(N\). Set
\(j=\lfloor p^h/b\rfloor+1\), \(d_s=bp^{s-h}+1\), and
\(k_\pm=jT\pm d_s\). Both \(k_\pm\) lie in \((N,2N)\) for large
\(s\): \(jT/N\in(1,2)\) is fixed and \(d_s/N\to0\).
Both \(L^{k_\pm}-I\) are invertible modulo \(N\). Under modular
[exact Egorov](physical_native_literal_raw_clock_grouped_fourth.md),
conjugating \(M_N^{k_\pm}\) by Weyl operators therefore translates
its labeled Weyl coefficients transitively, up to unit phases.
Their magnitudes coincide label by label, all equal to 1 with
unnormalized traces by Weyl Parseval. This remains true on the
nonzero labels after centering.

But \(k_+-1=bp^{s-h}(jp^s+1)\), whereas \(k_--1\equiv-2\bmod b\).
Their fixed-label counts are \(N\) and 1, respectively. Exact Egorov
computes the squared trace as the trace of conjugation on the Weyl
basis, so
\[
|\operatorname{Tr}M_N^{k_+-1}|^2=N,\qquad
|\operatorname{Tr}M_N^{k_--1}|^2=1.
\]
The same adjacent labeled magnitudes can therefore accompany a
CUE-scale contrast in the preceding raw trace. The arithmetic and
short finite checks are reproduced in the
[verification packet](../../evidence/research/20261213_adjacent_centered_gate/README.md).
This does not compare the full ordered multitime data and is not an
obstruction to the BGS law at nonzero fixed kick.

## Remaining estimate

Evaluate the band energy of the **complex** readout from Section 1
on the original map. The trace identity does not provide it. Section 2
allows sparse excision and Section 3 rules out keeping magnitudes alone;
neither justifies a phase-independence assumption.

## Registry and verification scope

BGS-TRACE-671. Lean certifies finite modular arithmetic only.
