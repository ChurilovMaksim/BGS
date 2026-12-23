# Cross-hopping logarithmic spectral matrix-element laws

**Claim:** `BGS-TRACE-1117`.

Use the full ordinary-midpoint physical \(U_N(\phi)=K_N(\phi)M_N\), \(\tau=10^{-80}\), zero characteristic at \(N=41^n\). The hopping-angle family varies only the existing constant phase of the nearest-neighbor bond (equivalently momentum translate \(g_\phi\)); the actual angle is \(\phi_0\). Underlying same-angle estimates and their exact quantization are those in *Logarithmic-clock quantum Weyl-color mixing via analytic leaf contact*. This note proves a uniform short **cross-angle** theorem and its positive two-energy kernel.  No Pell asymptotic or full return estimate is asserted.

## 1. Mixed analytic leaf-contact remains quantitative for two nearby angles

Fix \(\eta_0>0\). There is a fixed interval \(J\ni\phi_0\) and constants \(C,\alpha,c,\gamma>0\) such that uniformly for \(\phi,\psi\in J\), Weyl translations \(a,b\) with \(|a|\ge\eta_0\) in centered physical units, and signed clocks
\[
  0<|r|+|s|\le H=\lfloor c\log N\rfloor,
\]
\[
   \left|\mathrm{tr}_N\!\left(W_a^*U_N(\phi)^r W_b U_N(\psi)^{-s}\right)\right|
       \le C N^{-\gamma}.
\tag{1}
\]
The bound does not require the two angles to be separated. It is not a two-long-clock estimate.

Here are the additional justifications over the same-angle theorem. The complex cone-graph construction of that note is uniform for angles in a small fixed interval, because the derivatives of the analytic map and its inverse vary continuously while the invariant cone, longitudinal inverse and graph contraction have strict fixed margins. Its genuine stable/unstable leaf graph families vary jointly continuously in the base and angle in fixed \(C^K\) on smaller discs, for each fixed K: truncate the backward or forward graph construction at finite depth, use continuous finite iterates, and make the uniformly contractive discarded tail arbitrarily small. Cauchy estimates transfer sup approximation on the common complex disc to C^K on the smaller one. The Lipschitz real foliation boxes remain bi-Lipschitz with common bounds by the same strict slope-transform contraction.

At the literal pair \((\phi_0,\phi_0)\), the translated-vs-native leaf comparison for \(|a|\ge\eta_0\) has finite-order lower bound \(\max_{j\le K}|D^{(j)}|\ge\epsilon_*\) on a compact local graph family ([same-angle theorem, §2](native_log_clock_torsion_color_analytic_leaf_contact.md)). By the just-proved joint continuity and compactness, comparing a translated \(G_\psi\) leaf with a \(G_\phi\) leaf still gives \(\epsilon_*/2\) for the *same* finite K on shrinking J. This applies to either stable or unstable leaves, and to graphs perturbed sufficiently little in C^K. It does not claim leaf noncoincidence for arbitrary far-apart hopping phases.

The real displacement sublevel estimate to prove is
\[
 \operatorname{area}\{y:d(G_\phi^r(y+b),\,G_\psi^s(y)+a)\le\delta\}
      \le C e^{C(|r|+|s|)}\delta^\alpha .
\tag{2}
\]
For \(|r|\) sufficiently large, put the input y on a \(G_\psi\) leaf of the appropriate sign (unstable if r positive, stable if negative). The right image remains a translate of a genuine \(G_\psi\) leaf. The left input, after b, is a translated \(G_\psi\) leaf, hence an analytic graph in the common cone of both systems. The centered graph transform for \(G_\phi\), in the corresponding time direction, makes its image C^K-close to the actual \(G_\phi\) leaf through its image center, with uniform exponentially small error in \(|r|\). Subdivide and compare at common longitudinal coordinates exactly as in the same-angle proof; the right image longitudinal derivative may contract by at most \(C e^{C|s|}\), and the number of small paired image charts grows at most \(C e^{C(|r|+|s|)}\). The uniform finite-jet lower bound gives a one-dimensional \(O(\delta^{1/K})\) sublevel in each chart; bounded foliation coordinates and area yield (2). For \(|s|\) large and \(|r|\) bounded, swap sides and reparametrize by \(y\mapsto y+b\) to make the large clock the first one; the output shift is now \(-a\), still macroscopic. For the finite remaining \(r,s\), distinct exponents have different homology actions \(S^r,S^s\); equal nonzero exponents have nonidentity translated maps at \((\phi_0,\phi_0)\) by the earlier exact mixed nonconjugacy, uniformly on the compact translations. Nonidentity persists as \(\phi,\psi\) vary in sufficiently small J by continuity of this strictly positive minimum of the sup displacement. The fixed finite analytic sublevel bound on this compact family completes (2).

The finite-derivative quantum trace partition applies to \(T_{-a}F_\phi^r T_b F_\psi^{-s}\), after the area-preserving change \(x=F_\psi^s y\); semiclassical remainders for the fixed analytic Hamiltonians and the exact cat/Weyl operators grow at most exponentially in \(|r|+|s|\), uniformly on J. Insert (2) in the same mesh \(N^{-1/40}\) trace estimate as the same-angle theorem and choose c smaller. This proves (1).

## 2. Positive log-scale two-energy matrix-element law, including different angles

