# Canonical exterior transfer through enlarged sparse protected cubes

Registered scope: **BGS-TRACE-974**.

Keep the native map, zero boundary character, odd levels \(N=41^n\),
\(\tau=10^{-80}\), and the original squared-tent Heisenberg band.
This note chooses a **new** family of refined cubes. It does not
enlarge the family defined using the shrinking phase tolerance of
TRACE-921, and it does not identify a projected Gaussian mask with
a projected orbit mask.

Fix \(a>1\), let \(\rho=(\log N)^{-a}\) be the widened *tracking*
radius, and let \(t_x^{(\rho)}\) be the grouped frame coefficient
at actual periodic shadow \(x\). Use the direct wide packet and
compatible-fibre trace comparison:
\[
\|t^{(\rho)}-\beta\|_2+
\sup_\chi|\widehat t^{(\rho)}(\chi)-\widehat\beta(\chi)|
       \le C\exp[-cN/(\log N)^{2a}].
\tag{1}
\]
Here \(\beta\) denotes the original W6 coefficients. The other
radii below concern different tests, not replacements for \(\rho\).

## Constant-tolerance selection under squared mass

Retain the protected type census, exact pairing, separation and grid
construction of [TRACE-920](physical_native_typical_symbolic_geometry.md).
For the conditional phase test of [TRACE-921](physical_native_typical_symbolic_phase.md)
use a sufficiently small **fixed** angular tolerance near \(-1\),
not a box of width \(N^{-a_0}\). The terminal stable branch alternatives
give uniform positive conditional mass and stable separation
\(\gtrsim B_{\rm lip}^{-K}\). After the fixed past branch is chosen,
terminal unstable variation has length \(\gtrsim B_{\rm lip}^{-K}\).
Along it the derivative of the true isolated seam phase has fixed sign
and magnitude comparable to the separated stable displacement, since the
derivative of the pulled-back entrance term is smaller by the protected
arc contraction. The phase level \(N\) therefore crosses
\(\gtrsim N B_{\rm lip}^{-2K}\to\infty\) periods. The fixed tolerance
has relative area bounded below uniformly in the protected type.
This is the conditional phase argument at fixed tolerance, not a
claim of globally uniform phase.

Use area Gibbs directly for the squared W6 law
\(\exp(-S_m\phi)\), with the pointwise squared-weight comparison of
TRACE-614; in particular no polynomial loss from comparing the
absolute-value Gibbs law with area is used. Buffered enriched records
transfer the conditional constant success fraction to the actual rooted
periodic law. The local interaction comparison makes the weaker
singleton success tolerance invariant under the other selected flips,
and inversion of the active flip keeps it near \(-1\). The fixed
grid guard loses \(o(N/\log N)\) sites on all but \(o(1)\) squared
mass, uniformly in the prescribed Heisenberg band. Thus at least a
fixed fraction of \(N/\log N\) sites are simultaneously available.
Only a positive-probability count under the squared law enters this
selection.

Choose fixed \(B>\max(2a,2)\), freeze all but
\(k=\lfloor N/(\log N)^B\rfloor\) available sites per class, and
keep the resulting disjoint refined cubes. This refinement preserves
the protected code and mark invariances; it counts each rooted point
once. The anchored polymer inequality of
[TRACE-917](physical_native_dense_polymer.md) and
[TRACE-966](physical_native_same_cube_local_compensation.md)
applies with its fixed small margin, since the true singleton
multipliers are within \(1/8\) of \(-1\) and the exponentially
decaying interaction factors are unchanged when divided by the
actual frozen base. In particular
\[
\left|\sum_{x\in C}\beta_x\right|\le 4^{-k}|\beta_{b_C}|.
\tag{2}
\]
The fully supported error is relative to the frozen base with
logarithmic prefactor cost \(O(e^{-cm}24^k)=o(1)\), since \(k=o(m)\).
The local terms retain the original decay
\(CN e^{-cu L_0}\), support \(O(u+1)\), and the chosen
slot spacing \(L_0\asymp\log N\) with arbitrarily large fixed
constant. Hence the relative factor is uniform for this family.
Distinct bases and the bounded squared W6 mass then give
\(Q_m=\sum_C|\sum_{x\in C}\beta_x|^2=O(16^{-k})\) per clock.

## Removal of touched self-carry cubes and all-relative-origin tails

For a fixed \(a_*>0\) with \(2a_*<B\), take auxiliary
noncentrality threshold \(r_*=(\log N)^{-a_*}\) for the *unchanged*
natural Gaussian \(W\). The start of each protected donor slot
has its original spacing and the gap in the natural mark remains
\(O(\log N)\).

