# All positive-time intensities are linearly independent and the first Heisenberg band has bounded-degree rigidity

Claim: **BGS-TRACE-383**.

This rigidity theorem is separate from the [field transcendence degree](frozen_transcendence_rank_transfer.md).
In fact \(\{1,F_1,F_2,\ldots\}\), \(F_m=|\operatorname{Tr}U^m|^2\),
is linearly independent over \(k\) for **each** odd \(7\nmid N\).
This does not require checking a single Frobenius prime. At \(t=-iv\)
replace \(F_m\) by its correct algebraic continuation
\(\operatorname{Tr}(U^m)\operatorname{Tr}(U^{-m})\); one must not
complex-conjugate an off-unit-circle trace. For \(a_1>\cdots>a_N\),
the coefficient of the leading term of \(\operatorname{Tr}(U^m)\)
is \(M_{11}^m\) and its slope is \(m a_1\). Direct expansion of
\(\operatorname{Tr}(U^{-m})\) gives leading coefficient
\(((M^{-1})_{NN})^m\) and slope \(-m a_N\).
Here \(M_{11}\ne0\) and \((M^{-1})_{NN}=b_{N-1}/b_N\ne0\)
in the ordered generator eigenbasis. Thus the leading slope of \(F_m\)
is \(m(a_1-a_N)>0\). Distinct positive \(m\)'s, and the constant, have
distinct slopes. The largest in any finite nontrivial linear combination
survives; the finite exponential polynomial transfers to actual time
by the [FM-008 Lindemann–Weierstrass transfer](frozen_algebraic_spectral_simplicity.md#4-fixed-algebraic-times-and-spectral-consequences). Consequently every nonzero algebraic-weighted finite sum of
actual form factors is **transcendental**, not exactly its algebraic Haar
expectation. This says nothing about being extremely close to the Haar
answer or about a prescribed mask with transcendental weights.

A stronger result already holds *inside the first positive Heisenberg
band of intensities*. Fix \(D\ge2\). For all sufficiently large physically
admissible \(N\), there is a set \(\mathcal S\subset (N,2N)\cap\mathbb Z\)
of at least \(c_D N^{1/D}\) times such that **no** nonzero algebraic-
coefficient polynomial of total degree at most \(D\) vanishes on
\((F_m)_{m\in\mathcal S}\). In particular one may select on the order
of \(\sqrt N\) times simultaneously free of all quadratic identities.
This is bounded-degree absence of exact identities, **not** unrestricted
algebraic independence of that many samples.

Here is an explicit construction. Take a power of two \(q\) maximal
subject to \(D q^D<N\). For the nonempty large-\(N\) range
\(q\ge \tfrac12(N/D)^{1/D}\) (including equality at the strict cutoff).
Using the classical [Bose–Chowla construction, *Theorems in the
additive theory of numbers*](https://repository.ias.ac.in/8578/), choose
a primitive \(\alpha\in\mathbb F_{q^D}\) and write
\(\alpha^{b_x}=\alpha+x\) for \(x\in\mathbb F_q\), with
\(0\le b_x<q^D-1\). The right side cannot vanish because
\(\alpha\) has degree \(D>1\) over \(\mathbb F_q\). The sums of
\(D\)-multisets of the \(b_x\) are distinct modulo \(q^D-1\):
an equality makes the two monic products \(\prod(X+x)\) agree at
\(\alpha\); their difference has degree \(<D\), hence is identically
zero. Pad shorter **equal-size** multisets with a fixed index to reach
\(D\). Put \(\delta_x=1+b_x\) and \(m_x=N+\delta_x\).
For a monomial of total degree \(h\le D\), its integer time-weight
\(\sum_x n_x m_x=hN+\sum_x n_x\delta_x\) lies in \([hN,(h+1)N)\).
Equal weights therefore force equal degree; the Bose–Chowla property
then forces identical multisets. All distinct monomials of total degree
at most \(D\) have distinct leading slopes
\((a_1-a_N)\sum_x n_x m_x\). The same imaginary-time and
Lindemann–Weierstrass argument proves the assertion. For \(D=1\) no
thinning is necessary: all positive times already work.

The separate finite-field replay
[replay_heisenberg_degree_separation.py](../../computations/verification/replay_heisenberg_degree_separation.py)
enumerates 13 small finite-field instances (\(D=2,\ldots,5\),
\(q=2,\ldots,16\)) and checks 2,125 distinct Heisenberg monomial weights.
It checks the combinatorics, not the transcendence theorem.