For eigenbases of \(U_N(\phi),U_N(\psi)\), and a normalized HS operator \(X\) in the span of at most \(K_N\le N^{\gamma/4}\) distinct Weyls with physical translations \(\ge\eta_0\), put
\[
 \mu_X^{\phi,\psi}
 =\frac1N\sum_{i,j}
       |\langle\psi_i^\phi,X\psi_j^\psi\rangle|^2
       \delta_{(\theta_i^\phi,\theta_j^\psi)}.
\]
It is a positive probability. Its short two-frequency moments are \(\mathrm{tr}_N(X^* U_\phi^r X U_\psi^{-s})\), hence for \((r,s)\ne(0,0)\), \(|r|+|s|\le H\), bounded by \(C K_N N^{-\gamma}\) using the \(\ell^1\) norm \(\le\sqrt{K_N}\) of the Weyl coefficient vector. Thus uniformly for every pair of arcs \(I,J\) of normalized Haar lengths \(\alpha_I,\alpha_J\),
\[
 \left|\mu_X^{\phi,\psi}(I\times J)-\alpha_I\alpha_J\right|
 \le C\big((\alpha_I+\alpha_J)/H+H^{-2}+H^2K_N N^{-\gamma}\big).
\tag{3}
\]
In particular the macro-color matrix-element measure has a joint two-angle log-scale local law, including between distinct actual kick phases. In contrast a one-clock conjugation statement only probes the phase-difference marginal. This is not microscopic counts and does not apply to the unmarked identity X.

Proof of (3): first use nonnegative degree \(O(H)\) fixed-corridor Fejér majorants of each arc, with mean \(\le C(\alpha+1/H)\) and coefficients bounded by that mean. Their product and the moment estimate give the positive rectangular upper \(\mu_X(I\times J)\le C(\alpha_I+1/H)(\alpha_J+1/H)\). This holds uniformly also for tiny arcs and degenerate endpoint intervals. Replace each indicator by convolution with the probability Jackson kernel \(J_h=C_h|\sum_{j=0}^{h-1}e^{ijt}|^4\), \(h=\lfloor H/8\rfloor\), whose degree is \(\le2h\). Its pointwise indicator error at distance t from the nearest endpoint is at most \(C\min(1,(h t)^{-3})\). Partition each endpoint neighborhood into strips of width \(1/h\), sum this error under the rectangular upper, using decay \(\sum_{j\ge0}(1+j)^{-3}<\infty\). For the product estimate use \(|f g-\widetilde f\widetilde g|\le |f-\widetilde f|g+\widetilde f |g-\widetilde g|\) and \(\widetilde f\le f+|f-\widetilde f|\); the double boundary error costs \(O(H^{-2})\). The smoothed expected value is the product of means up to the summed polynomial moment error \(O(H^2 K_N N^{-\gamma})\). This proves (3).

A complementary same-angle Bessel consequence is a **two-dimensional** logarithmic frame. For \(0\le r,s<h\le\lfloor H/2\rfloor\), fixed macroscopic Weyls \(b\in S\) with \(|S|\le N^{\gamma/4}\), the family \(U_\phi^rW_bU_\phi^{-s}\) has normalized HS Gram op norm \(1+o(1)\), by (1) at \(\phi=\psi\) and zero-clock Weyl orthogonality. Consequently for every HS-unit \(Y\),
\[
 \sum_{r,s,b}\big|\mathrm{tr}_N(W_b^* U_\phi^{-r}Y U_\phi^s)\big|^2\le1+o(1).
\tag{4}
\]
Choosing \(Y=U_\phi^m\) makes a lag \(s-r\) repeat \(\asymp H\) times on the central half of the difference window, hence the long marked Fourier energy on each such H-block is \(O(H^{-1})\), uniformly in its initial long clock, and \(O(N/H^2)\) when summed over a fixed Heisenberg band. This improves the trivial sum of the \(O(H^{-1})\) pointwise squared marked bounds. It still is nowhere near small enough for a fixed-color correction summed over \(\asymp N\) clocks, and contains no unmarked \(q_T\).


## 3. Polynomial growing conductors on each fixed map

For a single member of the open class of [TRACE-1116](native_relative_leaf_contact_growing_conductor.md), even both translations may shrink at the stated polynomial scale. Choose a set of nonzero Weyl labels in a torsion group of depth \(d\le \min(1/100,\gamma/4,1/4)n\); all nonzero shifts have size at least \(N^{-1/100}\). Its cardinality is at most \(k=p^{2d}\le N^{\gamma/2}\). In (3), take \(X\) to be any normalized Hilbert--Schmidt operator in this span; the same short-frequency estimate gives error \(O(H^2 k N^{-\gamma})\), power-small uniformly. The rectangular estimate is therefore effective at logarithmic resolution, with relative comparison only when both angular lengths are much larger than \(1/H\). At widths comparable with \(1/H\) the error can be comparable with the Haar product. Equation (4) follows for this entire growing set because the off-diagonal Gram norm is \(O(h^2 k N^{-\gamma})=o(1)\). In particular over any consecutive \(H\)-clock block, the **total** squared marked traces over all these characters are \(O(1/H)\); over a fixed Heisenberg band their sum is \(O(N/H^2)\). The identity label is not included. Unlike the same-map estimate, the cross-hopping result in (1) is only asserted for macroscopic output shifts at a fixed lower bound. Near but different symbols may have additional conjugacies, so a shrinking-shift mixed-parameter estimate has not been assumed.
