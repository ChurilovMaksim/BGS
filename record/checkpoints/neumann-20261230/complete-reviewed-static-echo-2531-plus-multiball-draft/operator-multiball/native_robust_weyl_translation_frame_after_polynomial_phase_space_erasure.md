# A uniform Weyl frame after polynomially many adversarial spatial erasures, for every native Floquet eigenstate and every probe

This result is on the original zero-characteristic literal tower \(N=41^n\to\infty\), \(\tau=10^{-80}\), exactly as in the actual finite small-log Husimi entropy theorem TRACE1109. There is no temporal randomization, high-pass noise, measurement or simplicity hypothesis. For physical torus labels put
\[
 u_N(d)=\min_z|d+Nz|,\qquad \rho_N(R)=\max\{N^{-1/2},R/N\}.
\]
There are native constants \(c,\alpha,a>0\) such that at every sufficiently large tower level, for **every** fixed-map Floquet unit eigenvector \(\phi\), **every** unit vector \(\psi\) (not required to be an eigenvector), every \(0\le R\le aN\), and every union \(S\) of at most \(\rho_N(R)^{-\alpha}\) modular radius-\(R\) balls with completely arbitrary centers,
\[
 {1\over N}\sum_{d\notin S} |\langle\phi,W_d\psi\rangle|^2\ \ge\ c . \tag{1}
\]
Centers and the entire library may be selected after seeing the states. Equivalently, on the full one-body Hilbert space, for every density matrix \(\sigma\) commuting with the literal Floquet unitary,
\[
 {1\over N}\sum_{d\notin S}W_d^*\sigma W_d\ \succeq\ cI .            \tag{2}
\]
The complete Weyl frame is exactly \(I\) under this normalization. In particular at \(R=N^{1-\gamma}\), fixed \(0<\gamma<1/2\), one may erase \(N^{\alpha\gamma}\) arbitrary near-macroscopic balls and still have a positive, system-uniform lower frame bound against every physical probe. The corresponding microscopic-radius consequence below the Gaussian width saturates at \(M=N^{\alpha/2}\); no sharp exponent is claimed. Finite entropy gives stronger multi-center conclusions here than a single pure-state variance estimate. This result is for eigenstates/invariant density matrices; it does not assert (2) for arbitrary time-dependent noninvariant states or any BGS level statistics.

## 1. Discrete and ordinary physical Husimi soft-word entropy

Let \(g_N\) be the actual normalized periodized round Gaussian on the zero-characteristic fiber, and let
\[
 \mu^g_\phi(d)=N^{-1}|\langle\phi,W_d g_N\rangle|^2 .
\]
This is a probability on finite labels by Weyl orthogonality. Identify the labels with the ordinary physical phase torus by the fixed symplectic quarter-turn/sign \(d/N\mapsto x_d\) so the Fourier character of \(W_k\) is \(e^{2\pi i kx_d}\) in the expectation below. This map preserves ball radii. For every smooth periodic test \(b\),
\[
 \left|\sum_d b(x_d)\mu^g_\phi(d)
                  -\langle\phi,\operatorname{Op}_N(b)\phi\rangle\right|
 \le {C\over N}\sum_{k\in\mathbb Z^2}(1+|k|)^2|\widehat b(k)| .    \tag{3}
\]
Indeed set \(m_\phi(k)=\langle\phi,W_k\phi\rangle\) with ordinary midpoint \(W_k\). Expanding the rank-one projector in the orthogonal Weyl basis, the Fourier moment of \(\mu^g_\phi\) at \(k\) is \(m_\phi(k)\overline{m_g(k)}\). Both phases change together at folds; for high unreduced \(k\) compare by the trivial bound two. On \(|k|\le N/4\) the ordinary Gaussian ambiguity is \(m_g(k)=e^{-\pi |k|^2/(2N)}+O(e^{-cN})\). For completeness, on the position lattice use \(g(j)\propto\sum_{l\in\mathbb Z} e^{-\pi(j+lN)^2/N}\); combining the two factors in \(\langle g,W_{(u,v)}g\rangle\) by completing the square gives \(e^{-\pi (v+lN)^2/(2N)}\) times a one-dimensional Fourier transform of a Gaussian of exponent \(2\pi/N\). Poisson summation supplies \(e^{-\pi (u+tN)^2/(2N)}\) with unit phases, and the centered \(l=t=0\) term has phase one in the midpoint gauge. The other terms and normalization error are exponentially small on this cell. This gives (3) after using \(1-e^{-x}\le x\); on the discarded labels \((1+|k|)^2/N\ge1\). The estimate is independent of the tested state.

