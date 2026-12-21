# Signed chronology tails at bounded and growing lag scales (BGS-TRACE-996)

For the original fixed-strength zero-character map, endpoint projection off the
translation-invariant vectors permits exact signed elimination of words with many
bounded lags, without replacing the hard tube or bounding long words individually.
An explicit position-neutral anisotropic norm makes the classical position bounds
summable. Diagonal quantum transfer permits a slowly growing short cutoff, gives
operator nonconcentration, and reduces the surviving projected chronology to sublinear order.
The remaining chronological families and the full form factor are open.

## Exact compression gaps at bounded clocks

Reorder the four replicas as Hilbert–Schmidt operators on K=C^N ⊗ C^N, W=Ad_(U⊗U). For each unordered pair {i,k}, let E_{ik} be the span of |i,k>, |k,i>, a line if i=k. The physical matching D is the HS conditional expectation onto ⊕ End(E_{ik}). In coordinates it splits orthogonally into the full direct matching D1 plus the crossed matching excluding its all-equal diagonal. Write C_r=D W^r D on ran D, A=U^r, and P_{ia}=|A_{ia}|². Both diagonal blocks of C_r are P⊗P or its compression to ordered unequal pairs. Both off-diagonal blocks are restrictions of the SAME full matrix
 K_(i,k),(a,b)=A_{ia} conjugate(A_{ib}) A_{kb} conjugate(A_{ka})
             = φ_{ik}(a) conjugate(φ_{ik}(b)),
 φ_{ik}(a)=A_{ia} conjugate(A_{ka}).
This can alternatively be checked for the reverse block by adjoint at -r. Column orthogonality gives Σ_{i,k}|φ_{ik}><φ_{ik}|=I_N. Therefore (K K*)_(ik,jl)=|<φ_{ik},φ_{jl}>|² is nonnegative, with row sum ||φ_{ik}||²≤δ_r:=max_{i,a}|A_{ia}|². Schur's row-sum bound for the symmetric positive Gram gives ||K||≤sqrt(δ_r). Restrictions only improve it.

Let J be the constant one-particle projection and ρ_r=||P−J||. Since P is doubly stochastic, the orthogonal tensor splitting into constants and their complement gives ||P⊗P−J⊗J||≤ρ_r. Write I for the physical identity on K, S for its exchange unitary, and Δ_0=Σ_i |i,i><i,i|. The block baseline B_0 from J⊗J and its unequal-pair compression is |I/N><I/N|+(1−1/N)|s_0><s_0| on HS, s_0=(S−Δ_0)/sqrt(N²−N). Thus ||C_r−B_0||≤ρ_r+sqrt(δ_r). Both I and S reduce every equal-arm C_r, including all long clocks: W^r and W^(−r) fix them and D fixes them. P_perp projects off span(I,S); the unit swap direction orthogonal to I is (S−I/N)/sqrt(N²−1). Its overlap square with s_0 is N/(N+1), exactly. Consequently ||P_perp B_0 P_perp||=(1−1/N)/(N+1)<1/N. The exact conclusion is
 ||C_r|_(span(I,S)^perp)|| ≤ ρ_r + sqrt(δ_r) + (N−1)/(N(N+1)).
F annihilates I and S since both are invariant under simultaneous position translation. Long equal-arm C_r remain contractions on the same complement, so endpoint-F compressed products contract by the product of the above short bounds, with arbitrary long EQUAL-arm gaps in between. Arbitrary mixed-arm interior dynamics can move the exchange vector; not covered. The physical mixed terminal E X is outside the chronological product and may be arbitrary bounded.

TRACE-481 gives, at fixed positive r, P within o(1) in operator norm of the sampled classical transition, whose difference from J is ≤5·10^6τ. Entrywise δ_r≤200^(2r)/N, from the stated short-time position estimate. Both hold simultaneously for every r in any fixed finite range 1≤r≤R, with an N threshold depending on R. For every fixed R the complement norm is thus <ε=10^-50 eventually. This is asymptotic, not claimed for moderate finite N where the √δ term is larger.

## Exact resummation by number of short gaps and hard physical terminal

