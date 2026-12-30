# The canonical additive theta product is a near coisometry but not an intertwiner of the actual hyperbolic quantum dynamics

**Scope.** This is an interlevel result for the literal fixed nonzero kick, not just for the bare cat. Let r>=2 be fixed. Take odd source dimensions N_1,...,N_r with n_*=min N_j tending to infinity and max N_j/n_* bounded, and K=sum N_j. The source propagators are their original U_N at tau=10^-80. The target is the canonical level-K theta Hilbert space, also defined when K is even; we make no assertion about an original physical even propagator. In particular for r=3, N_1=N_2=N_3 odd, the target level 3N is itself an original odd dimension.

The ordinary multiplication of theta sections of the same prequantum line bundle, normalized by sqrt(K/prod N_j), is an exponentially accurate coisometry onto the target. But even its exact polar coisometry cannot intertwine the tensor product of the actual source propagators with **any** linear operator on the target, with an error tending to zero in operator norm. A uniform positive one-step kernel leakage persists, given by a relative squeezed oscillator. Thus exact addition of prequantum levels does not yield a renormalization of the physical unitary spectra by the canonical Cartan product. This does not exclude other spectral-dependent identifications, weak/tracial or low-dimensional observables, or a more elaborate renormalization involving relative degrees of freedom. No microscopic spectral limit is asserted.

## 1. Exact line levels and the normalized theta product

For every positive integer n set h_n=(2pi n)^(-1). Use physical Schrödinger Weyls
\[
 (\mathcal T^{(n)}_{(q,p)}f)(x)=e^{ip(x-q/2)/h_n}f(x-q),
 \quad R_{a,n}=(-1)^{n a_q a_p}\mathcal T^{(n)}_a \quad(a\in\mathbb Z^2).
\]
These R form an honest integer representation at every n. On Schwartz functions put
\[
 (\Theta_n f)_j=n^{-1/2}\sum_{a\in\mathbb Z}f(j/n-a)
 \qquad(0\le j<n).
\]
The comb formulas of odd_trace_and_algebraic_rigidity.md §§3–6 (SHA ec642c6527ba0de1a6cc916172962f7a16345872b36a7f7188cab0d61949d73f) give the identity of inner products with the sum of R_{a,n}; they apply also at even n using the written parity (-1)^{n a_q a_p}, as follows directly by Poisson summation in the integer p shift. No even dynamical quantization is needed.

Let \(\psi_{n,z}=\mathcal T_z^{(n)}(\pi h_n)^{-1/4} e^{-x^2/(2h_n)}\) be the normalized standard coherent packet, \(\phi_{n,z}=\Theta_n\psi_{n,z}\). Write
\[
 (\mathcal B_n u)(z)=\sqrt n\,\langle \phi_{n,z},u\rangle .
\]
The exact frame n int_{T²}|phi><phi| dz=I_n holds by direct p integration and q tiling (the elementary §6 frame proof). Thus B_n is an isometry to its image H_n in L² sections, torus area one. With sigma(a,z)=a_q p-a_p q, its line multiplier is
\[
 (\mathcal B_nu)(z+a)=(-1)^{n a_q a_p}e^{-i\pi n\sigma(a,z)}(\mathcal B_nu)(z).
\]
Indeed T_a psi_z=e^{-i pi n sigma(a,z)}psi_{z+a}, and Theta_n T_a=(-1)^{n a_q a_p}Theta_n. This proves that products multiply line levels, including the exact parity at even K.

The complex structure is the standard positive Bargmann polarization, with coordinate w_0=q-ip (the conjugate relative to the convention for ket coherent labels). Direct Gaussian expansion shows B_nu(z)=e^{-pi n |w_0|²/2}F_n(w_0) with F_n entire. In particular
\[
 F_n(w_0+1)=e^{\pi n(w_0+1/2)}F_n(w_0),\quad
 F_n(w_0-i)=e^{\pi n(iw_0+1/2)}F_n(w_0).
\]
Conversely the holomorphic functions with these multipliers form a space of dimension at most n: e^{-pi n w_0²/2}F_n(w_0)=H(w_0) is entire period 1 and satisfies H(w_0-i)=e^{pi n(2i w_0+1)}H(w_0). In its Laurent/Fourier expansion sum a_l e^{2pi i l w_0}, coefficients obey a_l e^{2pi l}=e^{pi n} a_{l-n}; thus n coefficients determine all. The isometric image of C^n already has dimension n, so it is exactly this theta space. Therefore multiplication of any r such sections lies in the H_K space, not just after projection.

