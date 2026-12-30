# Complete native Heisenberg pair energy after forbidding asynchronous Gabor contacts

**Scope and distinction.** Use the actual odd-dimensional fixed-strength unitary and the actual normalized periodized Gaussian Weyl frame of TRACE556 and FM013. This is a result on the **whole** common-origin canonical form factor, not on a surrogate or a matched primitive expectation. In the exact two-shore Gabor expansion of that form factor we may forbid even a **single** inter-shore label contact, at all pairs of dates in a prescribed arbitrary bounded-degree bipartite graph, with arbitrary bounded-degree spatial relations on its edges, at once. The date graph need not be chronological, a union of aligned intervals, or translation-invariant. A logarithmically growing budget is possible. The assertion is an absolute *clock-summed* error after complex Gabor path summation. It gives no bound on the sum of absolute individual path amplitudes, or on all possible trajectory-adaptive contact graphs, and it does not yet evaluate the remaining no-contact form factor.

Let H have dimension N, label set X of size N², unit vectors g_x, and E_x=|g_x><g_x|/N with sum_x E_x=I on H. Thus for every unit vector v one has sum_x |<g_x,v>|²=N. For U the physical unitary write p_m=Tr U^m. A rooted cyclic Gabor word x=(x_1,...,x_m) has amplitude

  A(x)=Tr(E_{x_m} U ... E_{x_1} U),     sum_x A(x)=p_m.

The two actual words x,y carry A(x) conjugate(A(y)). Fix 0<a<B<infinity and integer clocks aN<=m<=BN. Let G_m be any simple bipartite graph on the positive and negative copies of the m rooted dates. For every edge e=(i,j) prescribe a relation on X times X, with indicator b_e(x_i,y_j). Its row and column sums are at most d=d_N, while the temporal graph has maximum degree Delta=Delta_N on both shores. Both edges and relations may depend on m,N (and on the fixed map), but are fixed **before** the paths are summed. Define D_m(H) for H subset of edges to be the original signed pair sum with the product of those H contact indicators, and K_m^free to be the same sum with product_e(1-b_e). Coincidences across several chosen edges are intentionally not treated as independent. In particular D_m(empty)=|p_m|².

**Theorem.** Uniformly over these graphs and spatial relations,

   N^-2 sum_{aN<=m<=BN} sum_{empty≠H⊂edges(G_m)} |D_m(H)| = o(1) .          (1)

This holds for fixed d,Delta. More generally, for d,Delta>=1 it holds whenever B d Delta <= (1-epsilon) log log N with fixed epsilon>0. Hence N^-2 sum_m ||p_m|²-K_m^free| tends to zero, also with any uniformly bounded clock weights (even adversarial signs). An empty graph is trivial. On the true tent band the complete signed quantity and the restricted one thus have the same limits and divergences. The error in (1) is for each full intersection of specified contact tests *after* coherent summation, before cancellations between different intersections. In particular the entire weighted Boolean contact profile, including any intersection coefficients of uniformly bounded modulus, is controlled. We do not assert this for a general Boolean function whose inclusion-exclusion coefficients grow without a uniform bound. The proof permits |b_e|<=1 with row and column absolute sums <=d, though only indicators have the event interpretation.

## 1. Two nonnegative, positive-definite coherent return profiles

Write

   P_t(y,x)=|<g_y,U^t g_x>|²/N,     r_t=N^-1 ||P_t||_F²
         =N^-3 sum_{xy}|<g_y,U^t g_x>|^4,
   k_t=N^-2 sum_x |<g_x,U^t g_x>|² .

Each P_t is doubly stochastic, therefore an l² contraction (Jensen in each row and sum columns). Both profiles lie in [0,1], since each amplitude is at most 1 and sum_{xy}|overlap|²=N³. Define Q=U tensor conjugate U and M=N^-2 sum_x |g_x tensor conjugate g_x><g_x tensor conjugate g_x|. Then M>=0, Tr M=1 and

   k_t=Tr(M Q^t),      r_t=N Tr(M Q^t M Q^(-t)).

Indeed in the second identity the matrix-element *modulus square* on H tensor conjugate H is the fourth power of the original coherent overlap; in the first the tensor product gives its diagonal second power. Thus both sequences are nonnegative and positive definite, with spectral measures of mass <=1: use the spectral theorem for Q with M, and for conjugation by Q with Hilbert-Schmidt vector sqrt(N)M, respectively. Positivity of each Fourier coefficient is important for the all-clock mean estimate below.

**Native dispersive input.** There is L=floor(c log N) (sufficiently small c>0) and constants C,nu>0, lambda_*>1 with, at 1<=j<=L,

   sup_{x,y}|<g_y,U^j g_x>| <= C lambda_*^(-j/2)+C N^(-nu).               (2)

