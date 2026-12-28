# Arbitrary narrow-mask twist gauges and the exact missing coherent signs

**Registry:** BGS-TRACE-1763. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

**Scope.** This augments TRACE1700–1703 at literal fixed physical \(t=\tau=10^{-80}\). It is a deterministic statement about the *actual* native centered symbol and arbitrary real translated base characteristics. No conditional-average replacement is used. It extends an earlier true-track gauge to arbitrary narrow coordinate masks with nonzero center-jump residuals. The conclusion is **indistinguishability of singular-value data**, not indistinguishability of the complete coherently summed trace. The finite dyadic nonidentity of actual pin statistics is supplied by the independently audited half-character-deck-rigidity packet, not reproved here.

## 1. Statement

Let \(\beta=N\tau,\ N=41^n\), \(U(s)=e^{i\beta A(s)}M_N\),
\(Q(s)=\mathrm{Ad}(U(s))\) on the normalized-HS space \(\mathcal K\) of ordinary Weyl coefficients, and use the exact native score \(A(s)=\sum_w g_w e(w\cdot s)W_w\). Put \(R=T^t\) as in TRACE522/1613. Choose *arbitrary* \(E_j\subset(\mathbb Z/N)^2\) for \(0\le j\le m\), each contained, in physical displacement coordinates \(Jd/N\), in a ball of torus sup radius \(\rho=.001\). Let \(P_j\) be its exact ordinary Weyl coordinate projection; each P commutes with the scalar projector. No orbit structure or measurability constraint is imposed on the centers. Choose any real base point \(x\), compatible or not, and write \(s_j=R^{m-1-j}x\bmod\mathbb Z^2\), \(0\le j<m\), for the right-to-left dates of the actual native product. Define
\[
 V_x=P_m Q(s_{m-1})P_{m-1}\cdots P_1 Q(s_0)P_0 .
\]
Then there exist actual diagonal unitary operators \(D_+,D_-\) in the endpoint Weyl bases and a scalar \(\Theta\in S^1\), depending on the masks and x, such that
\[
 \boxed{\quad \|V_x-\Theta D_+ V_0 D_-^*\|
           \le 2m\epsilon_N(1+\epsilon_N)^m,\qquad
                   \epsilon_N=2^{-\lceil64\tau N\rceil}. \quad}  \tag{1}
\]
The bound is in HS→HS operator norm, uniform over every mask schedule x,m,N (for large enough N). For any polynomial clock \(m\le N^A\), the RHS is \(O_A(e^{-c_\tau N})\). Thus **every singular value** of actual compressed histories is the same up to this error at all twists, including all compatible characteristics and half translations. The scalar/traceless blocks obey the same comparison. This claims no such equality for arbitrary subspaces of the Weyl-ball span that mix its nonzero Weyl coordinates: their projections need not commute with the diagonal gauges.

There is an exact refinement for the finite Taylor-cut propagator, on which the right side is zero. At a fixed real base point \(y\) of R on the torus (e.g. \(y=(1/2,0)\)), for closed record words with \(E_m=E_0\) and matching lifts, cut **trace amplitudes** differ by an explicit unimodular winding phase:
\[
  \operatorname{Tr} V_y^{\rm cut}(\Gamma)
      = e\!\left(N\sum_{j=0}^{m-1}q_j(\Gamma)\cdot y\right)
                            \operatorname{Tr}V_0^{\rm cut}(\Gamma),
     \qquad q_j(\Gamma)\in\mathbb Z^2 .                         \tag{2}
\]
At a half character this phase is the corresponding winding parity sign, independent of all admissible whole-cell lift choices. Even the full singular spectra of all histories therefore do not encode these relative closed-trace signs.

## 2. Exact entrywise lift and center-residual phase

