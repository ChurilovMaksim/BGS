# A sharp phase-precision obstruction for centered local packet tests

**BGS-TRACE-685.**
This is an information bound built around the **actual** fixed-map
root coefficients. The modified arrays below are diagnostic surrogates,
not other solutions of the original quantum dynamics. This distinction
will be strict: on the chosen plateau they cannot satisfy even the
Newton identities of one matrix if the earlier clocks are retained.
The construction neither predicts the value of the physical plateau
nor supplies a counterexample to its convergence.

## J1. Data and statement

Take the literal fixed nonzero kick, odd \(N\to\infty\), and
\(5N/4\le m\le7N/4\). Write \(G_m=\operatorname{Fix}(L^m)\),
\(L=S^{-1}\), \(x=H_{\rm conj}X\), \(X\in G_m\),
\(\rho_X=\Lambda_m(x)^{-1}\) for the inverse unstable multiplier.
Use the actual complex weights
\[
  \beta_X=b_X\zeta_X,\qquad b_X=|\beta_X|,\quad |\zeta_X|=1,\quad
  Z_m=N^{-1}\sum_X\beta_X=N^{-1}\operatorname{Tr}U_N^m .
\]
The shifted arrays have the form \(\beta'_X=\beta_X e^{i\theta_X}\)
with real, cyclically invariant \(\theta_X\), zero on imprimitive
roots. Their phases are denoted by \(\zeta'_X\), their normalized sum
by \(Z'_m\). All moduli and hence all absolute-mass exclusions,
including the affine and grid-shadow exclusions, stay **exactly** the same.

For any prescribed complex \(a=a_m\), \(|a|\le2N\), these angles
can be chosen with
\[
 \begin{split}
 \sum_X(\beta'_X-\beta_X)&=a,\\
 \max_X|\theta_X|&\le C|a|5^{-m/2},\\
 \sum_X\theta_X^2&=2|a|^2(1+O(1/N)).                                \tag{J1}
 \end{split}
\]
The last norm uses **counting** measure, not Gibbs or normalized
counting measure. The factor 2 is optimal up to \(O(1/N)\), and a weighted chordal
optimization is exact (§J3 below).
There are fixed \(\delta,c>0\) such that simultaneously for all
integer \(|k|\le\delta m\) and physical Fourier labels
\(n\in\mathbb Z^2,\ |n|_1\le e^{\delta m}\),
\[
 \sum_X b_X\big((\zeta'_X)^k-\zeta_X^k\big)e(n\cdot x)
  =\mathbf1_{\{n=0\}}
       \big(a\mathbf1_{\{k=1\}}+\bar a\mathbf1_{\{k=-1\}}\big)
            +O(e^{-cm}).                                            \tag{J2}
\]
Here \(e(t)=e^{2\pi i t}\), whereas the angles \(\theta\) use radians.
In particular **every nonzero physical sideband** in this range is
exponentially stable in absolute, unnormalized error, even at the
first harmonic. Every fixed compact-Fourier Schwartz window K with
integral one then satisfies, uniformly in the center z,
\[
           B'_m(z)-B_m(z)=a/N+O(e^{-cm}),\qquad
           B'_m-Z'_m=B_m-Z_m+O_{L^\infty}(e^{-cm}),                 \tag{J3}
\]
for the packet fields of the split-line test. They are periodic-root
packet sums, **not** the complete centered matrices \(U_N^m-Z_m I\).

## J2. Exponential cancellation for the positive-weight harmonics

We give the key estimate on the physical coefficients themselves. With
\(S_m a_0=\sum_{j=0}^{m-1}a_0\circ L^j\), use the exact real-Planck
[Wiener sector transport, §§3–4, (W4)–(W6)](physical_native_exact_wiener_sector_harmonics.md).
It gives \(a_0\) real, \(\|a_0\|_{\mathcal A}<.001\),
\[
 b_{K,m}^{\rm plane}
   =c_{K,m}\lambda^{-m/2} e(K\mathcal S_m)\exp A_{K,m},\qquad
 \|A_{K,m}-S_m a_0\|_{\mathcal A}\le C(m/K+.22^m),\quad |c_{K,m}|=1 ,
\]
where \(\lambda=3+2\sqrt2\), the action includes the winding half-sign,
and \(\mathcal A\) denotes the ordinary Fourier Wiener algebra on
the bare torus. This notation \(b^{\rm plane}\) denotes a **complex**
coefficient. At K=N it equals \(\beta\) up to a common unit scalar.
By [the primitive modulus calculation, §1, (1)–(4)](physical_primitive_diagonal_phase_modulus_joint_20261208.md),
\(\rho_X=\lambda^{-m}\exp(2S_m a_0(X))\) exactly on the bare group,
\(b_X^2=\rho_X(1+O(1/N))\) uniformly, and every bare character sum
of \(b_{K,m}^{\rm plane}\) is bounded in modulus by K, also at even K.
The supremum of \(\rho_X\) is at most \(5^{-m}\) by cone expansion,
\(\sum_X\rho_X=1+O(e^{-cm})\), and its imprimitive mass is exponentially
small (sum over proper subperiods as in W3 of the split-line test).

For each positive integer j the exact comparison at \(K=jN\) yields
\[
 \rho_X\zeta_X^j
  =c\,\lambda^{-m/2} b^{\rm plane}_{jN,m}(X)
       \exp\big(2S_m a_0+ij\,\operatorname{Im} A_{N,m}-A_{jN,m}\big)(X),
 \qquad |c|=1 .
\]
The exponent has Wiener norm at most \(.001m+C(j+1)\): the zero-order
term is \(S_m a_0\), not zero, and taking imaginary parts contracts
the Wiener norm. Thus for \(\kappa=\frac12\log\lambda-.001>0\) and
any bare mark D on \(G_m\),
\[
 \left|\sum_X\rho_X\zeta_X^j D(X)\right|
    \le |j|N e^{-\kappa m+C(|j|+1)}
                              \|D\|_{\mathcal A(G_m)},\qquad j\ne0 .   \tag{J4}
\]
Use the exponential series, the all-character cap, and that restriction
to a finite subgroup does not increase the Wiener norm; for negative
j conjugate. For \(D(X)=e(n\cdot H_{\rm conj}X)\), use
[the polynomial Wiener estimate, §2 (A4)](physical_native_actual_phase_encounter_array.md):
\(\|D\|_{\mathcal A}\le C(1+|n|_1)^{1/s}\) with
\(s=1-10^{-30}\). Hence (J4) is exponentially small for
\(|n|_1\le e^{\delta m}\) and \(1\le|j|\le 2\delta m\)
with \(\delta>0\) sufficiently small.
For j=0 the same sum equals
\(\mathbf1_{\{n=0\}}+O(e^{-cm})\) by
[weighted periodic equidistribution, (5.6)](weighted_periodic_equidistribution.md),
since the physical mark has Lipschitz norm \(O(1+e^{\delta m})\)
and \(\delta\) is taken below the fixed periodic convergence exponent.
All these comparisons are unchanged at exponential precision if
imprimitive roots are deleted.

In particular (J4) is an actual signed estimate, for the squared-modulus
weight, not the positive-modulus weight of the unresolved trace.
For later use the same comparison, replacing \(2S_m a_0\) by
\(2A_{N,m}\) and dropping the imaginary term in the exponent at
\(K=2N\), gives
\[
                 \sum_X \beta_X^2=O(e^{-cm}).                        \tag{J5}
\]
Indeed \(2 A_{N,m}-A_{2N,m}=S_m a_0+O_{\mathcal A}(1)\).
This is an unconjugated square at the same root.

## J3. A phase-only change with a prescribed scalar

For a complex parameter b with \(|b|\le3N\) put
\[
       \theta_X(b)=\operatorname{Arg}\left(1+2b\rho_X/\beta_X\right)
\]
on primitive roots, zero otherwise. The symbol b in this formula is a
parameter, not \(b_X\). It preserves cyclic invariance. Since
\(|2b\rho_X/\beta_X|=O(N5^{-m/2})\), the argument is on the principal
branch. On primitive roots,
\[
 \theta_X(b)=2\rho_X\,\operatorname{Im}(b\overline{\beta_X})/b_X^2
                           +O(|b|^2\rho_X) .
\]
The real derivative of the error is \(O(|b|\rho_X)\) by the power
series at one. Thus \(|\theta_X(b)|\le C|b|\sqrt{\rho_X}\).
On the primitive set, for each integer k,
\[
 b_X\zeta_X^k(e^{ik\theta_X(b)}-1)
   = k\rho_X(b\zeta_X^{k-1}-\bar b\zeta_X^{k+1})
       +O(k^2 |b|^2 \rho_X^{3/2}).                                  \tag{J6}
\]
The remainder summed in absolute value is exponentially small on the
ranges above, since \(\sum_X\rho_X^{3/2}=O(5^{-m/2})\).
Use J2 for the linear terms. This proves (J2) with b in place of a,
up to the exponentially small errors; (J3) follows from the
\(O(N)\) retained Fourier coefficients of size \(O(1/N)\) in \(K_N\).

For exact scalar tuning, write
\(F_m(b)=\sum_X\beta_X(e^{i\theta_X(b)}-1)=b+R_m(b)\).
Then \(R_m(0)=0\), and \(R_m\) has real Lipschitz constant
\(O(e^{-cm})\) on this whole ball. Indeed the k=1 linear error has
this bound by (J4) and the mass estimate; the real derivative of the
Taylor remainder has sum bounded by
\(C |b|\sum_X\rho_X^{3/2}\), since
\(|\partial_b\theta_X|\le C\sqrt{\rho_X}\).
The contraction \(b\mapsto a-R_m(b)\) therefore preserves \(|b|\le3N\)
for large N and has a fixed point with
\(|b-a|\le C |a|e^{-cm}\). This yields the exact first line in (J1)
without changing (J2)–(J3). Omitting the scalar correction and simply
setting \(b=a\) also works to exponential precision.

Finally
\[
 \sum_X\theta_X(b)^2
    =2\sum_{X\ {\rm primitive}}\frac{\rho_X^2}{b_X^2}
                   (|b|^2-\operatorname{Re}(b^2\bar\zeta_X^2))
          + O(|b|^3 5^{-m/2}).
\]
Since \(\rho_X^2/b_X^2=\rho_X(1+O(1/N))\), (J4) proves the stated
counting-norm estimate.

This particular choice has an **exact** variational meaning.
Among all arrays with the same moduli, unchanged imprimitive terms
and prescribed scalar shift a it uniquely minimizes
\[
           \sum_{X\ {\rm primitive}} |\beta'_X-\beta_X|^2/\rho_X .
\]
Indeed minimizing this quantity is equivalent to maximizing the real
part of \(\sum_X\overline{\beta_X}\beta'_X/\rho_X\) over the primitive
set. Adding \(2\bar b\sum_X\beta'_X\) under the real part changes
the objective by a fixed constant. Each term separately is now
uniquely maximized by
\(\beta'_X=b_X(\beta_X+2b\rho_X)/|\beta_X+2b\rho_X|\);
the denominators are nonzero and the above fixed point ensures the
sum constraint. This optimization does not need cyclic invariance as
an imposed constraint, but its solution has it.

## J4. What is invisible to the split-line graphs

Use the split-line test (W1)–(W16) at \(N=7^n\), keeping exactly the
same deleted pair sets. Every retained field of primitive roots changes
by \(a/N+O(e^{-cm})\) since the imprimitive roots are unchanged.
Its old mean on each translated list is \(Z_m+O(e^{-cm})\), using
the signed imprimitive estimate (W17) there. For each fixed pair of
translated centers, the same-primitive-orbit subtotal is unchanged
exactly by the common cyclic phase, and the change on the affine-deleted
set is exponentially small by its absolute mass cap. Hence, uniformly
in every center, \(1\le h<T,\ 2\le H\le T\),
\[
 \begin{split}
 C'_{m,h}(z)-C_{m,h}(z)&=|Z'_m|^2-|Z_m|^2+O(e^{-cm}),\\
 P'_{m,H}(z)-P_{m,H}(z)&=(1-1/H)(|Z'_m|^2-|Z_m|^2)+O(e^{-cm}).
                                                                    \tag{J7}
 \end{split}
\]
For the first line expand the shifted product and use (W7) separately
on each linear term; the exact pointwise field bound (W11) absorbs
the exponential errors. Thus the h-dependent **contrasts** and the
centered short-average variance are exponentially stable, but the
unknown additive level of every single positive-lag graph is not.

Let \(w(t)=16(1-4|t-3/2|)_+^2\),
\(W_N=N^{-1}\sum_m w(m/N)\to8/3\), and
\(V_N=\sum_m w(m/N)|Z_m|^2\).
Here are two useful diagnostics.

1. For any fixed \(\alpha\ge0\), take
\(a_m=-N Z_m+\sqrt{\alpha N}\). This is within the allowed range
for large N since \(|Z_m|\le1\). Then \(V'_N=\alpha W_N\)
**exactly**. Moreover \(B'_m\) still satisfies the uniform pointwise
and band bounds (W11) since \(|Z_m|^2\le\int|B_m|^2\) and
\(\sum_m\alpha/N=O(1)\). Consequently the extremal remaining-graph
level in (W16), at \(H\log N/N\to\infty\), tends to
\((\alpha-3/2)8/3\). The three choices \(0,1,3/2\) yield levels
\(-4,-4/3,0\) with the same centered field data to exponential accuracy.

2. A change independent of knowledge of the trace works as well.
Take \(a_m=\sqrt N\, e(mj/N)\) for \(0\le j<N\). Setting \(b=a_m\)
without the fixed-point correction costs only an exponentially small
error. Then
\[
   \frac1N\sum_{j=0}^{N-1}
      |V_N^{\prime(j)}-V_N-W_N|^2
      \le \frac4N\sum_m w(m/N)^2 |Z_m|^2+O(e^{-cN})
      =O(1/\log N).                                                 \tag{J8}
\]
The equality of residues of two clocks in this support implies their
equality, so the inequality follows by orthogonality in j and
\(|\operatorname{Re}u|\le|u|\). Use (W11) for the last bound.
A density-one selection of these fully specified modifications
therefore shifts the plateau by \(8/3+o(1)\).

In neither case is a new operator claim intended. The modified
first harmonics need not retain the exact all-character cap, the
exact winding action, or the dynamical relations between clocks.
Keep all clocks below the selected plateau unchanged. Newton's
identities determine the characteristic polynomial of any N-by-N
matrix from the first N positive trace powers, hence also all higher
power traces. Therefore any nonzero plateau change **cannot** come
from a single such matrix with the retained clocks. In particular
there is no conflict with
[the adjacent centered-matrix readout, TRACE-671](physical_native_adjacent_coherent_phase_gate.md):
that estimate uses the full centered matrix at an adjacent clock
and the actual unitary recurrence, not a centered low-frequency scalar
packet field at each separate clock.

## J5. Sharp counting precision and Fourier complexity

On real angle arrays use the tangent map
\(M\theta=\sum_X i\beta_X\theta_X\), with complex outputs viewed
as real two-vectors. The two eigenvalues of \(MM^{\mathsf T}\) are
\[
                  \frac12\left(\sum_X|\beta_X|^2
                                   \pm\left|\sum_X\beta_X^2\right|\right)
                                =\frac12+O(1/N)
\]
by (J5) and the modulus comparison. The nonlinear remainder to the
trace change is bounded by
\(\tfrac12\max b_X \sum_X\theta_X^2\).
For an arbitrary real phase perturbation producing trace change a,
\(|a|\le2N\), either its counting norm already exceeds \(2|a|\)
or the remainder is \(O(5^{-m/2}|a|^2)\). The operator norm bound
for M now gives \(\sum_X\theta_X^2\ge(2-O(1/N))|a|^2\).
Thus the price in (J1) is sharp even among modifications not
restricted to primitive roots or to cyclic phases.
For \(|a|=\sqrt N\) the corresponding RMS over all bare roots is
\((1+O(1/N))\sqrt{2N/|G_m|}\).

This precision is costly in Fourier complexity. For any real phase
modification f, the exact all-character cap on the original array gives
\[
               |Z'_m-Z_m|\le\|e^{if}-1\|_{\mathcal A(G_m)} .         \tag{J9}
\]
An exponentially small sup norm for f together with \(e^{o(m)}\)
Fourier support would force its Wiener norm to be exponentially
small by Cauchy and normalized Parseval; the exponential series in
(J9) would then forbid a plateau-scale change. More quantitatively,
if \(|a|=\sqrt N\) and
\(\|f\|_{\ell^2({\rm counting})}\le C\sqrt N\),
the linear Taylor remainder above is exponentially small. Writing
D for the number of characters in f gives
\[
 \sqrt N+O(e^{-cm})= \left|\sum_X i\beta_X f_X\right|
       \le N\|f\|_{\mathcal A(G_m)}
       \le N\sqrt{\frac D{|G_m|}}\,C\sqrt N.
\]
Thus \(D\ge (1-o(1))|G_m|/(C^2N^2)\). This is a genuine
high-complexity obstruction, not a low-frequency change of the
physical kick. The optimal perturbation is pointwise tiny but does
not supply a consistent alternative quantization.