Let S_h denote the h-slot nilpotent shift (here h=8T, T=5N/41), Γ=I+Σ_{r=1}^{h−1} S_h^r⊗C_r the exact causal return matrix. Work on the common span(I,S)^perp in every clock. Its Hermitian part is ≥I/2 by the actual clock Gram identity 2 Re Γ=I+Gram. Split Γ_S=Σ_{r≤R} S_h^r⊗C_r and Γ_L=Γ−Γ_S. For N sufficiently large ||Γ_S||≤Rε, so Re Γ_L≥(1/2−Rε)I and ||Γ_L^-1||≤3 (e.g. R=100, or any fixed R with Rε<1/6 by choosing a tighter ε if available). Exact nilpotent factorization yields
 Γ^-1 = Σ_(k≥0) (−Γ_L^-1 Γ_S)^k Γ_L^-1 .
Each k term resums, with their original signs, exactly all chronological inverse words containing k short factors and any number of interspersed long factors. No truncation in long gaps or word length. Norm of tail k≥L ≤3(3Rε)^L/(1−3Rε). This is signed aggregate control, not an absolute bound on every expanded term. Endpoint constant clock column L_h gives at most h times the inverse tail. Testing with physical bounded X E in the exact hard tube (||X E||≤4, D/F compressions harmless) costs at most 4 rank(F) and retains bound O(h N²(3Rε)^L). Hence at h≈N, even L=ceil(log N) makes the entire signed ≥L-short-return subfamily o(N²) (indeed a large inverse power of N) at literal τ, with all long powers and the hard projector untouched. Unique exact classification by k avoids overlaps. The surviving k=0...L−1 families still include the dense diffuse long-return problem; this does not establish a sign of the physical projected full observable or V_N. No assumption on actual near-degeneracies, boundary phase change, arithmetic, or smoothing.

Explicit normalized bound. Put q=3Rε<1. The trace of the ≥L-short tail, with actual D X E D inserted ONLY AFTER the endpoint-F chronological compression, has absolute value divided by N² at most 24 h q^L/(1−q), using rank(F)≤2N² and ||D X E D||≤4. h=8T=(40/41)N<N; L≥ceil[(1+η) log(N)/|log q|] gives ≤24 N^(−η)/(1−q), and L=ceil(log N) is conservative, e.g. for R=100, ε=10^-50. Full τ and the exact hard projector are unchanged. This direct tail needs no control on intermediate long-block operator norms beyond exact accretivity of Γ_L. The block formula, common reduction and endpoint scope have been verified independently.

## Summable position contraction and reduction to sublinear-order chronology

All statements concern the actual fixed small coupling, with \(F=\kappa_\tau S\) in the reflected coordinates of TRACE-481. No statistical independence in \(r\) or long-time quantum Egorov estimate is assumed.

### A classical gap in a position-neutral anisotropic norm

Set \(c=\sigma=10^{-4}\), and for frequency \(k=(a,b)\) write \(u=(a+b/\sqrt2)/2\), \(v=(a-b/\sqrt2)/2\). Put \(w(k)=\exp(c(|v|-|u|))\), and use the Hilbert norm \(\|f\|_w^2=\sum_k w(k)^2|\widehat f(k)|^2\). In particular \(w(a,0)=1\) for every position frequency. For \(j\) in the integer lattice,
\[
 \frac{w(S^\top j)}{w(j)}\le e^{-c\|j\|_1/4},
 \qquad
 \frac{w(j)}{w(k)}\le e^{c\|j-k\|_1}.
\]
Indeed \(S^\top\) scales \(u,v\) by \(\lambda,\lambda^{-1}\), \(\lambda=3+2\sqrt2\); \(|u|+|v|\ge\|j\|_1/(1+\sqrt2)\), and \((1-\lambda^{-1})/(1+\sqrt2)>1/4\). The second inequality follows from the reverse triangle inequalities. The bare Koopman operator has norm at most \(\exp(-c/4)\) on mean-zero frequencies.

