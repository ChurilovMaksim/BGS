# Hard site-charge screens in the physical Heisenberg insertion (BGS-TRACE-738)

**14 December 2026. Scoped analytic proof.** Fix the unmodified odd-dimensional zero-character map \(U=KM\) at \(\tau=10^{-80}\). The [single rank-three insertion](physical_native_rank_three_single_clump.md) has the form
\[
 m\tau_N(T_{N,r}U^m), \qquad T_{N,r}=\sum_\pi B_\pi U^{-s_\pi},\quad
 \tau_N=\mathrm{Tr}/N .
\]
Each \(B_\pi\) is a signed open path kernel on \(s=s_\pi\le r\) steps with a rank-three equality pattern anchored at its first and last active dates. The unrestricted dates are not conditioned against coincidences. In the exact balanced Fourier expansion below, a date is active if it belongs to a nonsingleton block. Let each terminal have an arbitrary excluded set of at most \(M_*\) residues and each active interior date one of at most \(K_*\) residues. All sets may depend on the dimension, shape and date, **not** on the long clock \(m\).

Write \(T^{\rm bad}_{N,r}\) for the part with at least one excluded net charge, counted once. Put \(I_N=[5N/4,7N/4]\cap\mathbb Z\), \(w_m=16(1-4|m/N-3/2|)_+^2\), and \(\|z\|_w^2=\sum_{m\in I_N} w_m|z_m|^2\). For \(1\le r\), \(0\le K_*\le\sqrt N\), \(0\le M_*\le N\),
\[
 \big\|m\tau_N(T^{\rm bad}_{N,r} U^m)\big\|_w
 \le \frac{C^r(1+r)^5}{\sqrt{\log N}}
 \left(\frac{K_*}{\sqrt N}+\sqrt{\frac{M_*}{N}}\right). \tag{T0}
\]
In particular, for fixed \(0<\delta<1/2\), take \(r=\lfloor c_\delta\log N\rfloor\) with \(c_\delta>0\) sufficiently small. One can retain only the assignments with every active interior charge of centered magnitude above \(N^{1/2-\delta}\) and both endpoint charges above \(N^{1-\delta}\), at power-small weighted amplitude cost. The proof uses a two-terminal operator estimate for **arbitrary** hard sets; no smoothing of the test or averaging of the physical phases is required.

Inputs: the [plane lift and contour](physical_native_identified_path_kernel.md) (TRACE-443), [incidence and factored amplitude bounds](physical_native_identified_path_operator.md) (TRACE-734, §§1–3), and [fixed-insertion sampling](physical_native_cyclic_short_return_removal.md) (TRACE-733, H1).

## T1. Terminal estimate at arbitrary rank

Write \(\tau_N=\mathrm{Tr}/N\), \(\|B\|_\tau^2=\tau_N(B^*B)\). On an \(s\)-step open path let \(\pi\) impose a partition of the \(s+1\) dates with equality rank \(j\). There is **no** veto on further coincidences. Each nontrivial block of \(b\) dates has its exact character expansion
\[
  1_{\text{all equal}}=N^{-(b-1)}
       \sum_{\eta\in(\mathbb Z/N)^b,\ \sum\eta=0}
             e_N\left(\sum_i\eta_i x_i\right).
\]
For \(a=1,2\) specified active terminal dates amongst \(0,s\), keep only their net charges in arbitrary prescribed sets \(S_i\subset\mathbb Z/N\). Equivalently one may insert an arbitrary complex coefficient \(w(\eta_1,\ldots,\eta_a)\) on these net charges. Write \(e_N(t)=\exp(2\pi i t/N)\) and \(e(t)=\exp(2\pi i t)\). Write \(B_w\) for the resulting open kernel, keeping the original \(N^{-j}\) normalization. Optional additional fixed linear modulations at any dates are allowed.

Unless both tested endpoints constitute one block by themselves, we have (counting measure on charges)
\[
 \boxed{\quad\|B_w\|_\tau\le C^s N^{-j/2-a/2}
                         \|w\|_{\ell^2((\mathbb Z/N)^a)}.\quad}      \tag{T1}
\]
In particular a selector costs
\(C^s N^{-j/2}\prod_i\sqrt{|S_i|/N}\).
This holds for distinct terminal classes and for a common class containing an internal date. If the common class consists of the endpoints alone, the charges are opposite and the same bound holds with \(a=1\) and weight \(w(k,-k)\) in place of any two-charge weight. The one-terminal bound includes this case as well.

## T2. Terminal release and exact prefactors

In each affected class choose a root distinct from the tested terminals, internal if possible. With both terminals tested and their classes distinct the roots are distinct internal dates. With both tested and their class shared, the single internal root works for both. With one terminal tested and the opposite terminal in its class, one can also take that opposite terminal as root. The sole case with no available root after two tests is the exceptional pair in T1, reduced to one test. Fix the \(a\) independent tested charges; averaging all the other independent charges fully imposes the rank \(j-a\) star identification with the tested terminals detached. In particular the two terminal classes now differ, and both are fixed external coordinates. Let \(X\) denote only the \(a\) tested terminal positions in real grid units and, when \(a=1\), keep the remaining terminal coordinate \(Y\) fixed. Write \(z_i\) for the real coordinate of the root of tested terminal i, allowing identical roots or a fixed \(Y\).