The fixed-map basis and the precise hypothesis are recorded here to distinguish this from a time-randomized matrix model. Use FM013 Gaussian packet propagation and TRACE556 exact Gaussian frame; more directly the leading packet proof in the recovered native short coherent return source 'native_short_coherent_return_strict_leaf_loop_contraction.md' §§1–3 gives (2) for *all* final centers, not just the same-label return printed as its theorem. Specifically the normalized sampled propagated packet follows F^j x with variational matrix DF^j(x), with uniform norm error C N^-1/2 exp(Cj) (its §2); its overlap with a translated *test* Gaussian at y is bounded by sqrt(2/(s_j+s_j^-1)) times a Gaussian of the displacement y-F^j x, plus the lattice-image errors O(exp(-c'N exp(-Cj))) (its §3). Everywhere the unstable cone gives largest singular value s_j>=5.82^j. The Gaussian is at most one for every displacement. The bound on other lattice images uses a centered displacement mod one, independently of y, and the same exact finite norm error bounds every test by Cauchy-Schwarz. This proves (2) upon decreasing c. Only the summability up to L, not the numerical .996 diagonal margin, is needed. Equivalently a qualitative fixed-time version suffices for fixed d,Delta. No propagation approximation is made at Heisenberg time.

From (2) and the exact tight-frame sum, k_j and r_j are each at most the squared right side of (2) for j<=L. Their sums there are uniformly bounded. For either spectral measure mu the convolution of the Fejér kernel of order L with mu is therefore bounded sup norm by C, including the mass at frequency zero. The elementary Fejér lower envelope of order L on a centered interval of radius c_1/L yields mu(I)<=C(|I|+1/L) for every arc, by covering larger arcs. If q_t denotes k_t or r_t, positivity of the coefficients shows that for H consecutive integer times, including an arbitrary translated block, its sum is at most a fixed multiple of the sum with the Fejér triangular time weight of order 2H centered at the block midpoint. The latter is the integral of a scalar unit character times F_{2H} against mu. Its modulus is bounded by int F_{2H} dmu <= C(1+H/L): split into the central O(1/H) arc and shells at radii 2^j/H, using F_{2H}(theta)<=C min(H,1/(H theta²)) and the arc cap. Thus

    sup_M H^-1 sum_{t=M}^{M+H-1} q_t <= C/min(H,L).                        (3)

Constants at small H,L are harmless. Near revivals at isolated long times are expressly allowed.

## 2. Positive gap kernels at the contact dates

In one shore, for any nonempty set J of h distinct marked dates, all other Gabor insertions sum exactly to I. The resulting label function A_J in l²(X^h) is the cyclic product of h overlaps times N^-h, with the successive powers of U given by the positive cyclic chronological gaps l_1,...,l_h (sum m). Conjugation of the other shore is after its analogous collapse in its own chronological order. By summing the squared modulus of this entire product,

   ||A_J||² = N^-h Tr(P_{l_h} ... P_{l_1}).

For h=1 this equals k_m exactly. For h>=2 the trace is nonnegative, and two different factors in the product can be taken in Frobenius norm with all intervening factors contractions (cyclic trace Cauchy-Schwarz). Using even just adjacent pairs and averaging over them gives

   ||A_J||² <= N^(1-h) h^-1 sum_s r_{l_s} <= N^(1-h).                       (4)

Indeed the bound for adjacent l_s,l_{s+1} is N^(1-h)sqrt(r_{l_s}r_{l_{s+1}}), whose arithmetic bound averages to the stated one. No assumption of independence between adjacent gaps or between shores.

For any chosen h-date subset J with a distinguished one of its h dates, the gap following the distinguished date has, averaged over such pairs, exact probability binom(m-l-1,h-2)/binom(m-1,h-1) at gap l (zero outside its possible range). Fix the starting date and place the h-2 others after the specified next date. Its maximum is (h-1)/(m-1). Therefore, by (3), uniformly for all 2<=h<=m on the band,

   sum_{|J|=h} ||A_J||² <= binom(m,h) N^(1-h) C h/L .                       (5)

The estimate is allowed to be weaker than (4) for large h. This is a two-shore comparison at arbitrary chronology using a genuine fourth coherent moment at all long gaps, averaged, not assuming long-time individual packet localization or misusing a same-coordinate rank bound.

## 3. Complete sum over temporal matchings

Consider H consisting of h temporal edges that share no endpoints. Once their endpoints have been ordered chronologically in each shore, the contact factor between the two label lists is a tensor product of the h individual X-by-X matrices b_e up to reordering tensor factors. Its l² norm is <=d^h by the row-column Schur test. Thus |D_m(H)|<=d^h ||A_{J+}|| ||A_{J-}||. Each fixed h-date positive list is realized by at most Delta^h matchings (choose one neighbor for each date), and the identical estimate holds in the reverse direction. Apply Cauchy-Schwarz once more, now to the finite sum over matchings, using (5) separately in the two shores. For h>=2,

   sum_{H matching, |H|=h} |D_m(H)|
       <= (d Delta)^h binom(m,h) N^(1-h) C h/L .

Writing x=B d Delta, summing over h>=2 via binom(m,h)<=m^h/h! yields at most C N x exp(x)/L per clock. For h=1 the bound is instead <=m Delta d k_m, whose full band sum divided by N² is O_{a,B}(d Delta/L) by (3). There is no assertion of an o(N) singleton sum at *each* m without a true pointwise return bound.

## 4. Every simultaneous overlap of temporal constraints

For an arbitrary nonempty H let u,v be its numbers of occupied positive and negative dates. Between X^u and X^v its kernel is the product over all H edges of b_e on the appropriate labels. Every occupied negative date has some incident edge. With the positive labels fixed, bound the absolute weights on all but one such edge per negative date by one, and sum the remaining one per negative date: each row sum <=d^v. In reverse each column sum <=d^u, so its l² norm is <=d^((u+v)/2). Use (4) and the weaker k_m<=1 for singleton shores. Consequently

   |D_m(H)| <= N (d/N)^((u+v)/2).                                           (6)

This holds even with cycles, crossed intervals, or multiway stars sharing physical marks; the power uses **distinct temporal vertices, not number of edges**.

In a simple temporal bipartite graph every connected nonempty edge set on precisely two vertices is one edge. The aggregate activity of those components, with a weight (d/N)^(s/2) for vertex size s, is A_2<=m Delta d/N<=x. For s>=3, root a connected vertex set at one of 2m vertices. It admits a spanning-tree depth-first walk of length 2s-2, with at most Delta choices per step; this overcounts all sets and suffices. For each such set, at most 2^(s Delta/2) edge subsets are possible, because it contains at most s Delta/2 edges. Put C_Delta=max(1,Delta)^2·2^(Delta/2), z=C_Delta sqrt(d/N). The aggregate activity for all connected components on >=3 vertices is at most

   A_3+ <= 2m sum_{s>=3} z^s = O_B(N z^3)  when z<=1/2 .

A chosen H is exactly a disjoint unordered family of its nontrivial connected edge sets. Dropping disjointness and using exponential majorization for unordered families shows from (6) that the *entire* sum over nonmatching H, for each m, is <=N exp(A_2)(exp(A_3+)-1). At fixed d,Delta this is O_{B,d,Delta}(sqrt N) per clock. For x<= (1-epsilon) log log N, both Delta,d=O_B(log log N), C_Delta=N^o(1), A_3+=N^(-1/2+o(1)) and exp(A_2)<=exp(x); this is still o(N) uniformly. Similarly x exp(x)/L=o(1). Summing the estimates over O(N) clocks proves (1).

## 5. Boundaries, necessity of a dynamical input, and what remains

For U=I (same tight frame), k_m=1 identically. Take only the identity matching of dates and only exact equal-label contacts. Every singleton-edge intersection has D_m({e})=N^-2 sum_x 1=1. The left side of (1) already has an order-one lower bound from m singleton terms per clock. Thus a representation-independent all-unitary shortcut is false; it is the actual short-time hyperbolic stretching, spectrally propagated into (3), that permits the erasure. Occasional revivals are consistent with (3), and (1) is a band, not pointwise, conclusion. The cancellations bound signed sums **for each constrained label test** by changes of norm/order; no claim that individual physical path phases have random signs or that unconstrained traces are small was used.

The theorem works for any prescribed asynchronous permutations of dates (or their union within budget), and any similarly prescribed sparse correspondence of physical Gabor labels, even if they depend on each date edge. It is not deletion of contacts of fixed positive Planck-ball radius N^-1/2 (degree ~N on the N² label grid), nor a theorem about comparing arbitrary adaptively chosen dates of two completed trajectories. A complete all-to-all date graph has degree m; its singleton response for equal-label tests alone is exactly m² k_m, so our smallness must not be extrapolated to that graph. A lack of admissible contacts in a given time graph does not imply absence of physical shadowing or of orbit encounters. In particular the surviving unrestricted far/interleaved phases can carry the full signed unmatched J₂. Our result is complementary to the recovered Gabor Euler-memories, primitive seam pressure, and prior synchronous coordinate trace deletions, not a transfer of an individual selected coefficient between those representations. No numerical evaluation of V_N, J₂, or proof of the BGS law follows.