The trigonometric Hamiltonian from TRACE-481 has absolute coefficient sum below 2 and frequencies of \(\ell^1\) norm at most 9; the field uses the factor \(1/(2\pi)\). On the complex coordinate strip of width \(2\sigma\), each field component has magnitude \(\le18 e^{36\pi\sigma}<20\). Hence for real time \(\tau=10^{-80}\), the holomorphic lifted displacement of \(\kappa_\tau\) on the width-\(\sigma\) strip has coordinate sup norm below \(100\tau\); continuation along the real time interval remains strictly in the wider strip. Contour shifting then bounds the \((j,k)\) Fourier entry of \(f\mapsto f\circ\kappa_\tau-f\) by
\[
 2\pi\,100\tau\|k\|_1
 \exp(2\pi\,100\tau\|k\|_1-2\pi\sigma\|j-k\|_1).
\]
Here the Fourier entry is that of \(e_k(\exp(2\pi i k\cdot(\kappa_\tau-\mathrm{id}))-1)\); the estimate uses \(|e^z-1|\le |z|e^{|z|}\).
Prepend the exact permutation \(S^\top\) of output frequencies. Its conjugated weighted entry is bounded by the previous line times \(w(S^\top j)/w(k)\). Using \(\|j\|_1\ge\|k\|_1-\|j-k\|_1\), \(2\pi\,100\tau<c/8\), and \(2\pi\sigma-5c/4>5c\), it is at most
\[
 700\tau \|k\|_1 e^{-c\|k\|_1/8}e^{-5c\|j-k\|_1}.
\]
For either Schur row or column sum, use \(t e^{-ct/8}\le8/c\) and \(\sum_{\ell\in\mathbb Z^2} e^{-5c\|\ell\|_1}\le(1+2/(5c))^2\), giving operator norm \(<9\cdot10^{-66}\). The constant mode is exactly reducing, since area is preserved. Together with \(e^{-c/4}\le1-3c/16\), this proves a contraction by \(q_0=1-1/80000\) on the mean-zero weighted space. This operator is the actual Koopman operator on its common domain with \(L^2\): truncate Fourier series, use convergence in both norms, and identify limits coefficientwise using invariance of \(L^2\). Iteration is valid by induction. Both insertion of position observables and output projection to position frequencies have norm one in the neutral weights. The classical projected position operator therefore has
\[
 \|P_r-J\|\le\min(5\cdot10^6\tau,q_0^r),
\]
where the first bound is the direct distortion of TRACE-481. These bounds are in \(L^2\) operator norm, not a weighted analogue on the position space. Summing below and above \(r=20{,}000{,}000\) shows \(\sum_{r\ge1}\|P_r-J\|<10^{-65}\), since \(q_0^{20{,}000{,}000}\le e^{-250}<2^{-250}\).

### Growing block and hard-terminal chronology

For each fixed \(r\), the exact common-complement fourfold compression bound and TRACE-481 imply
\[
 \limsup_N b_{r,N}\le\|P_r-J\|,\qquad
 b_{r,N}=\|C_{r,N}|_{(I,\mathrm{Swap})^\perp}\|.
\]
For each positive integer \(j\), choose a threshold \(N_j\ge e^{j^2}\), strictly increasing, after which all \(r\le j\) have \(b_{r,N}\le\|P_r-J\|+\min(10^{-61}/j,j^{-2})\). Choose \(R_N=\max\{j:N\ge N_j\}\). Then \(R_N\to\infty\), \(R_N\le\sqrt{\log N}\), and
\[
 \sum_{r\le R_N} b_{r,N}<10^{-60}.
\]
There is no claim of an explicit lower rate for the cutoff. The normalized Fejér majorization consequently gives \(\|F E_W(I)F\|=O(1/R_N)\) uniformly over arcs of angular half-width at most \(1/R_N\), including the exact hard tube. This is operator nonconcentration, not a trace-mass estimate.

Now mark every lag \(r\le R_N\) in the exact causal factorization, rather than a fixed or a separated band. The operator summing those bands has norm \(<10^{-60}\); deleting it preserves accretivity and the exact marked resolvent expansion gives tail at most \(24h(3\cdot10^{-60})^{L}/(1-3\cdot10^{-60})\) after division by \(N^2\), with the original hard terminal. Taking \(L=\lceil\log N\rceil\), the removed signed family is \(o(N^2)\) in raw trace. The remaining histories have fewer than \(L\) marked lags and each unmarked lag \(>R_N\); since the total clock length is \(<h\), their total word length is at most \(L+h/(R_N+1)=o(N)\) for \(h\asymp N\). This is a true reduction of the entire projected chronology to sublinear word order. It does not show that the contribution of the surviving histories is small, prove the complete signed remainder, or identify the CUE limit.

