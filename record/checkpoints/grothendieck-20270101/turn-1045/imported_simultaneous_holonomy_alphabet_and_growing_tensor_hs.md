# One separated native holonomy alphabet simultaneously controlling tensor escape and growing balanced singular counts

**Authenticated source:** BGS-publications snapshot `2ea30e24d7c2795061d1abf4c785f4fce9c734a5`, `papers/06e-geometric-first-moment-designs/paper.pdf` (06e), Git blob `4abf9a07cb1101541980be9b7274f75bfae7cbaf`, SHA256 `a2d3946a08a4bd4ad7f4ebfa252e643fc39bdc3ecc56e7e4b12015ab56f44b93`. Article Thm21.1 pp.26–27, Cor21.2 pp.27–28, Thm22.1 pp.28–29. Below independently audits these finite concentration arguments, then adds a genuine joint theorem not stated in the paper: the same expurgated library preserves growing-order absolute HS counts for arbitrary whole-word phases, with a possibly smaller power exponent, although it need not preserve sharp uniform marked relative moments.

## 1. Native inputs, exact scope

N=41^n, literal midpoint symbol and tau=10^-80, actual zero-character stable/unstable holonomy loops W_l. The article takes full square Q_R, R=floor(b_* N^(1+10^-62)) with b_* fixed sufficiently large. Closest main `fa83288b` registrations are TRACE2124 (marked moment ladder and separated library), TRACE2126 (one-copy mixing and tensor escape), TRACE2127 (conditional signed code), TRACE2619 (actual two-positive holonomy insertion). They provide the inputs, but not the combined uniform library construction and the growing balanced HS amplification below.

Write mu for uniform full square, V_l=W_l⊗W_l. The following article inputs are used precisely:

1. Uniform trace upper tail sup_Z Pr_mu{|tr_N Z*W_l|>=N^-sigma} <= C N^-2-c for all unitary Z, with fixed c,sigma>0 (Thm9.1 at fixed inflation).
2. Full one-copy conjugation mean contracts traceless space in induced HS norm by <=1/8.
3. Equal-rank tensor escape: Tr[P' E_mu(V_l P V_l*)] <= (1-eta)d for projections P,P' of same rank 1<=d<=D_N=floor(N^a) (fixed a,eta>0, Thm14.1).
4. Uniform projective two-positive norm sup_{|b_l|<=1} ||E_mu b_l V_l|| <=1-gamma with fixed gamma>0 (Thm14.2; gamma can be tiny c_tau tau² independent of N).
5. For 2<=p<=1+floor(c_* loglogN), the uniform normalized scalar moment bound E_mu |tr_N Z*W_l|^(2p) <= C N^-2 exp(-c' logN sum_{j=1}^{p-1} exp(-D'j)) <= C N^-2-delta, delta=c' exp(-D')>0. Constants independent of p (Thm9.1, Thm22.1 proof). All these are for the specified actual native map/tower, not every small perturbation. No assumption of Haar2.

## 2. Simultaneous separated alphabet (publication Thm21.1)

Fix 0<alpha<c and M=floor N^(2+alpha). Independently sample M full-square windings with replacement. An index is bad if incident to another index with trace overlap >=N^-sigma. This includes duplicate labels. Conditioning on one index gives bad-edge probability <=C N^-2-c. Expected fraction B of incident indices <= C(M-1) N^-2-c, so with probability ->1, B<=N^(-(c-alpha)/2) up to a constant. Delete all incident indices. Then A_N consists of distinct labels, |A_N|=(1-o(1))M, and every pair has normalized trace overlap <N^-sigma. Source upper tail itself implies Q_R has at least C^-1 N^(2+c) labels, so M is possible.

On the same predeletion sample, compare empirical conjugation averages in dimensions N² (one copy) and N⁴ (two copy). Each summand is HS-unitary, norm one; Hermitian dilation and matrix Bernstein give induced norm error O(sqrt(logN/M)) with probability ->1. For equal-rank P,P', Hilbert-Schmidt norms both sqrt d, so dividing transfer change by d costs at most this error, uniformly over ranks and all projection pairs.

For arbitrary phases on two-positive tensors, exact identity

    sup_{|b_i|<=1} ||M^-1 sum b_i V_i|| = sup_{||x||=||y||=1} M^-1 sum |<y,V_i x>|.

Each summand in [0,1] and Lipschitz with respect to x,y with sum of their Euclidean distances. A gamma/32 net on both complex N²-dimensional spheres has combined cardinality <=exp(C_gamma N²), whereas Hoeffding at error gamma/8 costs exp(-c_gamma M). Taking union and extending to whole spheres fits below 1-gamma/2 eventually because M/N²->infty. Finally removing a fraction B changes an expectation of norm-one observables by <=2B, by exact convex mixture. All margins therefore simultaneously survive on A_N: one-copy gap <=1/2, two-copy equal-rank loss >=eta/2, two-positive arbitrary phase norm <=1-gamma/2, pairwise trace separation as above. No independence between these favorable sample events is required; all fail with probability o(1). This verifies publication Thm21.1.

## 3. New common-alphabet growing balanced singular-count extension