TRACE1109 proves for every fixed fine smooth square partition \(\pi_i=f_i^2\) with \(\sum_i\pi_i=1\), including any fixed finite translated library, the entropy of the physical soft word
\[
 p(w)=\int\prod_{j=0}^{q-1}\pi_{w_j}(F^j x)\,d\mu_\phi(x)
\]
is \(\ge b q\) for \(1\le q\le c_0\log N\), uniformly over all exact literal eigenstates, for continuous positive torus Husimi \(\mu_\phi\); \(b>0\) is independent of the boundary smoothing of this fixed spatial resolution. The *same* lower bound up to reducing \(b,c_0\) holds with the finite probability \(\mu_\phi^g\). Here is the full finite-family cost. For each of the \(K^q\) word symbols \(b_w\), fixed-order derivative product bounds and \(\|F^j\|_{C^u}\le C_u e^{C_u j}\) give \(\sum(1+|k|)^2|\widehat b_w(k)|\le C e^{Cq}\), using a fixed order \(u\) sufficiently large in dimension two. Differentiate the product at most \(u\) times, leaving all undifferentiated factors bounded by one; there are \(O((1+q)^u)\) choices and at most \(u\) differentiated factors. Equation (3) thus compares the discrete word expectations to the ordinary Weyl expectations within \(C e^{Cq}/N\) per word. The same comparison for the continuous Gaussian Husimi word is the anti-Wick/Weyl estimate used in TRACE1109 in passing to soft words: ordinary Gaussian smoothing of the test has Fourier damping \(1+O(|k|^2/N)\) on the low modes and bounded tails, or the fixed-seminorm AW/Weyl bound there applies with these derivative costs. Thus the two **entire** probability vectors have total variation \(O(K^qe^{Cq}/N)=O(N^{-\eta})\) after reducing \(c_0\). Finite entropy continuity \( |\Delta H|\le h_2(\epsilon)+\epsilon q\log K\) transfers the stated positive lower bound. This transfer does not identify a discrete sampling measure with the continuous one pointwise.

## 2. Positive word entropy rules out every small covering library

Fix once for all a sufficiently fine square grid with \(K\) labels as in TRACE1109. Use a fixed finite set of \(M_0\) translations, with distinct horizontal and vertical offsets spaced evenly modulo their respective grid sides. For a sufficiently narrow fixed thickness \(w_0>0\), the vertically enlarged grid-edge strips are pairwise disjoint across these translations, and so are the horizontal ones. For each translate choose its smooth nonnegative square partition equal to the single hard letter outside the inner portion of its strips; enlarging the strips by \(w_0\) keeps the above bounded overlap. The entropy constant \(b\) from TRACE1109 can be chosen independently of making this boundary smoothing narrower, whereas \(c_0,N_0\) may subsequently deteriorate. Choose \(M_0\) so large and fixed that \(p_*=2/M_0\) satisfies \(h_2(2p_*)+2p_*\log(K-1)<b/4\), where \(b\) is a lower rate valid after the transfer. Summing membership indicators over these grids at any given point gives at most two.

Let \(X\) be sampled from the finite probability \(\mu_\phi^g\) in physical coordinates. For the chosen word length \(q\), averaging the indicator of the enlarged boundary over translates and dates \(F^j X,\ 0\le j<q\), gives a grid for which the **average** boundary-hit probability over its dates is at most \(p_*\). No claim that all grids or every single date have small boundary mass is needed; no invariance of the finite Husimi measure is presumed. The entropy lower bound holds for this grid because it holds uniformly for the entire fixed library. Conditional on \(X=x\), independently draw soft letters from \(\pi_i(F^j x)\), which gives precisely the tested soft-word distribution.

Take an arbitrary union of \(M\) spatial balls of radius \(r\). Set \(q=\lfloor\kappa\log(1/\rho_N)\rfloor\), using \(\rho_N=\rho_N(R)\) above, and allow \(r\le C_g\rho_N\) for any one **fixed** \(C_g\) (chosen in the next section). Choose \(\kappa\) small so \(q\le c_0\log N\) and \({\rm Lip}(F)^q r\le w_0/2\) for all sufficiently small \(\rho_N\); this follows from \(\rho_N\ge N^{-1/2}\) and \(\kappa\log\max(2,\operatorname{Lip}F)<1/2\). The constant upper cutoff \(a\) will ensure \(\rho_N\) is this small, and \(q\) exceeds a sufficiently large fixed \(q_0\).