Define, on decomposable tensors and extend linearly,
\[
 M_{\mathbf N}(u_1\otimes\cdots\otimes u_r)
 =\sqrt{K\over\prod_j N_j}\,\mathcal B_K^{-1}
      \left(\prod_j\mathcal B_{N_j}u_j\right).
\tag{1}
\]
This is the canonical normalized Cartan product in physical comb coordinates.

## 2. Global exponential near-coisometry

In L² section coordinates the projection kernel of H_n is
\[
 K_n(z,z')=n\langle\phi_{n,z},\phi_{n,z'}\rangle
 = n\sum_{a\in\mathbb Z^2} A_{a,n}(z,z'),\quad
 A_{a,n}=\langle\psi_{n,z},R_{a,n}\psi_{n,z'}\rangle .
\]
The periodization pairing follows from Poisson summation. The exact Gaussian overlap gives
\[
 |A_{a,n}|=e^{-\pi n|z-z'-a|^2/2},\qquad
 \prod_j A_{a,N_j}=A_{a,K}.
\tag{2}
\]
The second equality holds because both coherent displacement phase and Gaussian real exponent are linear in the level, and the R sign is exactly (-1)^{n a_q a_p}. The common vacuum overlap is normalized, with prefactor one; no arbitrary levelwise phase changes are made in (2).

The kernel of M M* in target section coordinates is (K/prod N_j) prod_j K_{N_j}, by summing a tensor product basis. Using (2), its terms having identical deck a at every source are exactly K_K. For any term with two different deck indices a,b, the sum of the two squared distances to z−z' is at least |a−b|²/2>=1/2. Extract half of those Gaussian exponents as a factor exp(-pi n_*/8), and use uniform bounds on the remaining Gaussian lattice sums (n_*>=1 and r fixed). Thus the absolute cross-deck kernel is at most C_r K exp(-pi n_*/8) uniformly in z,z' (in any common unit-norm local trivializations). The elementary integral Schur bound on the area-one torus and comparability K=O(n_*) show
\[
 \|M_{\mathbf N}M_{\mathbf N}^*-I_K\|\le C e^{-c n_*}.
\tag{3}
\]
In particular M is onto for large n_* and bounded in norm. Its polar normalization
\[
 \widehat M=(M M^*)^{-1/2} M
\tag{4}
\]
is an exact coisometry, has exactly the same kernel, and ||M−Mhat||=O(e^-c n_*).

## 3. Local oscillator model of the Cartan product

For a fixed Schwartz function f on R put f^{(n)}(x)=h_n^{-1/4} f(x/sqrt(h_n)) and u_{n,f}=Theta_n f^{(n)}. In the statements below f will be a fixed Hermite function, or a metaplectic image of one, or a finite sum of these. Their sampled norms and mutual inner products converge to the continuous ones, either by the periodization pairing or the Gaussian/Riemann sum.

Let \(\mathcal F f(w)\) be the usual dimensionless Bargmann transform with Fock norm \(\int|\mathcal F f(w)|^2e^{-|w|^2}d^2w/\pi\); the normalized oscillator basis is w^j/sqrt(j!). With w=(q-ip)/sqrt(2h_n), the exact plane coherent overlap equals e^{-|w|²/2}F f(w). The term a=0 in the periodization pairing yields
\[
 (\mathcal B_n u_{n,f})(z)=\sqrt n e^{-|w|^2/2}\mathcal F f(w)+O(n^{-B})
\tag{5}
\]
for each fixed B, uniformly in the centered cell z∈[-1/2,1/2]^2. For the other decks, the coherent overlap of a scaled Schwartz f is bounded by C_L(1+|z-a|/sqrt(h_n))^-L for each L (the standard Schwartz short-time Fourier transform estimate, obtained by integration by parts in modulation and decay of the Gaussian translations). Here |z-a|>=1/2 for a≠0; summing and choosing L proves the stated error. For squeezed polynomial Gaussians it is even Gaussian. All fixed finite linear combinations of the selected packets obey the same uniform bounds.

Set b_j=sqrt(N_j/K), so sum b_j²=1. In the target variable w=z/sqrt(2h_K) with the same conjugate convention, multiply (5), using (1) and bounded Gaussian-polynomial coherent overlaps after rescaling. The main term is sqrt(K)e^{-|w|²/2}prod_j (F f_j)(b_j w). The other terms have o(1) L² norm, since the finite exponents of N_j from the prefactors are dominated by arbitrary B in (5). The product of Fock functions is in the single oscillator Fock space: the simultaneous linear coordinate evaluation on the unit vector b is an orthogonal center/relative change of r Fock variables followed by taking the relative vacuum coefficient. For our Gaussian-polynomial inputs it is again a squeezed polynomial Gaussian, hence has a Schwartz inverse transform. Applying (5) at level K to that output gives the local comparison
\[
 M_{\mathbf N}\left(\bigotimes_j u_{N_j,f_j}\right)
 =u_{K,\mathcal F^{-1}\{\prod_j (\mathcal F f_j)(b_j w)\}}+o(1).
\tag{6}
\]
It also holds for fixed finite linear combinations, with bounded coefficients depending on b_j. In particular, if O is any real orthogonal r×r matrix with first row b, write the transformed variables as (w_c,w_{rel,1},...,w_{rel,r-1}). The oscillator limit of M evaluates a Fock polynomial at (w_c=w,w_rel=0), i.e. projects onto all relative oscillator vacua. The result is independent of the orthogonal completion O.

## 4. Actual literal one-step propagation on the relevant packets

The origin is an actual fixed point of F=C_tau L, since the correctly shifted ordinary symbol g has dg(0,0)=0 (r(0)=r(1/2)=r'(0)=r'(1/2)=0, and the cosine derivative at 0 vanishes). The literal corrected g, not the unshifted mixed term, is used throughout. Let S=DF(0)=DC_tau(0)L.

We recall the exact odd comb descent (same source §§4–5): the plane metaplectic mu_L descends to M_N up to a known unimodular scalar and Op^W_{h_N}(g) descends to the actual A_N, with the forced +1/2 q-shift as in its (5.1)–(5.5). In scaled coordinates y=q/sqrt(h_N), the bare plane metaplectic becomes the common dimensionless metaplectic m_L. Thus the exact bare action on a periodized packet is M_N u_{N,f}=zeta_N u_{N,m_L f} with |zeta_N|=1.

Here is a direct finite-time proof for the nonzero kick, avoiding a long-time semiclassical propagation assumption. Write the finite Fourier symbol as g=sum g_{k,l} e(kq+lp). In scaled coordinates a Fourier Weyl displacement acts as exp(epsilon D_{k,l}), with epsilon=sqrt(2pi/N) and 
\[
 D_{k,l}=i k y+l\partial_y=i(k\hat q+l\hat p),\qquad
 \hat q=y,\quad \hat p=-i\partial_y .
\]
For instance exp(epsilon D) equals e^{i epsilon k y} times translation by epsilon l times the central scalar exp(i epsilon² kl/2), matching exactly the ordinary plane half-phase; descent of g retains the specified physical modular convention. The Fourier first jet sums to zero by dg(0)=0. Taylor on Schwartz packets (translation and modulation give uniformly bounded seminorms for u epsilon, 0<=u<=1) gives
\[
 A_N u_{N,f}=g(0)u_{N,f}+N^{-1}u_{N,Q f}+O_{\ell^2}(N^{-3/2}),
 \quad Q=\pi\sum_{k,l}g_{k,l}D_{k,l}^2
       ={1\over4\pi}\,\mathrm{Weyl}[\hat x^T D^2g(0)\hat x].
\tag{7}
\]
In the last formula Weyl indicates symmetric ordering of the q,p cross term (write the displayed quadratic with that convention). To justify that the Schwartz remainder estimate is retained after sampling, on the scaled comb the jth coefficient has prefactor C N^-1/4 and arguments (j-N a) sqrt(2pi/N). With a centered residue j, for a=0 sum the squared decay (1+|j|/sqrt N)^-4, whose sum is O(sqrt N); for a≠0 use |j-N a|>=N|a|/2. This gives a uniform bound of the sampled norm by a fixed weighted sup seminorm. Thus the O(epsilon³) uniform Schwartz remainder gives exactly (7).

The quadratic self-adjoint Q generates a metaplectic flow e^{itQ}, whose classical map is exp(-t J D²g(0)/(2pi))=DC_t(0) by the physical Hamiltonian sign convention. All its Schwartz seminorms on a fixed Hermite/metaplectic packet are uniformly bounded on the compact time interval [0,tau]. In (7) use these evolved packets and the actual finite differential equation u'=i N A_Nu. The approximation exp(i N t g(0))u_{N,e^{itQ} f} has residual O(N^-1/2) in that equation. Duhamel and finite unitarity over the fixed interval give
\[
 U_N u_{N,f}
 =\gamma_N u_{N,m_S f}+O_{\ell^2}(N^{-1/2}),\quad |\gamma_N|=1,
\tag{8}
\]
with one common phase gamma_N, independent of the chosen fixed Hermite degree. Here m_S is the dimensionless metaplectic for S=DC_tau(0)L, combining the two factors, with its sign absorbed in gamma_N. Only fixed-time propagation at one true fixed point was used.

## 5. A relative oscillator forces constant leakage from the exact Cartan kernel

In the r-copy oscillator coordinates choose a real unit vector a perpendicular to b. It may depend on the dimension ratios; its coefficients and hence the following finite Hermite combination are uniformly bounded. Use the normalized Fock state
\[
 v_b(w_1,\ldots,w_r)=2^{-1/2}\left(\sum_j a_j w_j\right)^2 .
\]
It is the second excited state of one relative oscillator, with all other oscillators (including the center) in vacuum. Its norm is one by the orthogonal Fock coordinate change. Let v_{\mathbf N} be the corresponding finite linear combination of tensor products of sampled Hermite packets u_{N_j,f_j}; its norm tends to one by finite inner product convergence. Equation (6) gives M v_N=o(1), since sum_j a_j b_j=0.

For the identical linear symplectic transformation S acting on every copy, m_S^tensor r commutes with the orthogonal mixing of copies (same real O on their position and momentum coordinates). This can be seen by conjugating the sum of identical quadratic metaplectic generators along a path to S, or directly from covariance and uniqueness up to a phase. Thus after m_S^tensor r the center and each relative oscillator undergo the very same metaplectic transformation.

In the chosen fixed polarization write the Bogoliubov coefficients of S as alpha,beta, with |alpha|²−|beta|²=1. The magnitudes of the vacuum and second-excited-state overlaps with the transformed vacuum are
\[
 |\langle0,m_S0\rangle|=|\alpha|^{-1/2},\qquad
 |\langle0,m_S2\rangle|={|\beta|\over\sqrt2\,|\alpha|^{3/2}}.
\tag{9}
\]
For a direct proof, m_S^*|0> obeys in Bargmann coordinates (alpha' partial_w+beta' w)f=0 with |alpha'|=|alpha|, |beta'|=|beta|; its normalized solution is C exp(-beta' w²/(2alpha')), |C|=|alpha|^-1/2. Read its first and second normalized Hermite coefficients. No large-time or spectral-gap hypothesis is used.

Beta is nonzero for the original fixed kick. Indeed ||D²g||<= (2pi)² sum |g_d||d|² <800pi² from the finite literal Fourier support, and ||DC_tau(0)−I||<=exp(400pi tau)−1. Since L e_q=(3,−2), ||L||>=sqrt13 and ||L||<=sqrt38, the largest Euclidean singular value of S lies in (3,7). For a real 2D symplectic S with singular value sigma>1, |alpha|=(sigma+sigma^-1)/2 and |beta|=(sigma−sigma^-1)/2 by its elementary rotation/squeeze/rotation decomposition. In particular beta≠0, with a fixed lower margin independent of the dimensions.

Apply (8) on all sources and (6) to their fixed finite output packet combinations. All source phases multiply to a common unit scalar; the bounded M norm preserves the o(1) errors. The center output m_S|0> has norm one. The relative vacuum projection picks (9) once for the second oscillator and r−2 times for the other relative vacua. We obtain the exact limiting leakage size
\[
 \lim_{n_*\to\infty}
 \|M_{\mathbf N}(\bigotimes_j U_{N_j})v_{\mathbf N}\|
 =\gamma_r:={|\beta|\over\sqrt2\,|\alpha|^{(r+1)/2}}>0.
\tag{10}
\]
This formula is independent of b, a and their limiting dimension ratios. For r=3 one may take gamma_3>1/40 by the above loose singular value bounds.

For the exact polar coisometry Mhat of (4), set w_N=(I−Mhat* Mhat)v_N. Then w_N belongs to the **exact kernel** of Mhat and ||w_N−v_N||=||Mhat v_N||=o(1); its norm tends to one. By (3), (10) also holds for the norm of Mhat (tensor U) w_N. Thus, for any linear map V_K on the target H_K, of any operator norm, testing on w_N gives the uniform lower bound
\[
 \boxed{\ 
 \liminf_{n_*\to\infty}\left\|
 \widehat M_{\mathbf N}\bigotimes_j U_{N_j}
   -V_K\widehat M_{\mathbf N}\right\|_{op}\ge\gamma_r>0.
 \ }\tag{11}
\]
It holds also with M instead of Mhat because the kernel is the same and their norms differ exponentially little. In particular a scalar normalization, even varying with N, multiplying the target physical propagator cannot fix the defect. For r=3 and all N_j odd, K odd and one can choose V_K=U_K, the actual unmodified physical target.

## 6. Relation to the corrected prequantum outer band

Section B of physical_native_corrected_prequantum_bridge.md (TRACE765) uses the same line multiplier. Before the scalar/amplitude correction, a connection-preserving prequantum pullback has exact multiplication of **smooth sections**, because its principal phase is linear in the level. This is compatible with (1), not a physical Cartan intertwining: holomorphic projection to a fixed polarization is what causes (11). The TRACE765 outer band is a different, resonant anisotropic realization, not the fixed theta polarization. Its weights include the unstable half-density and the scalar feedback exp(B/N). From its displayed periodic factor, multiplying r orbit weights at the same orbit gives the stability denominator |det(I−DF^m)|^(r/2), not the single target power 1/2, and the subprincipal factor exp(B sum_j 1/N_j), not exp(B/K). The principal action does add. In particular at the fixed point, the real instability multiplier differs by a fixed factor bounded away from 1, so a phase gauge cannot yield a multiplicative full-weight orbit relation. This is not a claim that products of anisotropic resonant distributions are defined: a separate wavefront/half-density construction would be required. Similarly a finite Heisenberg translation on all source levels must lie in their common torsion grid 1/gcd(N_j) times the integer lattice, smaller than the full target grid; exact addition of central charge at the level of smooth sections is not full physical finite Weyl covariance.

The obstruction (11) has a specific mechanism and a positive uniform lower bound, stronger than exact algebraic nonresonance with no asymptotic size. It does not imply anything about all possible interlevel correspondences or trace ratios in weaker norms; the discarded relative oscillators could be retained in a larger dynamical system, but would then carry nontrivial quantum evolution rather than disappearing in a scalar product. The common-origin Sine2 and J2 question is still open.

## Source and context boundary

Exact finite comb, physical ordinary symbol, real Weyl phase and scalar: odd_trace_and_algebraic_rigidity.md SHA ec642c6527ba0de1a6cc916172962f7a16345872b36a7f7188cab0d61949d73f, §§2–6. Corrected prequantum amplitude input: physical_native_corrected_prequantum_bridge.md (TRACE765), §A–C. Classical theta addition is not new (Mumford, On the equations defining abelian varieties, Invent. Math. 1966–67; the pointwise product and theta group); the finite torus coherent periodization and metaplectic squeezing framework is classical and used in Faure–Nonnenmacher–De Bièvre, Scarred eigenstates for quantum cat maps of minimal periods, CMP 2003, DOI 10.1007/s00220-003-0888-3, arXiv:nlin/0207060. Here the exact coisometry and leakage proof is provided directly. The context of prequantum annular bands is Faure–Tsujii, arXiv:1206.0282, as already credited in TRACE765. No historical priority for the oscillator projection, squeezing identities, theta multiplication, or standard metaplectic covariance is claimed.