Let 0<delta_0<min(delta,alpha). The same alphabet can be chosen to satisfy additionally, simultaneously for every stated p,

    ||E_{l in A_N} b_l Ad(W_l^⊗p)||_HS² <= C N^(2p-2-delta_0)          (1)

for all arbitrary complex weights |b_l|<=1. Here HS is the unnormalized Hilbert-Schmidt norm of an operator on the full N^(2p)-dimensional matrix Hilbert space, and the number of singular values bigger than t>0 is <=C t^-2 N^(2p-2-delta_0). The same bound holds for every ordered independent product Y of one or more A_N loops with arbitrary fixed intervening and exterior unitaries, even for joint weights b depending arbitrarily on the entire independently sampled word. The constant independent of p and word length. This is a joint alphabet theorem, not the relative marked ladder for individual test Z.

**Proof.** On the predeletion iid sample let

    E_p=M^-2 sum_{i,j=1}^M |tr_N(W_i* W_j)|^(2p).

For i!=j condition on W_i and apply the uniform moment input; for i=j the summand equals one. Hence E E_p <= C N^-2-delta + M^-1 <= C' N^-2-min(delta,alpha). Choose delta_1 strictly between delta_0 and min(delta,alpha). Markov's inequality at threshold N^-2-delta_1 gives failure probability O(N^-(min(delta,alpha)-delta_1)) for each p, and union over O(loglogN) admissible p still tends to zero. This event coexists with the three contraction events and edge deletion. The positive double sum over retained indices can only decrease before normalization. Thus E_{p,A} <= (1-B)^-2 E_p <= C N^-2-delta_1 <= C N^-2-delta_0. There is no need to control empirical moments uniformly over all external unitary tests, which might require an impossible net at the stated sample scale.

For any unitary ensemble Y and independent duplicate Y', exact HS identity

    ||E b Ad(Y^⊗p)||_HS² = E[conj(b) b' |Tr(Y*Y')|^(2p)]
      <= E |Tr(Y*Y')|^(2p)
      = ||E Ad(Y^⊗p)||_HS².                                      (2)

The left side is real nonnegative by definition. For Y=W_l, (2) and the E_{p,A} bound prove (1). For independent chronological loops with fixed intervening unitary gates, the unweighted average in (2) factors into the mean conjugation C_p=E_A Ad(W_l^⊗p) and intervening HS unitaries; every factor has norm <=1. Products containing at least one C_p have HS norm <=||C_p||_HS, regardless of length. This applies even when the original weights were arbitrary joint functions: they have already been removed by positivity in (2). The singular count then follows by absolute-square summation. QED.

The full-square publication Thm22.1 has stronger varying exponent delta_p=c' sum_{j=1}^{p-1} e^-D'j; the argument above can retain any uniform exponent profile below min(alpha,delta_p) by a fixed positive margin, with the same union. It cannot retain a bound below the diagonal floor 1/M for the positive paired energy. Conversely no uniform external-Z sharp relative moment is asserted. The essential distinction: absolute self-pair energy survives expurgation; external marked relative ratios generally do not.

## 4. Actual suffix-conditioned physical code

The geometric chronology and fibre chart identifications of the article (Sections 7,20, Cor21.2) provide pointwise comparison of the actual compatible returns and ordered holonomy products with arbitrary prescribed inverse-polynomial error. The free prefix k=C_P logN has independent labels in the enclosing full square, and any suffix fixed. Restrict its prefix labels to A_N; injectivity and chronology comparisons remain valid because every step uses the full enclosing square. The change in log cardinality is at most k log|Q_R|=O_P(log²N), retaining Hm-O_P(m loglogN/logN+log²N) at m~N. Contracted first-copy design remains arbitrary inverse polynomial after increasing k. Factored signed two-positive norms contract at (1-gamma/2)^k; arbitrary joint signed norms remain O(D_N^-1/2) by the forward/backward low-rank escape argument of the article, applied to A_N and its adjoint (equal-rank escape property is symmetric under switching P and P' for the adjoint channel). This is Cor21.2.

For the new growing-p comparison, suppose after the exact charted transport the actual unitary Y_phys satisfies ||Y_phys-Y||<=C_P N^-P pointwise for all words and fixed suffix. Thus the absolute normalized pair overlaps differ by <=2 C_P N^-P. The function x^(2p) on [0,1] is 2p-Lipschitz. Applying (2) to the actual return and independent duplicate gives additional HS² error O_P(p N^(2p-P)). Choosing fixed P>3+delta_0 absorbs this uniformly since p=O(loglogN). Hence (1) holds on this same actual expurgated suffix-conditioned physical code, not just on a virtual independent word.

No growing order control on the native unconditioned or deterministic zero return is inferred. Under full unrestricted square (Thm22.1), one can alternatively condition on all but one Y label and obtain the exact varying moment exponent for external marked tests; this is valid but weaker as an alphabet unification statement than the self-pair/HS extension here. The exact actual antiperiodic pulse theorem requires positive law on an exp-large winding aperture; restriction to a selected superquadratic alphabet changes that law, so cannot simply substitute A_N for TRACE2636–2657 full broad aperture. The new alphabet is valuable for simultaneous constructions only where the exact geometric selection supports this distribution. Order p=2 rank ceiling N^(2-delta_0) remains too high for the o(N) signed principal angle target, and no Haar2 gap/literal J2 is established.
