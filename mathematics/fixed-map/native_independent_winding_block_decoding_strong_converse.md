# A block and Hamming strong converse for independent physical winding readouts

**Unconditional finite mechanism.** On each of finitely many physical spaces
of dimension N let {r_i,ρ_i} be an arbitrary mixed tracial ensemble, i.e.
Σ_i r_i ρ_i=I/N, ρ_i≥0, Tr ρ_i=1, with r_i>0. Put E_i=Nr_iρ_i:
these are the effects of a POVM. The independent input letters across sites
have their proper priors (not the uniform distribution on outcome names).
The fixed detector can be any joint POVM, including entangled effects, and
its classical output is retained. The whole winding vector is revealed
after the detector, whereupon the guess can depend on that vector. A
quantum register of dimension d≥1 retained from an instrument with this
classical output is allowed, and can be measured afterwards using all
the classical information. This is a task about laboratory measurements;
the physical dynamics and input alphabet are specified and are not keys.

For each site a let L,L′ be two independent samples of its own winding
law; write X_i^L=W_L E_i W_L*. Define the finite overlap budget and benchmark
failure rate
$$
 A_a=\mathbb E_{L,L'}\sum_i r_i\max_z
          \|\sqrt{X_i^L}\sqrt{X_z^{L'}}\|_{op}^2,
 \qquad \gamma_a=1-A_a^{1/3}.
$$
Both are between zero and one. For **independent winding labels across
sites**, no bound on tensor degree, any subset S, and any prescribed
joint decoder, the probability of getting all input letters on S correct is
$$
 \Pr[\text{all correct on }S]\le \min(1,d\prod_{a\in S} (1-\gamma_a)).
 \tag{1}
$$
In particular for the number D of erroneous letters, μ=Σ_a γ_a, and
0<δ<1, one has
$$
 \Pr[D\le(1-\delta)\mu]\le
     \min(1,d\exp(-\delta^2\mu/2)).
 \tag{2}
$$
No log of the input alphabet is lost in this Hamming-distortion conclusion.
For the genuine broad translated square winding laws at N=41^n, literal
physical coupling 10^-80, the site constants obey
$$
 A_a\le 1-(k_N-2\eta_a)_+,\qquad
 \gamma_a\ge (k_N-2\eta_a)_+/3,\quad
 \eta_a=\sum_i(r_i-1/N)_+,\quad k_N=c(\log N)^{-P}.
 \tag{3}
$$
Here k_N is precisely a valid one-way floor of the mixed-encoding theorem
(source 24fe0fb1ad1442984febd3c279631a103ef109a4db5ac6b86f53e7ac5f38747d);
all its large-N and box-inflation hypotheses apply. Every tight pure frame,
overcomplete or not, has η=0, since Nr_iρ_i≤I implies Nr_i≤1 if ρ_i
is pure. In particular with independent uniform orthobasis inputs and no
quantum memory, the probability of fewer than c′ t(log N)^(-P) errors
is at most exp(-c′ t(log N)^(-P)), even for a collective entangled readout.

**Proof of the finite estimate.** First take d=1 and full-block guesses.
Write D0 for the dimension of the product space and E_i for its product
effects, now indexed by whole input strings i. For detector effects F_j
of positive trace put s_j=Tr(F_j)/D0, σ_j=F_j/Tr(F_j).
Σ_j s_j σ_j=I/D0. The quantum input averaged over the product-symbol law,
also conditionally on every complete winding vector L, equals I/D0:
therefore J has distribution s independent of L. The conditional posterior
probability of the full input i given j,L is Tr(σ_j X_i^L). We may fix
deterministic guesses i(j,L), since randomized processing is a mixture.
Set X=X_{i(j,L)}^L, p=Tr(σ_j X), and X′,p′ analogously for a second,
independent draw L′ of the **whole** vector. Let G=E_{j,L}p, and
Y_j=E_L X. By scalar and state variance, G²≤E_j Tr(σ_j Y_j²).
For effects X,X′ and any density σ,
$$
 |\operatorname{Tr}(\sigma XX')|
 \le \|\sqrt X\sqrt{X'}\|_{op}
          \sqrt{\operatorname{Tr}(\sigma X)\operatorname{Tr}(\sigma X')}.
$$
Indeed expand using the HS vectors √X√σ, √X′√σ and the middle contraction
√X√X′, then apply Cauchy. Expanding Y_j² and applying scalar Cauchy gives
G²≤(E_{j,L,L′} p ||√X√X′||²)^(1/2) G^(1/2). At G=0 there is nothing
to prove, and otherwise
$$
 G^3\le \mathbb E_{L,L'}\sum_i r_i
       \max_z \|\sqrt{X_i^L}\sqrt{X_z^{L'}}\|_{op}^2. \tag{4}
$$
Indeed on every fixed L,L′ group j by i(j,L)=i: Σ_{j in group} s_j p
≤Tr(X_i^L)/D0=r_i by positivity. Formula (4) allows arbitrary correlations
within the vector L; independence is only needed to factor its right
side as ∏_a A_a, using product effects, product priors and multiplication
of the positive operator-norm factors under tensor product.
To obtain the result on a subset S, fix all labels outside S. Average
their input letters, whose averaged state is the independent tracial
product on the omitted space. The resulting effective detector on S is
a POVM, equivalently a normalized partial trace. Because labels across sites
are independent, the law on S is unchanged. For d>1 the classical effect
F_j is that of the instrument ignoring the register. For each fixed j,L,
if the conditional probabilities of the substring are p_x and its
normalized register states are τ_x, then any final measurement {M_x}
succeeds with probability Σ_x p_x Tr(M_x τ_x)≤d max_x p_x since τ_x≤I
and Σ_x Tr M_x=d. The d=1 optimal guess for the induced classical channel
bounds the last maximum after averaging. The argument works independently
on each S for a common prescribed full decoder (coarse-grain its output).

For x≥0 expand (1+x)^(t-D) as a product of 1+x times the correctness
indicators, meaning ∏_a(1+x·1_{a correct}). By (1),
E(1+x)^(t-D)≤d ∏_a[1+x(1−γ_a)]. With 1+x=exp(s), s>0,
E exp(−sD)≤d ∏_a[1−γ_a(1−exp(−s))]≤d exp(−μ(1−exp(−s))).
Markov at s=−log(1−δ) and
δ+(1−δ)log(1−δ)≥δ²/2 give (2). If μ=0 use the trivial bound.

**Local physical input.** For fixed L measure {X_i^L} on the second
independently wound ensemble {r_z,ρ_z^{L′}} and reveal L′ afterwards.
The measurement output i has law r_i; its best conditional success is
m_i=max_z Tr(X_i^L X_z^{L′})/Tr X_i^L. Positivity, trace versus op norm,
and both effects ≤I imply
v_i=max_z ||√X_i^L√X_z^{L′}||²≤min(1,Nr_i m_i).
For w>1, max_{0≤m≤1}(min(1,wm)−m)=1−1/w; if w≤1 the correction is
nonpositive. Hence Σ_i r_i (v_i−m_i)≤η. The one-way theorem says
E_{L′}Σ_i r_i m_i≤1−k_N+η, for every fixed L. This proves (3) by
concavity of x^(1/3) at one. This precise truncation also replaces 3η
by 2η inside the unhalved one-site loss of the correlated Shannon theorem;
it does not change its dependence on correlations.

**Limits and negative control.** The product bound is not asserted for
perfectly shared windings: for a common finite label L and bases, measuring
each factor in the basis belonging to its most probable label gives perfect
joint decoding with probability at least max_l Pr(L=l), at every t. Thus
at fixed N an exponential-in-t bound cannot follow even in the native
finite-square experiment with shared L. This is consistent with the separate
extensive Shannon lower bound. The present result is about independent
input symbols and independent sampled physical winding choices, not
entangled input messages, zero-twist traces, or full BGS/Sine₂ convergence.
