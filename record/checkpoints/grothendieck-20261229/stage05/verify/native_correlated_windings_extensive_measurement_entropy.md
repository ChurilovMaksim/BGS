# Extensive postmeasurement entropy for arbitrarily correlated true windings, including one common winding

**Native theorem.** At the $N=41^n$ levels with fixed physical coupling
$10^{-80}$, take any number $t=t(N)\ge1$ of physical copies. On copy a
choose an arbitrary orthonormal input basis of its physical fibre and draw
its input symbol $I_a$ independently uniformly from $\{1,\ldots,N\}$.
A random vector $L=(l_1,\ldots,l_t)$, independent of the input symbols,
has as each marginal a genuine all-base translated broad winding square
of the native ragged theorem (SHA256
`be02e65ee9952ae0f8c3d3fc01c7461e7d0fef53c70b708e4466bb8878ce841d`).
The vector may have **any joint correlation whatsoever**, including the exact
same physical winding $l_1=\cdots=l_t$. The bases, twists, and boxes
can be different at different sites. Send the product of the genuinely
propagated states $W_{l_a}(\theta_a)|I_a\rangle$. Before learning L the
receiver uses any joint POVM, including arbitrarily entangled effects, obtaining
classical outcome J. Then reveal the entire L. In natural logarithms,
$$H(I_1,\ldots,I_t\mid J,L)\ \ge\ c\,t(\log N)^{-P}.\tag{1}$$
There is **no maximum tensor degree or size of the detector alphabet**, and
no independence assumption on the t windings. The independent random input
symbols form the tracial product ensemble; entangled *input* messages are
not covered. The same result is exact for every N with $c(\log N)^{-P}$
replaced by the explicit finite pair-overlap expression below. This is a
collective measurement theorem, not an operator gap on all tensor powers.

**Finite information-exclusion mechanism and attribution.** For any two
orthonormal bases X,Z and a density $\sigma$, in nats one has
$$H_X(\sigma)+H_Z(\sigma)\ \ge\ S(\sigma)+
 \sum_z \langle z,\sigma z\rangle\log[1/\max_x|\langle x,z\rangle|^2].
 \tag{2}$$
