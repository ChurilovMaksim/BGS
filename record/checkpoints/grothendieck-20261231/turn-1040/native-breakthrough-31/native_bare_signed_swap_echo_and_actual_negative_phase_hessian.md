# Exact 41-adic bare signed seam calibration and negative full-aperture literal-kick phase Hessian at an echo

**Scope.** This is a dynamical phase diagnostic for the true two-tape static compression in TRACE1974, including every sharp spatial mask and the signed swap, at the bare coupling point. The kick direction is the actual literal A_N. The computed curvature is exact, with no spatial colouring or large-clock semiclassics. The coupling s is varied for this diagnostic while holding the aperture G fixed (in particular G can be the literal fixed-coupling broad aperture). The target remains s=10^-80, not a shrinking-coupling experiment; no extrapolation from the Hessian to that target is claimed.

## 1. Bare signed trace and an explicit nonzero limiting atomic weighted mass

Let N=41^n, let D=Ad M_N be the ordinary bare-cat permutation of physical Weyl labels (use the exact periodic Weyl basis, so projective metaplectic scalars cancel), and write B for its label matrix modulo N. Let P be any hard static difference mask d_2-d_1 in G, with G=-G and 0 in G. The swap S commutes with P and D tensor D. A surviving closed path in Tr[S(P(D tensor D)P)^h] must satisfy B^h d_1=d_2 and B^h d_2=d_1. Since B modulo41 has odd order 5, B^h+I is invertible modulo N for every h. The two equations therefore imply (B^h-I)d_1=0 and d_2=d_1. Every such diagonal path survives all masks. Thus, independently of the size and shape of G,

    Tr[S(P(D tensor D)P)^h]-1 = |ker(B^h-I mod N)|-1.             (1)

The subtracted term is the exact scalar I tensor I. Formula (1) also holds when both sides use the all-traceless two-tape space; all other mixed flags give zero swap trace.

TRACE1974 gives B^5-I=41 C with det C a 41-adic unit (unchanged by transpose or integral unimodular conjugacy). By the binomial lift, for 5 dividing h the exact matrix valuation is 1+v_41(h), with a unit matrix after removing that power; otherwise B^h-I is a unit. Consequently the right side is zero unless 5|h, when the kernel cardinality is 41^{2 min(n,1+v_41(h))}.

Let w be any continuous function compactly supported in a positive interval of (0,infinity). Set h_r=5*41^{n-1-r} k. For r=0 take every positive integer k (the saturated valuation tier); for 1<=r<n impose 41 not dividing k. These are disjoint and exhaust 5|h, and the kernel cardinality for their tier is N²*41^{-2r}. The contribution of the subtracted 1 to a normalized N^-2 clock sum is O(1/N). For each tier the number of k with w(2h_r/N) nonzero is O(41^r), uniformly in n. Dominated summation by the geometric series gives the exact limit

    lim_{n->infty} N^-2 sum_{h>=1} w(2h/N)(Tr[S(P(D tensor D)P)^h]-1)
      = sum_{r>=0}41^{-2r} sum_{k>=1: r=0 or 41∤k} w(10 k/41^{r+1}).   (2)

The expression is strictly positive whenever w>=0 is continuous and nonzero: the indicated refined grids are dense, and the positive open set of w contains a point of one grid (remove factors of 41 from its numerator, if needed, to assign its unique tier). This is a true contrast for the bare model, NOT for the literal fixed kick and NOT a disproof of that map's BGS conjecture.

In terms of exact coupled bare Weyl transport E_l=Ad W_l tensor Ad W_{-l}, the fixed space is span{W_a tensor W_a}; it lies entirely in the plus swap sector. In particular cancellation cannot follow merely from the coupled Weyl flux, a marginal Weyl one-design, or from the abstract sign of the seam. The ordinary bare clock moves this entire space by the permutation a->Ba, resulting in (1).

## 2. Exact interaction picture and cyclic graph of allowed two-hop differences

Use the actual Fourier kick A_N=Op_N(g), with the ordinary real symbol g of the fixed model. Set U(s)=exp(i s N A_N) M_N and Q(s)=Ad U(s) on the one-copy operator Hilbert space. Fix h=d_N=5*41^{n-1}, the exact order of B modulo N. Then D^h=I in the operator space. Define

    T(s)=Tr[S(P(Q(s) tensor Q(s))P)^h].                             (3)

