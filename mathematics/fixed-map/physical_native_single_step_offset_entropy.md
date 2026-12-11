# A uniform one-step offset gap, coherent-word entropy floor, and measured-register predictability

**BGS-TRACE-483 (scoped).**

For the unmodified odd-dimensional native \(U_N\) at the literal \(\tau=10^{-80}\), let \(T_N=\operatorname{Ad}(U_N)\) and measure coordinate offset using projections \(P_c\) onto \(|j\rangle\langle j+c|\). The normalized identity \(u=I/\sqrt N\) is the exactly deterministic invariant line. Tildes below denote the restrictions to the common reducing subspace \(u^\perp\). There are \(0<\kappa<1\) and \(N_0\) such that
\[
  \sup_{c,c'\bmod N}\|\widetilde P_{c'}T_N\widetilde P_c\|\le\kappa
                    \qquad(N\ge N_0,\ N\ \mathrm{odd}).                       \tag{1}
\]
This is a **one-step** result for every input and output offset, including different, large, or changing offsets. It is not the previously available uniform finite-power contraction for a *single frozen* nonzero offset. The onset and gap are not numerically evaluated at the literal coupling.

## Why an exactly transmitted single-harmonic input is impossible

For fixed centered integer offsets \(c,c'\), the native one-step block, extended by zero under the ordinary step-function isometries, converges in operator norm to \(K^\tau_{c'c}=i_{c'}^*C_G i_c\) with \(i_cf(x,p)=f(x)e(cp)\); see [the two-offset proof](physical_native_bounded_integer_force_escape.md). The limit is a compact integral operator on the circle. From its equal-branch kernel there, on the fundamental coordinate square,
\[
 (K^\tau_{c'c} f)(x)=
   \int_0^1\sum_{j=0}^3 w_j(x,y)\,
     e\big(-c'\partial_x S_j(x,y)-c\partial_y S_j(x,y)\big)\, f(y)\,dy .       \tag{2}
\]
Here \(e(t)=\exp(2\pi i t)\), \(w_j=|a_{j,0}|^2/4\) is strictly positive on each chart and continuous there by [the exact four-branch transport](four_branch_parametrix.md): the leading scalar transport from initial amplitude 1 never vanishes. The variables \(x,y\) are the output/input matrix coordinates; the two shifts in the conjugated factor are respectively \(c'/N,c/N\). Thus the sign and the placement of these two integer coefficients in (2) follow by Taylor expansion of the unwrapped branch phase. The case \(c=c'=0\) has only the weights. This positive operator is bistochastic, since it is the compression of the area-preserving Koopman operator between copies of the zero momentum harmonic and both the Koopman operator and its adjoint fix the constant. Consequently \(w_j(x,y)\,dx\,dy\) on the disjoint union of the four charts, summed over \(j\), is a probability measure with both marginals Lebesgue. Seams have zero measure.

Assume that a fixed block has norm one. By compactness, take unit \(f,h\in L^2\) realizing \(\langle h,K^\tau_{c'c}f\rangle=1\) (on the trace-zero fibers if appropriate). Cauchy–Schwarz on the above probability space, with the two factors \(h(x)\) and \(e(-c'S_{j,x}-c S_{j,y})f(y)\), is then an equality between unit vectors. In particular
\[
  h(x)=e(-c'S_{j,x}-c S_{j,y})f(y)
\]
for almost every \((x,y)\) on **every** branch, since its weights are positive. Thus \(|h(x)|=|f(y)|\) almost everywhere on the square, so each modulus is the constant 1. Each of the four continuous phases as an \(S^1\)-valued function would therefore have to factor into an \(x\)-only and a \(y\)-only factor. In particular its four-corner multiplicative cross ratio is 1 almost everywhere and hence everywhere on the open chart by continuity. For a real analytic lift of the phase, shrinking a rectangle shows its mixed derivative vanishes: the additive four-corner difference is integer-valued, equals zero on collapsed rectangles, and is continuous.

This last consequence is false whenever \((c',c)\ne(0,0)\). In fact \(S_j=S_j^0+R_j\) with \(S^0_{j,xy}=1/4\) constant, and \(R_{j,xy}\) is four-periodic in each coordinate. On the full lifted plane [the physical certificate, §A2](all_coordinate_translation.md#a2-exact-reductions-and-the-nonzero-actual-phase-certificate) gives nonzero exact Fourier coefficients of \(R_{j,xy}\) at
\[
   \nu_0=(-3/4,1/4),\qquad \nu_1=(1/4,1/4);
\]
their moduli are at least \(\pi|\tau|/6400\). Each is just multiplied by its branch translation phase. At least one of \((c',c)\cdot\nu_j\) is nonzero. Therefore \((c'\partial_x+c\partial_y)S_{j,xy}\) is not identically zero; analytic continuation from any open chart to the connected lifted plane prohibits it from vanishing on that chart. This contradiction proves strict classical one-step contraction. In the case \(c=c'=0\), the same Cauchy–Schwarz equality instead directly forces \(f(y)=h(x)\) constant; thus the trace-zero zero-offset compression is strictly contractive as well. If just one of \(c,c'\) is zero, the argument above already rules out norm one on the full corresponding harmonic fibers.

For all large \(N\), pairs with \(\max(|c|_N,|c'|_N)>R\) have quantum block norm at most \(1/2\) by the [uniform shifted bound](physical_sparse_displacement_clock_words.md) with a fixed sufficiently large \(R\). For the finite set of remaining integer pairs, use the strictly smaller than one maximum of their classical compressed norms and the finite-family operator-norm convergence of (2). The offset-zero constant is exactly carried to the constant by the step isometry, so the trace-zero restrictions converge in the same norm. This proves (1); neither pairwise strictness in a growing list without a large-offset bound, nor matrix-element convergence alone, would do so.

## The unmeasured coherent trace

For a fixed full displacement sequence \(d=-c\), the coherent native subtotal minus \(\mathbf1_{d\equiv0}\) is the exact cyclic trace of these \(m\) blocks. For \(m\ge2\) place the first and last blocks in Schatten class two: the native entry bound \(|U_{xy}|\le C_0/\sqrt N\) gives \(\|\widetilde B_N(c',c)\|_{\rm HS}\le C_0^2\) uniformly. Hence
\[
       \sup_{d\in(\mathbb Z/N)^m}|Z(d)-\mathbf1_{d\equiv0}|
                        \le C_0^4\kappa^{m-2}.                                         \tag{3}
\]
Thus any set of at most \(\exp(hm)\) displacement words, with fixed \(h<-\log\kappa\), has exponentially small centered total variation at **every growing clock**, without a dimension prefactor. Distinguish a word from a tube around it containing many words. For prescribed force sequences \(r\), each has at most \(N^2\) displacement preimages (the first two displacements and the exact recurrence determine the rest). The same small-entropy force conclusion with the factor \(N^2\) absorbed holds, for example, on any compact positive Heisenberg band, or whenever \(\log N=o(m)\). Eq. (3) concerns the native sum after all common labels within a word have been coherently added; multiplying individual paths by arbitrary masks can break it. Nor does an entropy lower requirement on contributing families bound the sum over their exponentially many members.

## Operational corollary (different, repeatedly measured experiment)

Consider \(U_N\otimes\overline{U_N}\) on the two-copy Hilbert space, identified with Hilbert–Schmidt matrices. Starting in \(u^\perp\), observe the offset projectively and then repeat alternating one evolution and one offset measurement. For any record with \(m\) observed transitions after the initial offset, the Kraus operator \(K_w=P_{c_m}T_NP_{c_{m-1}}\cdots T_NP_{c_0}\) on \(u^\perp\) has norm at most \(\kappa^m\). Conditional on a past record with known last offset, even the most likely **next** result has probability at most \(\kappa^2\) for any compatible state. This is a fixed positive min-entropy per transition, not independent or identically distributed symbols.

Even pre-existing entanglement with an external reference does not improve the guess bound for the whole record: for any reference guessing POVM \(\{F_w\}\) and joint initial state, \(K_w^*K_w\le\kappa^{2m}I\) on the trace-zero system implies \(\sum_w K_w^*K_w\otimes F_w\le\kappa^{2m}I\). Hence the guessing probability is at most \(\kappa^{2m}\), with no reference dimension factor. No one is given the postmeasurement system or the measurement outcomes themselves. If the initial weight on the identity line is \(t\), the line decouples exactly in every effect and only the all-zero record occurs there. The bound becomes \(t+(1-t)\kappa^{2m}\). In particular \(t\le1/N\) for product inputs, by the maximally entangled overlap of \(u\); if the product is formed from two orthogonal single-system vectors in the conjugate-copy convention then \(t=0\). At zero kick, in contrast, metaplectic propagation sends each Weyl basis vector to a single Weyl vector and hence gives deterministic records also on the orthogonal complement. No random phase is inserted into the original map. This repeated-measurement statement is not a measurement of eigenphase statistics and does not identify a Sine-kernel or CUE limit.

[Finite interface replay](../../computations/verification/replay_native_causal_pressure.py): checks the two noncollinear native linear Fourier inputs, winding arithmetic, deterministic bare label propagation, and some bounded recurrence fibers. This does not constitute a machine proof of the branch analytic inequality or semiclassical norm convergence.