If \(X\) lies in the union, store its first covering-ball index; otherwise store a special index. This has entropy at most \(\log(M+1)\). From the index predict at each date the hard orbit letter of that ball's center, with an arbitrary prediction at the special index. On the covered event \(F^j X\) and the corresponding center's \(j\)-iterate are within \(w_0/2\). At dates outside the enlarged boundary they have the identical hard letter and the soft outcome equals it with probability one. If the uncovered mass is \(\delta\), the averaged error probability in these predictions is thus at most \(\delta+p_*\). Conditional entropy for each letter given the stored index is at most \(h_2(e_j)+e_j\log(K-1)\) by Fano's elementary error-indicator bound. By the chain rule, sum this over dates, then use concavity. In the case \(\delta\le p_*\), the function is increasing on the relevant small range, so
\[
 bq\le H(\mathrm{word})\le\log(M+1)+
                  q[h_2(2p_*)+2p_*\log(K-1)] .
\]
For \(M\le \rho_N^{-\alpha}\) with \(\alpha>0\) sufficiently small relative to \(b\kappa\), the first term is at most \(bq/2\) after increasing \(q_0\). Contradiction. Consequently the discrete native eigenstate Husimi measure assigns at most \(1-p_*\) to *every* such ball library, translated arbitrarily. This is a covering bound, not an assertion that individual Planck cells are equidistributed.

## 3. Exact discrete symplectic Fourier identity converts the covering bound into a full frame

For unit \(\phi,\psi\) let \(\nu_{\phi,\psi}(d)=|\langle\phi,W_d\psi\rangle|^2/N\), \(\mu_\phi=\nu_{\phi,g}\), \(\kappa_g=\nu_{g,g}\), and \(\check\mu(A)=\mu(-A)\). With the character \(\chi_k(d)\) fixed by \(W_d W_k W_d^*=\chi_k(d)W_k\), use \(\widehat\nu(k)=\sum_d\overline{\chi_k(d)}\nu(d)\). Direct finite projector expansion gives \(\widehat{\nu_{\phi,\psi}}(k)=m_\phi(k)\overline{m_\psi(k)}\) and \(\widehat\kappa_g(k)=|m_g(k)|^2\). In particular all these measures have mass one and the **exact** identity is
\[
 \nu_{\phi,\psi}*\kappa_g=\mu_\phi*\check\mu_\psi .                 \tag{4}
\]
It is the smoothed ambiguity distribution, not the raw \(\nu\), that is the convolution of the two Husimis. Any fixed physical quarter-turn/sign used above commutes with convolution and preserves the balls.

By the actual periodized Gaussian estimate from §1, extended by bounding the absolute Gaussian replicas on the centered cell, \(\kappa_g\{u_N(d)>D\sqrt N\}\le C e^{-cD^2}\) for \(D\ge1\) fixed and large \(N\); its density is bounded by \(C N^{-1}e^{-c u_N(d)^2/N}\), with harmless neighboring replicas at the boundary. Choose \(D\) so that this tail is below \(p_*/4\), then use the fixed \(C_g=1+D\) and correspondingly small \(a\) in §2. If \(\nu_{\phi,\psi}(S)>1-p_*/2\), its convolution with \(\kappa_g\) assigns more than \(1-p_*\) to \(S'\), the same \(M\) balls enlarged to \(R+D\sqrt N\). But the right side of (4) assigns at most \(1-p_*\) to \(S'\): it averages \(\mu_\phi\) of translates of \(S'\) against the probability \(\check\mu_\psi\), and each translated library has physical radius at most \(C_g\rho_N\). This proves (1), including arbitrary \(\psi\). Testing all unit \(\psi\) proves (2) first for \(\sigma=|\phi\rangle\langle\phi|\); simultaneous diagonalization of a commuting density and the unitary and convexity then prove it for every specified \(\sigma\). Removing all erasures from (2) gives exactly \(I\) by Weyl twirling. No independence of the erased balls or positivity of a Wigner function was used.

**Direct inputs.** Native finite conditional-on-eigenstate word entropy and fixed-seminorm soft-word quantization comparison TRACE1109, on its own \(41^n\) scope; standard finite Weyl orthogonality and the original periodized round coherent state, with their exact identities verified above. No new external scientific contract: the historical Nonnenmacher input is used only through the already established native finite theorem. The moving single-ball higher-rank operator result 72cd2dc3 is a distinct comparison and is not required for this proof.