Use the real adjoint Taylor polynomial of TRACE1703 §2, of degree \(s_N=\lceil64\tau N\rceil\) in the finite support commutator generator. Every real base phase changes its norm bound by no factor, so throughout real tori
\[
  \|Q(s)-Q^{\rm cut}(s)\|\le\epsilon_N,\quad
  \|Q^{\rm cut}(s)\|\le1+\epsilon_N .
\]
The unchanged integer support has \(\|w\|_\infty\le9\), hence a nonzero cut matrix element between \(d,d'\) has a possible raw innovation \(u\in\mathbb Z^2\) with
\(d'-Td=u\bmod N,\ \|u\|_\infty\le J_c=9s_N\le585\tau N\).
Each Taylor monomial has phase \(e(u\cdot s)\) where u is its **net total raw Fourier innovation**, since repeated ordinary commutator coefficients multiply their base phases and the bare factor transports \(d\) to \(Td\) first. All ordinary alias signs are unchanged. There can be at most one such u for any given endpoint pair: \(2J_c<N\) eventually. Therefore, whether or not its cut terms cancel, the cut matrix element \(Q^{\rm cut}(s)_{d',d}\) equals \(e(u\cdot s)Q^{\rm cut}(0)_{d',d}\) if a cut innovation exists, and is zero for all s otherwise.

For every given coordinate mask E_j choose integer lifts \(\tilde d\) in a single ordinary label-coordinate ball of radius \(\rho N\) around a fixed real center lift \(b_j\); this is possible because J is an integral isometry of sup balls and \(\rho<1/2\). For any two labels in one mask their chosen lifts differ by at most \(2\rho N\) in sup norm. Each edge of a contemplated branch either admits no cut pairs at all, in which case that cut history is identically zero at every s, or admits at least one pair \((d,d')\) with a possible innovation u. For such an edge choose one such pair once. Define the integer center-residual correction \(q_j\) by
\[
 u=\tilde d'\ -T\tilde d+Nq_j .
\]
No exact-track assumption on selected centers has been made. For any other feasible endpoint pair in these same masks, with u' and lifts \(\tilde f,\tilde f'\), compare the corresponding residual corrections:
\[
 N(q_j-q'_j)=u-u'-(\tilde d'-\tilde f')+
                                  T(\tilde d-\tilde f).
\]
Its sup norm is at most \(2J_c+2\rho N(1+\|T\|_{\infty\to\infty})
\le(1170\tau+16\rho)N<N\).
The left side is an integer multiple of N, so is zero. A single \(q_j\) works **simultaneously for all endpoint pairs in the edge**, regardless of holes in the masks. Infeasible pairs never contribute. The uniformity over centers does not require the centers actually shadow a real orbit; the only necessary condition is a feasible cut edge. The two exact endpoint lifts also control the integer residual, not only its residue modulo N.

For any mask E_j define \(\mathscr D_j(s)\) diagonally on its ordinary Weyl coordinates by \(W_d\mapsto e(\tilde d\cdot s)W_d\), and extend by identity on its orthogonal complement. It is unitary and commutes with P_j and with the scalar projector. We have the exact cut edge equality
\[
 P_{j+1} Q^{\rm cut}(s_j)P_j=
 e(Nq_j\cdot s_j)\mathscr D_{j+1}(s_j)\,
 P_{j+1}Q^{\rm cut}(0)P_j\,\mathscr D_j(Rs_j)^*.
                                                               \tag{3}
\]
This follows termwise by \(e(u\cdot s_j)=e(Nq_j\cdot s_j)e(\tilde d'\cdot s_j)e(-\tilde d\cdot R s_j)\), with \(R=T^t\). No noninteger Weyl conjugation is manufactured. The diagonal phases depend on the chosen integer lifts, but all edge equalities are exact and agree on every boundary multiplication.

## 3. Telescope and the winding sign on closed words

The actual chronological sequence satisfies \(Rs_j=s_{j-1}\pmod{\mathbb Z^2}\) for \(j\ge1\). Because the \(\tilde d\)'s are integers, each pair of adjacent diagonal gauges in (3) cancels **exactly** at the shared mask. Thus
\[
  V_x^{\rm cut}=
  \Theta\,\mathscr D_m(s_{m-1})V_0^{\rm cut}
                  \mathscr D_0(Rs_0)^*,\qquad
  \Theta=\prod_{j<m}e(Nq_j\cdot s_j).
\]
For a branch with any infeasible cut edge both sides are zero and this equality may be read with arbitrary \(\Theta,D_\pm\). True vs cut operator norm difference for either branch is at most \(m\epsilon_N(1+\epsilon_N)^m\) by telescoping the m factors, true factors being contractions. Unit scalar and endpoint gauges preserve these norms, proving (1). Singular values satisfy the standard absolute 1-Lipschitz bound in operator norm for each ordered singular value (e.g. the variational characterization by subspace extrema). The scalar/traceless restrictions are legitimate because projections, adjoints, and diagonal gauges all reduce these lanes. The actual scalar acts exactly on any E including zero; the integer-lift gauge need not have phase one there but is still unitary on it. No large dimension factor is incurred for the singular-value comparison.

If \(y\) is fixed under R then all \(s_j=y\), and if \(E_m=E_0\) choose identical endpoint integer lifts so that the two boundary gauge operators cancel inside the trace. This gives (2). For any other admissible lift choice inside a single mask, its whole collection of lifts differs by one common vector \(N k_j\) from the first collection (differences of any endpoint pair are bounded by \(4\rho N<N\); the lift-change difference is an integer multiple of N). The edge correction becomes \(q'_j=q_j+Tk_j-k_{j+1}\). At a closed word with identical beginning and end choices \(k_m=k_0\):
\[
 e\left(N\sum_j(q'_j-q_j)\cdot y\right)
      =e\left(N\sum_j k_j\cdot(Ry-y)\right)=1 .
\]
Integer R-fixed condition gives the last identity. At \(y=(1/2,0)\) and odd N, \(\Theta=(-1)^{\sum_j q_{j,1}}\). This exact winding label is attached to the record edges, not to an arbitrary per-history independently assigned random sign. The singleton-traceless branch amplitude is already covered by the same trace formula. At generic x the endpoint gauges differ and one cannot reduce the trace to a scalar parity factor; only the full singular value equality survives.

## 4. Complete coherent decomposition and the precise obstruction

Take any fixed finite partition of the ordinary Weyl labels into narrow masks, e.g. disjoint half-open physical squares of side \(1/1000\), with consistent integer lifts for each cell. Insert them at every date including both endpoints. With \(A_\Gamma^{\rm cut}\) denoting the cut pinned branch corresponding to a sequence of recorded cells \(\Gamma\), ordinary matrix multiplication expands exactly
\[
 (Q^{\rm cut}(0))^m=\sum_\Gamma A_\Gamma^{\rm cut}.
\]
Each branch with distinct first and last cells has trace zero, so the trace sums over *closed* record words. At \(y=(1/2,0)\), exactly the same partition yields by (2)
\[
 \operatorname{Tr}(Q^{\rm cut}(y))^m
       -\operatorname{Tr}(Q^{\rm cut}(0))^m
          =-2\sum_{\Gamma\ {\rm closed},\ \sum q_{j,1}\ {\rm odd}}
                                      \operatorname{Tr} A_\Gamma^{\rm cut}.
                                                               \tag{4}
\]
The fully compatible half translation changes the exact pinned half-character trace, not individual history norms. Equation (4) retains every branch scalar; there is no absolute-value sum. For the uncut literal squared traces, replacing the whole propagator powers (not summing individual branch norm errors) yields the uniform total error \(2N^2m\epsilon_N(1+\epsilon_N)^m\), since \(\operatorname{Tr}Q(s)^m=|\operatorname{Tr}U(s)^m|^2\) in the unnormalized End trace. If we subsequently remove coherent signed shadow families by TRACE1701–1702, the residual half-character sign problem is still a full coherently summed complement. One cannot infer that the odd subtotal is small merely because each compressed branch is small; (1) shows that the entire family of singular values of all narrow mask histories cannot record the particular winding sign at all.

The separately audited half-character-deck-rigidity proof establishes exact nonidentical actual translated pinned trace intensities for each nonresonant canonical clock at literal nonzero algebraic \(\beta=N\tau\), as well as nonzero missing signed parity sectors for the exact canonical weighted sum. These exact nonidentities together with (1) and (4) are an additional structural obstruction: complete data about branch singular spectra at exponentially small tolerance cannot by itself reconstruct even those exact finite differences. It is not a quantitative lower bound on the difference of the asymptotic pinned observables: the nonidentities could in principle be much smaller than the cut error or tend to zero. No claim is made that the sign subtotal in (4) is itself nonzero at every cutoff, or that a full infinite-precision list of *uncut* singular values is exactly equal across distinct twists. The cut singular values are exactly equal; the uncut ones are proven equal only to the stated exponential error.

This obstruction goes beyond recorded min-entropy because it identifies the exact missing relative gauge information in each arbitrary narrow history. It does not duplicate the earlier dyadic deck-law indistinguishability theorem (which does not concern arbitrary-mask singular spectra), nor the true-track Fourier-relift proof of TRACE1701 (in which the center follows T and no residual q_j is needed). Additional genuinely signed phase-sensitive structure of the physical symbol is required to estimate the full pinned \(V_N\). The present comparison says precisely what a norm-only strategy loses; it does not refute BGS or give an asymptotic nonuniversality example.