This entire finite matrix function has T(0)=N² by (1). In the bare interaction picture the chronologically ordered kicks at dates t=1,...,h have generators K_t=iN ad(A_t), A_t=M_N^{-t} A_N M_N^t. Their lifted pair generators are L_t=K_t tensor I+I tensor K_t. Between vertex t and t+1 the projection is P_t=(D tensor D)^{-t}P(D tensor D)^t, with t taken cyclically modulo h. The edge between h and 1 is P_0=P_h. This comes directly from factoring each bare D to the left of the cumulative product; no gauge derivative is omitted. In particular P_t enforces B^t(d_2-d_1) in G. The terminal swap commutes with every bare factor, projection and pair generator. At s=0 all these projections are diagonal and commute.

Choose a single projectively periodic Weyl basis W_a, a in Z_N² (the usual odd modular midpoint basis is convenient). Write A_t=sum_c alpha_t(c)W_c, with alpha_t(-c)=conjugate(alpha_t(c)); all phases incurred by changing a centered ordinary representative to modular one are included in alpha_t(c). The matrix coefficients k_t(a,c)=(K_t)_{a+c,a} obey the exact skew-Hermitian identity k_t(a+c,-c)=-conjugate(k_t(a,c)). For c!=0, the Weyl commutator gives an exact factorization k_t(a,c)=iN alpha_t(c) chi_c(a), with chi_c(a) the ordinary Weyl commutator coefficient independent of t. Summing its squared modulus over a, the nontrivial symplectic character averages to zero (also for nonprimitive nonzero c), so

    sum_a k_t(a,c) conjugate(k_u(a,c)) = 2 N^4 alpha_t(c) conjugate(alpha_u(c)).   (4)

This identity includes complete modular classes. The scalar c=0 never contributes to K_t.

For each c!=0 define a cyclic graph on the h kick vertices, retaining edge j if B^j c in G (j=t after vertex t, modulo h). For vertices t,u in this circle let F_c(t,u) be the number of their two cyclic arcs containing only retained edges: for t=u, one arc is empty and the other is the full circle. When no edge is missing F_c=2 J_h, with J_h all ones. Otherwise at most one arc survives, exactly when both vertices are in the same connected component of the retained-edge graph, and F_c(t,u)=1 in that case, 0 otherwise. Therefore F_c is positive semidefinite and

    alpha(c)^* F_c alpha(c)
      = 2 |sum_t alpha_t(c)|²                          if every edge survives,
      = sum_components C |sum_{t in C} alpha_t(c)|²    otherwise.             (5)

## 3. Exhaustion of the actual signed second-order paths

A first derivative inserts exactly one nonzero Weyl hop on one tape. To close under swap at the bare return with the other label unchanged would require that hop to be zero. Thus T'(0)=0.

A second derivative inserts either L_t² at one vertex t (including the term 2 K_t tensor K_t, no intermediate sharp projection inside one exponential), or 2 L_u L_t at two distinct ordered vertices t<u. All remaining factors are precisely the diagonal P_j, never removed. There are exactly the following two nonzero-hop patterns.

* Same-tape: two hops on a single tape, starting and ending at equal labels a,a, with intermediate label difference c or -c. The signed swap trace demands a return hop -c. The necessary and sufficient aperture condition is B^j c in G on j=t,...,u-1; all other edges see zero difference. When t=u the interval is empty. The two tape choices each give summed coefficient -2N^4 alpha_t(c) conjugate(alpha_u(c)) by skew-Hermitian symmetry and (4).
* Cross-tape: one hop on each tape. Start with labels a,a+c (or reversed); the first hop makes both labels equal and the second must make the end labels the swap of the start. The difference is zero on j=t,...,u-1 and ±c outside. Thus precisely the complementary cyclic arc must be retained. At t=u both outside stretches cover the entire circle, with no intermediate projection inside the exponential. Again there are two tape choices, each with summed coefficient -2N^4 alpha_t(c) conjugate(alpha_u(c)); the diagonal two choices are the factor 2 of K_t tensor K_t. G=-G removes orientation dependence.

No other cases close the swap seam with two nonzero hops. The coefficient from two distinct times is doubled in the second derivative. Summing c and -c (which have identical graph and conjugate coefficients) makes the off-diagonal scalar sum real. Together with the exact diagonal contributions this proves

    T'(0)=0,
    T''(0) = -4 N^4 sum_{c!=0} alpha(c)^* F_c alpha(c) <= 0.       (6)

The same derivatives apply after exact subtraction of the scalar. In particular this is a nontrivial signed dynamical cancellation identity, not a bound for the positive trace of C* C or for a proxy with relaxed masks. It holds for arbitrary finite real Hermitian kick and every symmetric aperture containing zero, at a bare return with D^h=I. The arithmetic 41-adic tower gives the proportional Heisenberg echo used here.

## 4. Strict literal negative curvature uniform in the aperture

