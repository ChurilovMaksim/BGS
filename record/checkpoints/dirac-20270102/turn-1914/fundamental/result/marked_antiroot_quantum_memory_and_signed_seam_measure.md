# Sparse coherent intervention cannot restore the literal opposite return: a logarithmic information price

**Input and scope.** Use the actual setting and the quantitative arithmetic-dynamical
proof in `native_quantitative_antiroot_correlation_dimension.md`, SHA256
b4608444deab9561706c31d2f4e9d1d0296471083768b85fa216932a3d62807c.
Consider one memory space of dimension \(d\), with normalized trace on
physical space times memory. Insert arbitrary predetermined contractions
\(K_{j,\alpha}\) on physical fibre \(E_\alpha\) times this same memory
at a subset of the \(2h\) chronological dates, before their physical
unitary steps; otherwise propagate by the genuine unitary times identity.
They may vary with the date, dimension, etc., must respect the physical
integer deck (tensor identity on memory), and at the corresponding
date may depend on the arriving base \(\alpha\) with modulus at most
\(C N^P |u|\) in op norm under the local real-lift identification by
\(T_u\otimes I\), for fixed \(C,P\). No outcome-dependent postselection
or renormalization is made. Let \(F^K_{2h,p}\) be this contraction including
the original closing deck. For fixed \(0<a\le h/N\le b\), fixed \(P\),
there are \(c_0,\epsilon,\delta>0\) so that if
\[
  \#\{\text{probe dates}\}\le c_0 h/\log^2(2N),\qquad d\le N^\epsilon ,
\]
then
\[
        \mathbb E_{p\in\Gamma_h}|\operatorname{tr}_{Nd} F^K_{2h,p}|^2
                                    \le C' N^{-\delta}.                  \tag{M1}
\]
No dependence on how the interventions couple the physical space and
memory, except contractivity, the common memory dimension and the given
base regularity. Only an observable trace of a modified process if the
marks are nonidentity. Also obtain the direct signed seam estimate (M5)
for the *unmodified* physical return. This is not a measurement of, or
bound on, every entry or the operator norm of the unmodified monodromy.

**One free protected segment suffices.** Fold the probe dates modulo \(h\).
By the count or directly by assumption there is a cyclic free gap
of length \(C_1\log^2(2N)\). Indeed the largest cyclic gap of \(q\)
points is at least \(h/q-1\) unmarked sites if \(q>0\), and the all-free
case is immediate. Choose the distinguished centre and a consecutive
run of \(r_0=\lceil C_0\log(2N)\rceil\) broad centres inside its middle,
with the widths \(K\log N\) of TRACE2773 (enlarge the free segment
constant accordingly). Both copies of this run have order-\(K\log N\)
margin from ALL physical marks. One can first tile the half-circle by
blocks of lengths between \(K\log N\) and \(2K\log N+O(1)\) and choose
consecutive centres in the free gap. Put all other labels zero. Then
each label translation preserves the anti-root sum even with these
date-dependent insertions since it reindexes the *entire* integrand.