The kernel is thus \(N^{-a}\sum_\eta w(\eta) A_\eta\). After complete grid lifting in the internal variables as in TRACE-443, every phase in \(A_\eta\) has, in addition to the signed forward physical one-step phases and possible linear terms, the continuous term
\[
                  \sum_{i=1}^{a} u_i (X_i-z_i),\qquad u_i=\eta_i/N ,
\]
in the convention \(\exp(2\pi i N\,\mathrm{phase})\). Choose the centered representatives for \(\eta\). The extension away from the frequency grid is made **after** the periodic internal grid lift, on each image and Poisson branch separately, so a period is never assumed for noninteger modulation. The remaining free internal dimension is
\(d=s+1-(j-a)-2=s-j+a-1\).
Each exact branch has prefactor
\(N^{-s/2+d-d/2}=N^{-(j-a+1)/2}\)
times an amplitude and a stationary phase \(\exp(2\pi i N f(X,u))\). The amplitudes include all bounded constants. We justify the needed uniform estimates next.

## T3. Mixed derivative and surface amplitudes

On the compact domain \(X\in[0,1]^a,\ u\in[-1,1]^a\), let \(Z(X,u)\) be the vector of internal critical coordinates, and let \(z_i^*(X,u)\) be the corresponding root, or the prescribed Y. The envelope identity gives
\[
                   \nabla_u f=X-z^* .
\]
For \(D\) the negative full phase Hessian in the independent position variables, TRACE-734 §1 gives nonpositive off-diagonals, row excess at least \(n_b/4\) for vertex b of incidence count \(n_b\), and off-diagonal absolute row sum at most \(3n_b/8\). The last assertion follows directly by summing the mixed Hessians on incident one-step edges; loops contribute no off-diagonal terms. Since \(D_{II}^{-1}\) is nonnegative, the matrix
\(Z_X=D_{II}^{-1}(-D_{IX})\)
is nonnegative. Put \(c_b=(-D_{IX}\mathbf1)_b\le3n_b/8\). Then
\[
      (D_{II}\mathbf1)_b\ge c_b+n_b/4\ge(5/3)c_b,\quad
      Z_X\mathbf1\le(3/5)\mathbf1 .
\]
Any row sublist, even with repeated rows or zero rows for fixed roots, satisfies the same estimate. Consequently for \(g(u)=f(X,u)-f(X',u)\), \(\Delta=\|X-X'\|_\infty\), and i realizing the maximum,
\[
      |\partial_{u_i}g|\ge(2/5)\Delta,\qquad
      \|\nabla_u g\|_\infty\le(8/5)\Delta .                         \tag{T2}
\]
These estimates hold throughout the frequency domain. In particular, even though a tied internal root gives two identical rows in \(z_X^*\), the matrix \(I-z_X^*\) remains uniformly invertible in the required maximum-norm sense.

For clarity, the derivative and summability estimates of TRACE-734 §2 extend to the new parameters. Differentiating the internal stationary equations once in \(u_i\) adds at most one unit coordinate vector on the right, and higher such direct derivatives vanish. The incidence inverse estimate
\(\|D_{II}^{-1}b\|_\infty\le4\max_l |b_l|/n_l\)
and induction using the uniformly bounded fixed-order spatial derivatives of each edge phase from order two onwards give bounded derivatives of \(Z\) through order five in \(X\) and \(u\). All nontrivial chain-rule right sides at a vertex are sums of \(O(n_l)\) bounded terms. Thus \(|\partial_u^\kappa g|\le C\Delta\) through \(1\le|\kappa|\le5\) by the envelope formula, including because it requires only one \(X\) derivative and at most four further \(u\) derivatives of a root.

Write the exactly translated stationary contour \(Z+v(t)\) of TRACE-734 §2, independent of parameters in its increments. In the exponent the internal remainder is the integral second-order Taylor remainder in \(v\). Through four \(u\) derivatives its bound is \(C\sum_l n_l t_l^2\), from the same spatial derivative bounds, with the direct linear modulation absent from this remainder. The exponential derivatives contribute only a fixed polynomial in
\(1+N\sum_l n_l \min(t_l^2,|t_l|)\),
absorbed in the decaying contour estimate. Indeed \(N\sum_l n_l t_l^2\) is at most that quantity plus its square. The Gaussian windows and bounded plane symbols admit the same fixed-order derivatives by Cauchy, with polynomial factors in \(s\) absorbed in \(C^s\). The branch amplitude has all \(u\) derivatives through order four bounded by \(C^s\exp(-c\sum_l|Z_l|)\). The bounded first derivatives of \(Z\) allow taking its supremum on the compact parameter domain at an extra \(C^s\) cost via evaluation at one reference point; use TRACE-443's cube packing \(\prod_l(1+C n_l)\le C^s\) there. Thus if \(A_\nu\) is a uniform bound on the amplitude and these derivatives for image/Poisson branch \(\nu\),
\(\sum_\nu A_\nu\le C^s\).
All constants are uniform in \(Y\) and in any other fixed linear modulations. When \(d=0\) the statements are direct without any internal contour.

## T4. Discrete frequency-to-output bound

In a branch consider the matrix with entries
\[
        N^{-a/2} b_\nu(X,\eta/N)\,e(N f(X,\eta/N))
\]
from the centered \(a\)-dimensional frequency grid to the tested endpoint grid. Multiply the smooth symbol by a fixed cutoff equal to one on the centered cube and supported inside \((-1,1)^a\), and take the enlarged input grid. The original matrix is a column compression. Split the output into boundedly many fixed cubes of side \(\le1/4\). For any two rows therein Poisson summation in the enlarged input gives the Gram entry as the sum of integrals with phases \(g(u)-l\cdot u\), \(l\in\mathbb Z^a\), no remaining prefactor. At \(l=0\) use the trivial bound for \(N\Delta\le1\) and integrate by parts four times in the direction \(i\) of (T2) otherwise. At \(l\ne0\) use the coordinate of largest \(|l_i|\); the derivative has magnitude \(\ge\|l\|_\infty/2\) by the output splitting. The derivative bounds of T3 and the smooth cutoff give total Gram bound
\[
 C A_\nu^2\big((1+N\Delta)^{-4}+N^{-4}\big).
\]
In particular all aliases sum absolutely in dimensions \(a=1,2\). The row sums are \(O(A_\nu^2)\), so Schur and the bounded output split give operator bound \(C A_\nu\). This estimate uses normalized Fourier scaling on a *counting-measure* Euclidean input and output.

Restoring the prefactor from T2 and applying the matrix bound to \(w\) gives the ordinary \(\ell^2_X\) norm for each fixed unused endpoint \(Y\) at most
\[
 C^s N^{-(j-a+1)/2} N^{-a} N^{a/2}\|w\|_2
           = C^s N^{-(j+1)/2}\|w\|_2 .
\]
There are \(N^{2-a}\) choices of untested endpoints. Sum their squared norms and divide by \(N\) to get exactly (T1).

## T5. Interaction with the all-active site screen

One may impose both exclusions simultaneously, not just as separate replacements. At active interior dates exclude fixed small sets of size at most \(K_*\), and at the two terminals sets of size at most \(M_*\). Assume \(K_*\le\sqrt N\) and \(M_*\le N\). Use inclusion–exclusion over at most six active dates. In an intersection with at least one interior small-charge condition, choose a root outside the tested interior subset in each block if possible. First fix the \(d\) independent tested interior charges; when all members of a block are tested interior dates, check the last dependent condition on the root. Then \(d=\sum_B\min(|E_{\rm int}\cap B|,|B|-1)\ge1\). This costs at most \(K_*^d/N^d\), leaving fixed linear modulations and a rank \(j-d\) partition (stars on the remaining dates). A remaining singleton terminal of a star now has its original charge determined by the fixed charges and can be checked directly. Otherwise any terminal selector is translated by a known residue on the star root; the unrestricted terminal coordinates retain their original labels. Apply (T1), or the one-variable opposite-charge rule, to all still applicable terminal tests, dropping their gains only after this norm bound. With no remaining test, use TRACE-443 directly. The resulting bound is \(C^s N^{-j/2}(K_*/\sqrt N)^d\). In intersections with only terminal conditions the gain is at least \(\sqrt{M_*/N}\) as a smallness factor, including the opposite-pair exception. Thus the union kernel has bound
\[
        C^s N^{-j/2}\left(K_*/\sqrt N+\sqrt{M_*/N}\right).
\]

## T6. The actual long-clock bound

The fixed-matrix sampling estimate
\[
 \|\tau_N(BU^m)\|_w\le C\sqrt{N/\log N}\,\|B\|_\tau
\]
is applied **after** forming the selected kernel. Right multiplication by \(U^{-s}\) preserves the normalized Hilbert–Schmidt norm. Multiply by \(\max_{I_N} m=O(N)\), use \(j=3\) in T5 and sum \(O((1+r)^5)\) shapes. This gives (T0). With the specified centered cutoffs the two cardinalities are \(O(N^{1/2-\delta})\) and \(O(N^{1-\delta})\), respectively. Choosing \(c_\delta\log C<\delta/4\) absorbs all losses with a power to spare; also impose the small-span hypothesis of TRACE-735. The triangle inequality then permits the same replacement in its weighted amplitude formula.

This is not a vanishing bound for every set of size \(o(N)\) at a prescribed logarithmic span. It controls neither the signed all-high-charge sum nor the unmarked variance, and is not an unconditional additive replacement of squared energies. A [further deletion](physical_native_balanced_weyl_defect.md) is possible on every shape, including mirror patterns, with the site intervals just described.