The literal g has Fourier support contained in the hexagon with vertices (±9,0),(±8,±1) in physical (q,p) Fourier coordinates. The two coefficients at ±(9,0) are nonzero: the term (1-cos14πq)(1+cos2πq)sin2πq/100 has the extremal sine generated by -cos14πq cos2πq sin2πq/100, whose frequency 9 amplitude is -1/400. No other term contributes at frequency 9. Thus each magnitude at ±9 equals 1/800. This calculation uses the actual +1/2 shift in the p-dependent term, whose q frequencies are at most 8 and therefore cannot affect these modes.

In these Fourier coordinates the integer cat action (or its inverse, with the corresponding signs) preserves 2q^2-p^2 (for the explicit Fourier matrix (3,2;4,3)); in the equivalent Weyl coordinate dictionary this is the same quadratic form with the coordinate permutation/reflection applied. Its value 162 is realized in this support only by ±(9,0). For N large enough that N exceeds all differences of these fixed quadratic values, reduction modulo N cannot connect this extremal mode to any different-value support mode. The two opposite extremal modes are also in distinct B-orbits modulo N, since B has odd order 5 modulo41 and the mode is nonzero modulo41. Each of these two orbits has length h=d_N: by the matrix valuation B^j-I above, a primitive label modulo41 cannot be fixed before h. Hence for each c in either orbit exactly one time t in the h-date cycle has a nonzero alpha_t(c), of magnitude 1/800. In particular F_c(t,t)>=1 independently of the aperture. All other terms in (6) are nonnegative before its negative prefactor. Therefore

    T''(0) <= -8 h N^4 / 800².                                  (7)

At this echo T(0)=N², so the normalized signed seam has negative curvature of order at least hN². Its Hessian is an actual response to the fixed physical kick direction and it identifies the formal quadratic coupling scale at most (N sqrt(h))^-1. A fixed positive coupling is not covered by this local response: higher derivatives and repeated excursions at that coupling are not bounded here, and no uniform Taylor expansion or monotonicity of T(s) away from zero is asserted. In particular the entire broad k=2 signed contribution and the full-period W6 residual are still open.

## 5. All-order positive-definite character shortcut is false (exact adverse finite control)

The PSD arc matrix in (5) is a second-order identity, not a proof that T(s) is a characteristic function with nonnegative Fourier coefficients. This fails even for the same bare integer cat at a small odd dimension. Take N=3, h=4 (the order of B modulo3), the synthetic single cosine A=W_(1,0)+W_(-1,0), and G=Z_3² minus {(0,1),(0,2)}. These are valid symmetric sharp spatial masks, and the same exact signed seam (3). This example changes the kick direction and dimension and is solely an adverse control against an unconditional character-positivity argument.

Write z=exp(9is). The cosine A has eigenvalues 2,-1,-1, so H=ad(A) has spectrum contained in {-3,0,3}. The one-copy adjoint kick exp(is N H) is exactly z P_+ + P_0 + z^-1 P_- with P_+=(H²+3H)/18 and P_0=I-H²/9. Set R_i=P_i D and define the Laurent coefficients of the sharp pair compression, C_2=P(R_+ tensor R_+)P and C_1=P(R_+ tensor R_0 + R_0 tensor R_+)P. Its Laurent degree is at most 2, hence the coefficient of z^7 in the swap trace of its fourth power equals

    [z^7] T = 4 Tr(S C_1 C_2^3).                              (8)

The factor 4 follows cyclically because S commutes with every coefficient. Use the ring Z[omega], omega=exp(2πi/3), omega²=-1-omega. On the periodic Weyl labels a, H_{a+c,a}=omega^{2 det(c,a)}-omega^{-2 det(c,a)} for c=±(1,0), and all other entries zero. The audit script constructs these integer ring matrices, proves H³=9H, computes P_+,P_0 with denominator reduced to 3, then multiplies the indicated 63-by-63 sharp masked matrices C_i with denominator 9. The exact numerator pair (real integer, omega coefficient) of (8) is (-32,0) over 9^4; thus

    [z^7] T = -32/6561 < 0.                                    (9)

All matrix arithmetic in this certificate is with integer pairs (a,b), using (a+b omega)(c+d omega)=(ac-bd)+(ad+bc-bd)omega; no Fourier sampling or numerical sign tolerance enters. Subtraction of the scalar affects only coefficient zero. Therefore T(s), even after scalar subtraction or positive rescaling, does not in general have a nonnegative spectral measure on the coupling circle. Equations (6)–(7) cannot be extrapolated by invoking such positivity or an automatic all-order negative cumulant structure.