For clarity about completely positive versus projective comparisons:
on each nonzero pulse block no mark is inserted on either copy. Apply
the unconditional block comparison (B1),(B2) in
`mathematics/fixed-map/unconditional_paired_physical_pulse_to_swap.md`,
including its real lift endpoint transports. It holds on the FULL
physical matrix tensor (tensor of ordinary adjoints) by the unitary
comparisons there. Applying both sides to matrices tensored with a
normalized identity in the other fibre bounds the difference of the
individual adjoint maps on each arm by the same error. For two unitary
maps between the identified fibres, op distance of their adjoint actions
on HS space bounds op distance of the unitaries up to a single scalar:
diagonalize their relative unitary, compare each eigenvalue with the
first on the matrix unit between the two eigenvectors. Summing these
projective errors over unmarked blocks still gives arbitrary inverse
powers by choosing the fixed buffer constant large. On all intervening
dates outside these nonzero blocks use *single-step* comparisons, not
an approximation through a mark in the middle of a nonzero pulse.
Every tail displacement there has a common small real lift of norm
\(O(N^p\lambda^{-K\log_\lambda(2N)/2+O(1)})\) for a fixed \(p\)
bounding the polynomial radius (the separated-centre tail is geometric).
In zero blocks the ordinary local recurrence holds for these tiny lifts,
including the appropriate endpoints. The physical single-step projective
norm loss is bounded by the step comparison in TRACE2773 §A, and the loss
for each prescribed contraction is at most the assumed regularity modulus.
All real transports telescope, with the original integer closing deck;
the scalar phases on individual steps multiply to an irrelevant phase
of the final physical-memory trace. Tensor with identity does not
increase the op norm. There are \(O(h)\) steps, each initial or intermediate
factor contractive; thus a sufficiently large fixed \(K=K(P,a,b)\) makes
the total error \(O(N^{-10})\), without a factor exponential in the
number of marks or dependent on \(d\). Equivalently retain any global
reference cut outside the free segment; cyclicity then rotates the
completed tensor product inside its trace, not its base labels.

