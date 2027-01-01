# Actual quantitative stationary intensity rank distribution, and a sharp countermechanism to inferring a Haar-scale lower spread from exact rank and flat powers

**Scope.** The actual unheated zero-boundary $U_N=e^{iN10^{-80}A_N}M_N$ has the fixed-power plane-comb entry estimate of TRACE433, and now the exact full physical position intensity rank (root theorem 2fb0924f). We prove a uniform quantitative *upper* singular-rank distribution for the stationary intensity Gram. We then construct a nonnative comparator obeying even the same all-power entrybound, full diagonal rank at all distinct signed clocks, all exact projective nonresonances and coordinate cyclicity, yet with arbitrarily small centered Gram. Thus a Haar-scale lower spread cannot be extracted from these qualitative and short-time inputs alone. There is no actual native Gram lower bound or BGS closure here.

## 1. Uniform upper rank distribution in the true stationary sector

Let $U_N$ have any orthonormal eigenbasis and write $M_{xi}=|u_i(x)|^2$, $B=MM^T$, $B_c=B-J$, $J=\mathbf1\mathbf1^T/N$. Work on the traceless coordinate diagonal space as a subspace of the full physical pair Hilbert space, and distinguish $W=U_N\otimes\bar U_N$ from the matrix of nonnegative transition entries. By exact native simple eigenphases, the stationary pair projection compressed to that traceless subspace equals $B_c|_{\mathbf1^\perp}$; for a nonsimple spectrum the positive stationary spectral operator would dominate $B_c$ and the upper argument below would still apply to this smaller Gram. Let $\beta_1\ge\cdots\ge\beta_{N-1}>0$ be its centered eigenvalues for the actual map (positivity at every finite level is the new full-rank theorem).

For integer $T\ge1$, the normalized Fejér operator
\[
 \mathcal F_T(W)=T^{-2}\left(\sum_{a=0}^{T-1}W^a\right)
                        \left(\sum_{a=0}^{T-1}W^a\right)^*
\]
is positive and dominates the stationary spectral projection, since its scalar values on the unit circle are nonnegative and equal one at 1. Denote $A_j=(|(U_N^j)_{xy}|^2)_{x,y}$, $A_j^c=A_j-J$. Each $A_j$ is doubly stochastic and is exactly the coincidence compression of $W^j$; negative powers give its transpose. Therefore
\[
 B_c|_{\mathbf1^\perp}\preceq T^{-1}(I+H_T),\qquad
 H_T=\sum_{j=1}^{T-1}(1-j/T)(A_j^c+(A_j^c)^T)|_{\mathbf1^\perp} .
\]
All HS norms are ordinary. From the actual plane-comb bound $|(U_N^j)_{xy}|\le C_0^j/\sqrt N$ (one threshold in N valid for every positive j), unitarity, and the removed constant block,
\[
 \|A_j^c\|_{HS}^2=\sum_{x,y}|(U_N^j)_{xy}|^4-1\le C_0^{2j},
 \qquad \|H_T\|_{HS}\le 2C_0^T                                   \tag{1}
\]
after harmless enlargement to $C_0\ge2$. The real symmetric $H_T$ need not be positive. Its kth decreasing eigenvalue is at most $\|H_T\|_{HS}/\sqrt k$ (trivial if it is negative). Minmax gives
\[
 \beta_k\le\frac1T+\frac{2C_0^T}{T\sqrt k} .                    \tag{2}
\]
For $k$ large choose $T=\lfloor\log k/(4\log C_0)\rfloor$, then $C_0^T\le k^{1/4}$, and for small k use $\beta_k\le1$ (doubly stochastic contraction). This yields an actual dimension-independent estimate
\[
                0<\beta_k\le \frac{C_*}{1+\log k},\qquad 1\le k<N .                        \tag{3}
\]
Thus the count of centered stationary channel-overlap eigenvalues at any fixed threshold $\eta>0$ is bounded independently of N by $\exp(C_*/\eta)$, and for any fixed $\epsilon>0$ all but at most $N^\epsilon$ centered values lie below $C_\epsilon/\log N$. This is a genuine singular-rank distribution estimate for the actual intensity Gram, with exact finite positivity coming from the new algebraic theorem. The sum of the eigenvalues is consequently $O(N/\log N)$ (split k at $\sqrt N$) and the analogous sum of squares is $O(N/\log^2 N)$. It is much weaker than Haar-scale trace $\asymp1$ and square trace $\asymp1/N$; no lower at scale $1/N$ is implied. The rank distribution is compact in this upper counting sense, not an assertion of convergence of the moving eigenspaces or a common Hilbert-space representation across dimensions.

## 2. A nonnative exact-rank, all-power-flat comparator with an arbitrarily tiny centered Gram

Fix any positive sequence $\varepsilon_N$, as small as desired, on $N=41^n$ (or all odd N). There exist unitary matrices $V_N$ with simple projectively nonresonant eigenphases, each physical coordinate cyclic, and the following simultaneous properties:

* For all positive integer $m$, every position entry of $V_N^m$ has magnitude $\le3^m/\sqrt N$. Thus normalized trace and each physical diagonal entry satisfy the same kind of full fixed-power and logarithmic-window cap as the native input.
* The exact intensity matrix in the physical coordinate basis is invertible. Every N distinct signed-clock diagonal-profile matrix is invertible. The determinant phase is algebraic and the only algebraic integer monomials of the eigenvalues are the constant exponent vectors, just as in the actual project's phase-rigidity statement.
* The positive centered Gram satisfies $\operatorname{Tr}B_c\le\varepsilon_N$, hence every centered eigenvalue is at most $\varepsilon_N$. In particular no positive fraction of them need lie above c/N even when exact rank is N−1.

**Construction.** Let $F_N$ be the exact unitary discrete Fourier matrix and $V_N^0=F_N\operatorname{diag}(e_N(i^2))_{i=0}^{N-1}F_N^*$. A position entry of its mth power is $N^{-1}\sum_i e_N(mi^2+\ell i)$. Squaring the Gauss sum and putting $d=i-j$ gives $\sum_d e_N(md^2+\ell d)\sum_j e_N(2mdj)$; its modulus is bounded by $N\gcd(2m,N)=N\gcd(m,N)$ for odd N. Consequently every power entry is bounded by $\sqrt{\gcd(m,N)}/\sqrt N\le\sqrt m/\sqrt N$ with no assumption that m is a unit. The eigenbasis is exactly flat, but its eigenphases need not be simple.

Perturb the diagonal phase list by arbitrarily small real phase changes whose total is zero to preserve the algebraic determinant. On that determinant hyperplane, exclude every nonconstant integer monomial attaining an algebraic nonzero value: each is a nonconstant character on the fixed-product torus, so its level set has zero measure; there are only countably many exceptions. Also exclude the vanishing of every generalized Vandermonde determinant on N distinct integer clocks. Each is a nonzero Laurent polynomial on the determinant-fixed torus, since its distinct monomial exponent vectors are permutations of the distinct clocks and any difference of two of them has sum zero, and hence is not a nonzero constant vector. It cannot vanish identically on the torus. Thus the complement is dense and full relative measure, so phases meeting every exact condition exist arbitrarily close to the original list. These phases have simple spectrum and exactly distinct offdiagonal ordered gaps, without assuming independent random phases in the resulting comparator.

Perturb the eigenbasis Fourier matrix arbitrarily slightly to a unitary $F'$ with invertible intensity and no zero entry. The determinant of its intensity matrix is a real analytic function on the connected unitary group, nonzero at the identity, so its zero set has no interior; the coordinate entry zeros also have no interior. Their finite excluded union has a dense complement. The original flat intensity is $J$, so continuous dependence permits $\||F'|^2-J\|_{HS}^2\le\varepsilon_N$ by making the perturbation sufficiently small, still with invertible intensity. This quantity is exactly $\operatorname{Tr}B_c$ (because the intensities have row/column sums one). All eigenvectors then have all coordinates nonzero. The diagonal observation array factors into this invertible intensity and the chosen generalized Vandermonde, so all signed-clock conditions follow.

Finally choose both perturbations so that $\|V_N-V_N^0\|\le1/\sqrt N$ (and also meet the much smaller intensity and phase tolerances). Telescoping powers of two unitaries gives $\|V_N^m-(V_N^0)^m\|\le m/\sqrt N$; hence entry modulus $\le(\sqrt m+m)/\sqrt N\le3^m/\sqrt N$ simultaneously for every m. This proves the claimed all-power majorant, not merely a fixed-m limit. Both native and comparator keep the chosen unitary unchanged over all dates; no random redraw or time dynamics was inserted in the comparison. The comparator is not the literal kick quantization and is not claimed to model it.

## 3. Consequence for the actual full-contact problem

The full native detector is cyclic of exact inner degree N², with Kac mean kN at every coherent echo power. The deterministic stationary lower bound in the Haar compact-contact theorem 19780c0c needs a fraction of overlap eigenvalues at least c/N. The comparator above satisfies the same exact stationary rank, phase nonresonance, algebraic-determinant constraint, all signed diagonal-time independence, coordinate cyclicity, and all-power entrybound, but can have $\beta_k=o(N^{-D})$ for *any* predetermined D, or faster. Therefore one must use quantitative information about the specific physical matrix (beyond these proved structural inputs) to show a Haar-scale stationary floor or classify its absence. In particular exact positivity of all native singular values at every fixed level does not make the fixed-N Abel limit uniform in N. The full coincidence rank theorem remains important as an exact lossless scattering topology, and (3) gives its universal upper compactness constraint, but neither proves the missing native signed contact-band value or $J_2$.