This is *not* a new uncertainty principle: it is the no-side-system,
one-order specialization of P. J. Coles and M. Piani,
*Improved entropic uncertainty relations and information exclusion
relations*, Phys. Rev. A **89**, 022112 (2014),
[DOI 10.1103/PhysRevA.89.022112](https://doi.org/10.1103/PhysRevA.89.022112),
[arXiv:1307.4265](https://arxiv.org/abs/1307.4265), Theorem 2,
equations (8),(9a,b), exchanging X,Z and multiplying their base-2
inequalities by $\log 2$. For the exact direction of (2), pinching in X
gives $D(\sigma\Vert\Delta_X\sigma)=H_X(\sigma)-S(\sigma)$.
Relative entropy data processing under Z measurement then bounds this
from below by the classical divergence of $p_Z$ relative to
$q_z=\sum_x |\langle x,z\rangle|^2 p_X(x)$. Since $q_z\le\max_x
|\langle x,z\rangle|^2$, expanding the divergence gives (2). The pinched
state's support contains that of $\sigma$; zero-probability terms are
omitted or obtained by continuity. The finite external theorem is a
dependency and no Lean proof of quantum data processing is asserted.

Let $D=N^t$ now denote Hilbert-space dimension, $F_j$ the joint effect,
$s_j=\operatorname{Tr}F_j/D$, and $\sigma_j=F_j/\operatorname{Tr}F_j$ for
nonzero effects. The conditional law of J given L is always $s_j$ because
the uniform input spans a full product basis $X(L)$, hence $J$ and $L$
are independent. Given $(j,L)$, the posterior probabilities of all input
strings are **exactly the diagonal of $\sigma_j$ in $X(L)$**. Thus the
required conditional entropy is $\mathbb E_L\sum_j s_j H_{X(L)}(\sigma_j)$,
even for entangled $\sigma_j$. No assumption that the receiver can prepare
or factor these posterior states is made.

Compare two independent *proof draws* $L,L'$ of the **whole** vector,
each with its given joint law. This draws no independently resampled
coordinate in the actual experiment. Apply (2) to $X=X(L),Z=X(L')$ and
$\sigma_j$, then average j. The mean density $\sum s_j\sigma_j=I/D$
makes the reference z coordinate **uniform**, regardless of correlations
in either winding vector. Drop only the nonnegative $S(\sigma_j)$ terms.
Tensor inner products multiply, and maximization over a full Cartesian
product of input symbols separates into the product of single-site maxima.
Consequently
$$
2H(I^t\mid J,L)\ge \sum_{a=1}^t \mathbb E_{l_a,l_a'}
\frac1N\sum_{k=1}^N -\log m_{a,k}(l_a,l_a'),\qquad
m_{a,k}=\max_i |\langle W_{l_a}u_{a,i}, W_{l'_a}u_{a,k}\rangle|^2.
\tag{3}
$$
This finite geometric inequality is independent of the joint detector.
The maximum is at least $1/N$ by orthonormality; no logarithm of zero occurs.
Crucially one takes a **uniform average of row-wise maxima** (inside the
logs), not the maximum over the entire overlap matrix, which one common
vector could make trivial. The pair $(l_a,l'_a)$ on the right consists of
two independent marginal draws even though $(l_a)_{a=1}^t$ need not be
internally independent.

For each fixed $a,l'_a$, the detector measuring in the fixed basis
$W_{l'_a}u_{a,k}$ is one admissible rank-one PVM. Its optimal input error
at $l_a$ is $1-N^{-1}\sum_k m_{a,k}$. The ragged PVM native floor implies
this detector's error averaged over $l_a$ is at least
$c_0(\log N)^{-P}/2$: when both rank lists are one, each directional Gini
sums to the same $g$, and $g\le2e$ on this table. One can alternatively use
the one-way pure encoding theorem, but that is not needed to prove (1).
Apply $-\log u\ge1-u$ termwise and average $l'_a$. Equation (3) now
implies (1) with $c=c_0/4$. The same constants work for arbitrary t and
the large-N threshold is inherited from the single-copy uniform theorem;
no union bound in t occurs.

**Bounded quantum memory.** Before L is revealed allow any joint instrument
with arbitrary classical output J and residual *entire* available quantum
memory of dimension at most $d_M$ conditional on j. Its classical marginal
is a POVM of the preceding kind. After L and j are known make an arbitrary
adaptive quantum readout, yielding further classical records K. Then
$$H(I^t\mid J,L,K)\ge c t(\log N)^{-P}-\log d_M.\tag{4}$$
Here no uncounted quantum reference/purification may be held by the decoder.
For completeness, conditional on fixed j,L its final readout is some POVM
$M_k$ on dimension $d\le d_M$, and the memory conditioned on a possible
input string x is a density $\rho_x$. The output distribution obeys
$p(k|x)\le\operatorname{Tr}M_k=d\,v_k$, with $v_k=\operatorname{Tr}M_k/d$ a
probability law independent of x. Split the classical relative entropy
$\sum_x p_x D(p(\cdot|x)\Vert v)=I(X:K)+D(p_K\Vert v)\le\log d$.
This elementary dimension bound (also implied by the Holevo bound) and
the Shannon chain rule prove (4). In particular when $t(\log N)^{-P}\to
\infty$, leaving only $o(t(\log N)^{-P})$ nats of uncertainty requires
$\log d_M=\Omega(t(\log N)^{-P})$. Without memory, classical side advice
containing at most s nats of information about the input conditioned on
J,L can reduce (1) by at most s. These are entropy, not min-entropy,
exponential block-error, or cryptographic security conclusions.

**Scope checks.** An apparatus that learns L before making the joint
measurement may invert every local basis and decode perfectly. A decoder
holding all $N^t$ input dimensions coherently can likewise wait for L.
Conditional marginal uncertainties alone would not have implied (1) for
the *entire string*: one parity constraint can correlate many bit errors.
Here (2) is applied directly to the two global bases and the same entangled
effect. No assumption of independently sampled physical time steps, phase
cancellation in the original trace, or entropic uncertainty for arbitrary
physical input codebooks has been substituted.