With all frozen bare backgrounds absorbed, the two arms between the
opposite seam occurrences have the form \(U_y=L_1(Z_y\otimes I_d)R_1\),
\(V_y=L_2(Z'_y\otimes I_d)R_2\), with deterministic **contractions**
\(L_i,R_i\) on their respective product spaces. The run of broad pulses
is contiguous and mark-free on both arms; each \(Z_y,Z'_y\) is therefore
a true physical product with the one-arm traceless channel contraction
\(\rho^{r_0}\) of TRACE2774 §1. The reflected signs of the broad labels
preserve their square law. No independence of \(Z_y,Z'_y\) is used.
The fixed seam sees \(A_k\otimes I_d,C_{-k}\otimes I_d\) as before.

**A single suppressed arm with memory.** For a contraction \(U_y\) define
\(\Lambda_{U_y}(x,w)=\operatorname{tr}_{Nd}[(E_x\otimes I_d)U_y
(E'_w\otimes I_d)U_y^*]\). Both marginals are bounded by the uniform
mesh probabilities, not multiplied by \(d\). Transpose the two sides
for \(V_y^*\) so that its table uses the same order \((x,w)\).
For either table the mean over \(y\) differs in absolute entry sum by
at most \(N\rho^{r_0}\) from
\[
 m(x,w)=\operatorname{tr}_d(S_x T_w),\qquad
 S_x=\operatorname{tr}_{\rm phys}(L^*(E_x\otimes I)L),\quad
 T_w=\operatorname{tr}_{\rm phys}(R(E'_w\otimes I)R^*) .                 \tag{M2}
\]
Partial traces here are **normalized** over the indicated physical
space. In fact the physical twirl on matrices tensored with identity
as a superoperator on memory matrices contracts the orthogonal
complement of \(I_{\rm phys}\otimes M_d\) with the SAME HS norm
\(\rho^{r_0}\), by orthogonal expansion in a memory matrix basis.
Its scalar projection retains exactly (M2). Conjugating the two
positive coherent effects by contractions costs no normalized HS norm:
the entry error is at most \(N^{-3}\rho^{r_0}\) as before. Positivity
gives \(\operatorname{tr}_d S_x,\operatorname{tr}_d T_w\le N^{-2}\)
and \(\|T_w\|\le d N^{-2}\). Thus
\[
                0\le m(x,w)\le d\,N^{-4}.                               \tag{M3}
\]
This dimension cost is paid **once per arm**, not per intervention.

**Direct signed symbol with both physical arms.** Under the same
two coherent POVMs define the complex table
\[
      \Sigma_y(x,w)=\operatorname{tr}_{Nd}[(E_x\otimes I)U_y
                                    (E'_w\otimes I)V_y].
\]
By Hilbert–Schmidt Cauchy on \((E_x^{1/2}\otimes I)U_y(E_w'^{1/2}\otimes I)\)
and the analogous matrix from \(V_y^*\), its absolute entry is at most
the geometric mean of the two positive table entries. Its total
absolute mass is at most one. For each Borel difference set \(A\), put
\(S_y(A)=\sum_{s(x)-s(w)\in A}|\Sigma_y(x,w)|\) (positive pushforward
of absolute masses), \(\eta_{1,y},\eta_{2,y}\) for the corresponding
positive table pushforwards, so that
\[
                S_y(A)\le\sqrt{\eta_{1,y}(A)\eta_{2,y}(A)} .            \tag{M4}
\]
For all good centres of Theorem 1 §1, uniformly in \(y\), (3) and (M4)
give \(S_y(B(t,r))\le C e^{-cT}\); for bad centres,
\(\mathbb E S_y(\{D_T<d_0/2\})\le Cd e^{-cT}+N\rho^{r_0}\) by (2),
(M2)–(M4), cell spreading, and Cauchy also over \(y\). The true coherent
approximation to each *individual* seam insertion in (4), tensor identity,
costs \(O(N^{-\gamma})\) in the normalized traces against contractions
uniformly in \(y,k,d\), leaving the Fourier transform of \(\Sigma_y\)
at \((k,-k)\) up to its common scalar. Averaging its squared modulus
directly over \(k\in Q_M\) now uses the **unsquared** normalized Dirichlet
kernel, possibly signed: its absolute modulus is at most one on the
near ball and \(C/(Mr)\) on the far set. Use (M4), its good-centre
bound inside the near ball, and charge bad centres in expectation.
This proves the finite estimate
\[
 \mathbb E_{p}|\operatorname{tr}_{Nd}F^K_{2h,p}|^2
 \le C[N^{-\gamma}+(Mr)^{-1}+(d+1)e^{-cT}+N\rho^{r_0}+N^{-10}].      \tag{M5}
\]
Alternatively sample the distinguished label with the difference of
two independent uniform \(Q_M\) labels (still an exact root translation,
with polynomial label radius), making the last kernel the squared
Dirichlet kernel and its far bound \(C/(Mr)^2\). The *two* occurrences
still share that single label and its opposite. With the choices in
Theorem 1 §3 and \(\epsilon<c/(64\log\lambda)\), this proves (M1).
There is no outer Gram square root in (M5). With identity marks and
\(d=1\) it sharpens the proof rate of the unmodified (1).

**Information interpretation.** Fix the baseline first. For the subprobability
\(m\) of (M2) relative to \(q(x,w)=N^{-4}\), let
\(I(m)=\sum m\log(m/q)-\sum m+1\ge0\), with \(0\log0=0\).
Its mass is at most one and (M3) implies \(I(m)\le\log d+1\).
For any event \(B\) and \(a>0\), the elementary variational
inequality for \(u\log u-u+1\) yields
\(a m(B)\le I(m)+(e^a-1)q(B)\); apply it pointwise and sum.
The bad event has \(q(B)\le C e^{-cT}\), so the bad mass term for
each arm in (M5) can instead be bounded by \(C(1+I(m))/T+N\rho^{r_0}\).
M4 holds with the *minimum of the two separate methods*
for each arm. Thus any definite nonvanishing coherent echo along a
sequence requires an average \(\Omega(\log N)\) generalized relative
entropy in **each** twirled memory table (averaged over the actual
baseline; square by Cauchy if only one arm's entropy is bounded).
This is an information price for a specified response, not an assertion
that memory of that size suffices on the actual map.

Dimension cannot universally be removed from (M3): in a comparison
with orthogonal measurement of a basis, equal physical and memory
dimension \(N\), and both outside contractions the swap, the twirled
table of (M2) is concentrated on identical basis indices, not
the independent product. An exact unitary one-design inside the
two swaps can be moved entirely to memory. If on this illustrative
comparison the two auxiliary arms are exact inverses and the two
physical seam observables are diagonal conjugates, the normalized
full trace can even be one at every label. These are countercontrols
on the general algebraic mechanism, NOT identified actual tapes
or a demonstration of restoration on the native map.