The permitted chronological tuples are at most the number of compositions below the clock horizon with sublinear order, hence \(\exp(o(N))\). A future uniform \(\exp(-cN)\) estimate of a specified part of those tuples would therefore survive absolute recombination. No such uniform estimate of the complete remaining class is asserted.

## Rank saturation for the full, unprojected positional response

The next bound uses the two-dimensional invariant complement as a sensor, without any additional primitive projection at its endpoints. This distinction is essential. On the full positional space the contribution of the reducing span of \(I,\mathrm{Swap}\) has magnitude at most 8, since its chronological inverse has coefficients \(I-z\) and its full finite clock weight is the identity. Write \(Q\) for the complementary sensor projection, extended by zero to the full replicated space, and \(C(z)=Q(I-zW)^{-1}Q\) on \(\operatorname{ran}Q\).

For a marked set \(B\) put \(C_S(z)=\sum_{j\in B}z^jQW^jQ\) and \(\eta=\sum_{j\in B}\|QW^jQ\|\). Assume \(0<\eta<1/8\) (the conclusion for \(\eta=0\) is immediate). Let \(M=1/(8\eta)\) and \(C_\zeta(z)=C(z)+(\zeta-1)C_S(z)\). For \(|\zeta|\le M\) and \(|z|<1\),
\[
 \operatorname{Re}C_\zeta(z)\succeq \operatorname{Re}C(z)-\tfrac14I
             \succeq \tfrac12\operatorname{Re}C(z)\succeq I/4 .
\]
Thus \(G_\zeta=C_\zeta^{-1}\) is analytic and has nonnegative real part; its coefficients mark exactly the chosen lag count. At \(r=1-1/h\), the actual central chordal tube has width \(O(1/h)\), so its Poisson kernel is everywhere bounded below by \(c_0h\) with an absolute \(c_0>0\). In particular \(\operatorname{Re}C_\zeta(r)\succeq c_1(I+hQEQ)\) uniformly on the complex \(\zeta\) disk. The same proof works when the radial parameter is rotated to any phase within the tube, since the width is still \(O(1/h)\).

For a joint eigenmode \(\psi\) in the tube put \(f=Q\psi\). Apply the analytic Fejér/Poisson kernel comparison of TRACE-989 to the scalar positive-real function \(\langle f,G_\zeta(z)f\rangle\). Its complex Fejér mean at the frozen central angle is bounded by an absolute multiple of \(\langle f,(I+hQEQ)^{-1}f\rangle\): first bound the radial value using the real part of \(C_\zeta\), then use the Herglotz representation for the difference between the two kernels. Summing over the eigenmodes with the actual commuting mixed-terminal weights, of magnitude at most 4, bounds the full chronological trace polynomial \(Z_h(\zeta)\) by a constant times
\[
 h\,\operatorname{Tr}\big[QEQ(I+hQEQ)^{-1}\big]\le\operatorname{rank}Q .
\]
The entire complex trace is bounded before any real part is taken. In the actual phase-adapted version the Fejér angle of each eigenmode is its own phase; the proof above also applies there, but it does not identify that version with the frozen one.

By Cauchy's bound on the marked-count polynomial, the contribution of counts at least \(L\) at \(\zeta=1\) is bounded by \(C\,\operatorname{rank}Q\,M^{-L}/(1-M^{-1})\), with no factor of \(h\). Thus any diverging \(L\) suffices for \(o(N^2)\); deleting a marked band whose norm mass is \(o(1)\) costs \(o(N^2)\) outright in this unprojected observable. For example, the same strengthened diagonal choice gives vanishing norm mass for the band \(\lceil\sqrt{R_N}\rceil\le j\le R_N\) by summability and total diagonal error at most \(R_N^{-1}\). This argument must not be used for additional primitive \(F\) endpoint insertions: the actual covariance there is \(F E F\), which is not generally dominated by \(Q E Q\). The projected estimates earlier in the proof do not require such an ordering.