At zero relative rotation, a distinct pair in the same cube differs
at some protected bit. The two donor occurrences of this bit have
a fixed-distance mismatch by expansivity; otherwise the isolated
switched arcs would be the same arc. The exact shadow agrees with
its designated donor up to the protected error, uniformly over
the other bits. The two mismatch dates are farther apart than the
missing gap, so every translated observed run witnesses a mismatch.

At nonzero relative rotation, centrality on any observed run would
create a sparse near self-track at that nonzero lag for each
endpoint, except in the omitted gap and the modified slots and
their guards. The inverse-conjugacy lift used in
[TRACE-967](physical_native_gaussian_rotation_saturation.md)
turns this into the exact linear defect recurrence
\[
w_{t+1}=Lw_t+n_t,\qquad
w_0=-(L^m-I)^{-1}\sum_{t=0}^{m-1} L^{m-1-t}n_t .
\]
Here \(n_t\) is from a fixed finite integer alphabet and is
supported on \(O(k\log N+\log N)\) dates. The threshold
\(r_*\to0\) makes the integer defect zero at the other dates.
For lag \(j\not\equiv0\pmod m\), each fixed defect word permits at
most \(|\operatorname{Fix} L^{\gcd(j,m)}|\le C\lambda^{m/2}\)
initial roots: differences satisfy both period constraints.
Summing choices of support/letter/lag costs
\(\exp[O(k\log^2N+\log^2N)]=\exp(o(N))\).
The same rootwise squared weight bound \(C5^{-m}\) as in TRACE-967
therefore gives an \(e^{-cm}\) squared exceptional mass.
Discarding whole touched cubes costs at most a single factor
\(2^k e^{o(k)}\) (uniform relative square-weight comparison inside a
cube), leaving exponentially small mass. Removing the imprimitive
roots with their touched cubes uses the same smaller-period count
and the same inflation factor. Thus the retained cubes have total
selected squared mass \(\mu_m=1-o(1)\), uniformly per clock. In a
retained cube two rooted representatives of the same primitive
orbit would yield centrality at one relative rotation on every
observed date, so each orbit has at most one rooted representative
in that cube (no cross-cube uniqueness is needed).

For both orientations and every translation of the observed run,
the preceding noncentrality bounds the unchanged Gaussian single
origin by \(C\exp(-cNr_*^2)\) at distinct members of a cube.
Summing origins gives \(Cm\exp(-cNr_*^2)\). Its total absolute error
over cube off-diagonals and all saturated rotations is bounded by
\(Cm^2\exp(-cNr_*^2)2^k\sum_x|\beta_x|^2=o(1)\).
The strict condition \(B>2a_*\) ensures this even for the new cube
size; the old \(N^{-.3}\) mismatch scale is not used.

## Signed exterior and transfer

Let \(B_{\rm cube}\) mean only unrotated same-cube membership for
this new family. Its signed sum is \(Q_m\), while that of
\(W B_{\rm cube}\) is \(\mu_m+o(1)\) (diagonal exact, off-diagonal
estimated above). The root rotation mask \(G\) agrees with
\(B_{\rm cube}\) only on its rooted diagonal. In the canonical band,
\[
\mathcal V_{(1-W)(1-B_{\rm cube})}
    =\mathcal V_{(1-G)(1-B_{\rm cube})}+o(1)
    =V_N-4+o(1).
\tag{3}
\]
Here the known canonical \(+4\) for \(W\) and \(G\) comes from their
respective established unprojected calculations, not a termwise
equality of the two weights. Saturating the refined cubes by actual
rotations as in TRACE-967 is injective within each directed
description before symmetrization; it gives the separate signed
\(M(1-W)=-4+o(1)\) value on the band. It is not added to the
invariant linear complement.

The rooted mask \(B_{\rm cube}\) has matrix norm at most \(2^k\).
The masks \(W,WB_{\rm cube},G,GB_{\rm cube}\) have polynomial
operator norms by the root counting bounds (and the orbit-block
norm for \(G\)); the all-ones term is read at the zero character.
Both squared coefficient norms are bounded. Inequality (1) with
\(B>2a\) therefore transfers every term in (3) to the widened
grouped physical frame, with error shrinking faster than any
inverse power. In particular this removes the obstruction to
using the dense cube mask when only the old polynomial error was
available. It does not extend that old polynomial comparison,
or compare the **projected** forms after arbitrary Haar insertion.

The literal exterior target is still \(-4/3\). Comparing the
entire signed exterior scalar with the separately evaluated
widened linear invariant insertion only rewrites the remaining
noninvariant scalar as \(V_N-8/3+o(1)\); the comparison is not
an identification of sectors or a sign estimate.
