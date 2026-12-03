# Periodic winding transfer with a retained quantum angle

This note isolates the relative periodic transfer and mixed
nonstationary integration used in the all-direction approach. The
consequent estimate below is explicit about its model-specific inputs.
In particular it does not evaluate the signed sum over the entire
winding group or change the status of the fixed-map pair law.

## A long relative cylinder comparison

Let \(\mu\) be the stationary Gibbs measure of a fixed mixing
one-step finite-type shift with a normalized Hölder transfer operator
\(\mathcal L\), \(\mathcal L1=1\), and a spectral gap. A word \(C\)
of length \(\ell\) has peeled density
\(F_C=\mathcal L^\ell{\bf1}_C\) of Hölder norm at most \(C_0\mu(C)\),
uniformly in \(\ell\). Indeed at each tail admitting the prescribed
prefix there is one summand. Summing the geometrically decreasing
variations of the log potential bounds relative distortion on each
first-symbol tail. The measure of each eligible first-symbol cylinder
has a fixed positive lower bound; on tails with different first
symbols their symbolic distance is bounded below. These facts give
the stated norm bound, including jumps between eligible and
ineligible tails. In particular after an \(R\)-step gap the peeled
density is \(\mu(C)(1+O(\rho^R))\) pointwise for some \(\rho<1\).
This yields relative mixing of any fixed number of cylinders separated
by gaps of at least \(R\), with constants independent of word lengths.

Suppose \(C\) occupies a consecutive interval of an \(m\)-cycle with
room to place a length-\(R\) anchor word \(P\) in the complement and
gaps at least \(R\) between \(P\) and \(C\) on both sides. The
unnormalized rooted periodic Gibbs weight of \(C\) is
\(\mu(C)(1+O(\rho^R))\). Rotate to place \(P\) first, and unroll to
a line with \(P\) specified at both times zero and \(m\). This ensures
the closing transition. For each contributing \(m\)-word the periodic
continuation and any such line continuation agree on \(m+R\) symbols.
Their \(m\)-step log weights differ by \(O(\rho^R)\). Thus the
periodic weight with anchor \(P\) equals the line weight for
\(P,C,P\), divided by \(\mu(P)\), with the same relative error.
Relative mixing gives \(\mu(P)^2\mu(C)(1+O(\rho^R))\) for that line
weight. Sum over \(P\). This comparison applies to complex test
values constant on \(C\): multiply the relative error by the
stationary integral of the *absolute* test values, not by the
largest value or the number of length-\(\ell\) cylinders.

## A two-variable estimate with a quantum angle

On a rectangle with fixed margins let \(f\) be supported away from
the boundary. Write \(C^{\alpha,\alpha}\) for the bounded separate
Hölder norms and, additionally, the mixed difference bound
\(|\Delta_a\Delta_b f|\le C|\Delta a|^\alpha|\Delta b|^\alpha\).
Assume \(\Phi_a,\Phi_b\) are bounded away from zero,
\(\Phi_a\) has bounded mixed norm and \(\Phi_b\) has bounded vertical
\(C^\alpha\) norm. All constants in these assumptions are local
uniform bounds. Then
\[
 \left|\int f(a,b)e(N\Phi(a,b))\,da\,db\right|
 \le C N^{-2\alpha}\|f\|_{C^{\alpha,\alpha}}.
\]
To prove it, mollify \(f/\Phi_a\) horizontally with a smooth
mass-one kernel of width \(1/N\). Under the integral replace \(f\)
by its remainder after multiplying the mollification by \(\Phi_a\),
minus \((2\pi iN)^{-1}\) times the horizontal derivative of that
mollification. Mixed differences control the first remainder in
vertical \(C^\alpha\) by \(CN^{-\alpha}\), and the zero integral of
the differentiated kernel controls the second by the same bound.
Applying the one-variable version vertically gains another
\(N^{-\alpha}\). The fixed margin prevents boundary terms.

If a retained real angle \(V\) has vertical Hölder oscillation of
order \(h=1/(2\pi N)\), more precisely
\(\|e^{iV}-e^{iV(a_0,b_0)}\|_{L^\infty_a C^\sigma_b}\le Ch\),
the same integral with \(e^{iV}\) is
\(O(N^{-2\alpha}+hN^{-\sigma})\|f\|_{C^{\alpha,\alpha}}\)
for \(0<\sigma\le\alpha\). Apply the two-variable bound to the
constant angle and the vertical one-variable bound to the difference.
This uses the actual angle; it does not discard the physical
phase correction.

## Conditional all-direction bound and its time range

In an application to the [exact marked sectors](physical_dense_winding_mass_and_sign_20261202.md),
suppose the following inputs hold uniformly:
1. The real sector corrections are \(f_h=p_h-p_0=O(h^2)\) in
   supremum and \(h^{-2}f_h\) has polynomially bounded Hölder norm.
   The leading periodic mass has the fixed Gibbs coding and
   exponentially small boundary-weight error.
2. On a winding word with a free interval of \(g\) steps, the
   finite-to-bilateral sector comparison and the variation of the
   complete complex packet on its covered cylinder have relative
   absolute errors at most \(C(N+1)[m e^{-cm}+e^{-c g}]\), with
   \(g\)-proportional collars. The continuous packet has positive
   mass \(O(1)\). The endpoint rectangles satisfy the mixed bounds
   above, measured relative to their positive masses, with
   \(\alpha>1/2\) and an actual angle with some \(\sigma>0\).
   The [guard-free transfer](physical_guard_free_compact_packet_20261202.md)
   contains the relative comparison for bounded scalar digits;
   the endpoint hypotheses here also matter for general vector digits.
3. For histories with no \(B\log N\) free interval the absolute
   packet is bounded by \(Ce^{-c_\tau m/\log N}\), with
   \(c_\tau>0\) at the fixed coupling. This follows from a squared
   displacement-energy Hellinger bound when established with
   the two nonzero coordinate biases; it is not uniform at \(\tau=0\).

The real correction on the whole word can be replaced by its
constant scalar with absolute error \(O(h^2\sqrt{m\log N})\) for
\(D(\log N)^2\le m\le N^2\). Approximate \(h^{-2}f_h\) by an
\(R=B'\log N\) local cylinder function to error \(O(N^{-4})\).
For the \(O(\log N)\) short cyclic lags use the supremum covariance
bound. At all other lags compare the joint cylinder to the stationary
measurement by using the shorter arc between the two observable
blocks, leaving a long anchor gap, and then apply stationary mixing.
Thus the variance about the stationary mean of \(S_m f_h\) is
\(O(m h^4\log N)\). For the pair weight, apply Cauchy--Schwarz to
\(\sqrt{w_0(x)w_0(x+d)}\) times each centered marginal separately,
using bounded total \(w_0\) mass. The exponential is uniformly
Lipschitz on the range in question because \(mh^2=O(1)\).

Combine this replacement, the relative cylinder estimate with a
large enough logarithmic collar, and the retained-angle bound.
For \(0<\eta<\min(2\alpha-1,\sigma,1/2)\), the resulting
per-direction bound is \(O(N^{-1-\eta})\) throughout
\(D(\log N)^2\le m\le N^{2-2\eta}/\log N\), after increasing
\(B,D\). The upper endpoint follows directly from the real weight
error, and the no-blank case uses input 3. This is conditional on
the stated uniform endpoint and sector inputs, not justified by
finite arithmetic tests alone. Even if all inputs hold, the
per-direction bound does not sum over exponentially many directions.
