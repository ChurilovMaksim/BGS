# Explicit polynomial two-step norm gap of the native equal-offset pair-only compression

**Registry:** BGS-TRACE-1902. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Quantitative strengthening of TRACE1893.** Retain the literal odd-dimensional native pair-only equal-coordinate-offset compression, not the multiset or complete total-Weyl monitor. For all sufficiently large odd \(N\) (hence on \(41^n\)), with unchanged \(\tau=10^{-80}\), define
\[
 V=(\operatorname{Ad} U_N)^{\otimes2},\qquad
 A=\Pi_{\rm eq} V\Pi_{\rm eq}\big|_{\operatorname{ran}\Pi_{\rm eq}\cap(\mathcal K\otimes\mathcal K)},
 \qquad \mathcal K=\{X:\operatorname{Tr}X=0\}.
\]
\(\Pi_{\rm eq}\) is the equal-coordinate-offset projection of TRACE1893, equivalently commutation with \(D_0=Z\otimes Z^{-1}\), \(Z=W_N(0,1)\). Then
\[
 \boxed{\quad \|A^2\|\le1-10^{-219}N^{-22}.\quad}                           \tag{1}
\]
All operator norms of superoperators use the Hilbert–Schmidt norm. Consequently \(\|A^m\|\le\exp[-10^{-219}N^{-22}\lfloor m/2\rfloor]\). The signed trace on this sector has the same exponential bound times its dimension at most \(N^4\). This genuine dimension-dependent norm gap uses the actual finite mixed kick and three chronological conjugates, requires neither Floquet torus density nor effective transcendence, and applies despite nonnormality. The exponent is far too weak for \(m\asymp N\); no Heisenberg, full tensor holonomy or BGS claim is made.

## 1. Exact Weyl conventions and the analytic comparison algebra

Use precisely \(W_N(a,b)=(-1)^{ab}T_N(a,b)\) of the native source, \((T_N(a,b)v)_j=e_N(b(j+2^{-1}a))v_{j+a}\). For integral lifts \(k=(a,b),l=(c,d)\) let \(\Omega(k,l)=ad-bc\). Direct multiplication gives
\[
 W_k W_l=e^{\pi i\Omega(k,l)/N}W_{k+l},\quad W_k^*=W_{-k};
\]
the sign \((-1)^{\Omega}\) from the modular inverse two cancels the ordinary Weyl sign. The bare matrix \(M\) sends \(W_{(1,0)}\) to \(W_{(3,2)}\) and \(W_{(0,1)}\) to \(W_{(4,3)}\): in each kernel sum in the physical coordinates, the free index forces column shift \(3\) or \(4\) respectively, with phase \(e_N(2j+3)\) or \(e_N(3j+6)\). Weyl multiplication then gives \(MW_kM^*=W_{S k}\) on all integral lifts, \(S=\left(\begin{smallmatrix}3&4\\2&3\end{smallmatrix}\right)\), since it preserves \(\Omega\). Put \(v_0=(0,1)\), \(v=(4,3)\), \(v_2=(24,17)=6v-v_0\), \(C_w=W_w\otimes W_{-w}\). Let \(B_{\rm phys}=U\otimes U\), \(D_j=B_{\rm phys}^j D_0 B_{\rm phys}^{-j}\), \(D_0=C_{v_0}\).

Work first in the twisted convolution algebra of absolutely summable coefficients on \(\mathbb Z^4\), with norm
\[
 \|f\|_\rho=\sum_k |f_k|e^{\rho|k|_1},
\]
using the tensor Weyl multiplication phase. Evaluation in finite matrices is an algebra homomorphism, operator norm at most coefficient \(\ell^1\). Integral aliases are therefore harmless; Fourier stripes below are defined modulo \(N\) on this actual algebra and on its matrix evaluation. Bare conjugation is a phase multiplier preserving every such norm. The sum symplectic form on four labels satisfies \(|\Omega_4(k,l)|\le |k|_1 |l|_1\). Consequently for \(h>0,\rho\ge h\),
\[
 \|N[f,g]\|_{\rho-h}
        \le 2\pi(eh)^{-2}\|f\|_\rho\|g\|_\rho .                            \tag{2}
\]
This follows termwise from \(N|2\sin(\pi\Omega_4/N)|\le2\pi|\Omega_4|\) and \(\sup_{x\ge0}xe^{-hx}=1/(eh)\). The same estimate controls inverses and commutator operations below. All constants are uniform in \(N\), without a bound on \(N\tau\).

Let \(A_\Sigma=A_N\otimes I+I\otimes A_N\) denote the literal kick polynomial on the two physical shores; \(A'_\Sigma=\operatorname{Ad}(M\otimes M) A_\Sigma\). Single-kick ordinary coefficient sum is \(<2\), support \(|a|\le1,|b|\le9\), as in the actual finite kick source and the Fourier-response source; hence \(A_\Sigma\) has support length \(\le10\), sum \(<4\); \(A'_\Sigma\) has support length \(\le68=5+7\cdot9\), sum \(<4\). At \(\rho=1/4\), their combined norm \(<4(e^{2.5}+e^{17})<10^8\).

Allow a complex kick parameter \(t\), with physical value \(t=\tau\) (so the generator is \(iNt A_N\)). For complex t, chronological conjugation uses the algebraic inverse, not the Hermitian adjoint of the complex-parameter matrix. Define stripped conjugates
\[
 B_v(t)=D_1(t) C_v^{-1},\qquad B_{v_2}(t)=D_2(t) C_{v_2}^{-1}.
\]
They are analytic in the weighted algebra on \(|t|\le R=10^{-20}\), and
\[
 \|B_w(t)-I\|_{1/4}\le2C|t|,\qquad C=10^{14},\quad w=v,v_2.                \tag{3}
\]
Proof: \(D_1=\exp(iNt\operatorname{ad}A_\Sigma)(C_v)\) and
\(D_2=\exp(iNt\operatorname{ad}A_\Sigma)\exp(iNt\operatorname{ad}A'_\Sigma)(C_{v_2})\).
A nested commutator of order \(j\) before stripping has label length at most \(82+68j\) (both initial pair labels have length \(\le82\)); each next \(iN\) commutator costs at most \(2\pi\cdot68(82+68j)\) times its kick coefficient, before the weight \(e^{\rho |k|}\) of the incoming shift. After stripping the initial Weyl, the final weight is bounded by the product of those shift weights. Since \(82+68j\le150(j+1)\), a Taylor coefficient after dividing by \(j!\) is bounded by \([2\pi\cdot68\cdot150(\|A_\Sigma\|+\|A'_\Sigma\|)]^j<C^j\). For the two exponentials sum the binomial factors \(j!/(p!q!)\) to obtain the same bound. The absolutely convergent exponential matrix series is therefore represented by this uniformly convergent twisted-algebra series. Summing from \(j=1\) gives (3) since \(C R=10^{-6}\).

## 2. Three chronological operations and two first-order stripe families

For a pair label \(k=(a_1,b_1;a_2,b_2)\), \(D_0\) conjugation phase is \(e_N(-a_1+a_2)\). Let \(P_s\) extract the stripe \(a_1-a_2=s\bmod N\), equivalently
\[
 P_s(O)=N^{-1}\sum_{j=0}^{N-1}e_N(js)D_0^j O D_0^{-j}.
\]
It is a coefficient norm contraction. Put \(L_0=P_0B_v(t)\), \(E_s=P_{8+s}D_1(t)=P_sB_v(t)C_v\), since \(2v_a=8\). In particular \(E_0=L_0 C_v\); \(\|L_0-I\|_{1/4}\le2C|t|\), so \(L_0^{-1}\) exists by Neumann with norm \(<1.00001\). Throughout inverse notation here denotes genuine inverse matrices or their convergent twisted-algebra representatives, not an inverse projected superoperator.

For \(s=\pm1\), define actual matrix functions
\[
 G_s(t)=t^{-1} E_sE_0^{-1}
                  =t^{-1}(P_sB_v)L_0^{-1}.
\]
Define \(L_6=\prod_{j=0}^{5}\operatorname{Ad}(C_v)^j L_0\) in the displayed order, so \(E_0^6=L_6 C_v^6\). Bare Weyl identity gives \(C_{v_2}D_0=\omega_N C_v^6\), \(\omega_N=e_N(24)\), since \(v_2+v_0=6v\) and \(\Omega(v_2,v_0)=24\). Consequently
\[
   \omega_N^{-1}D_2D_0E_0^{-6}=B_{v_2}L_6^{-1}.
\]
Define
\[
   F_s(t)=t^{-1}P_s(\omega_N^{-1}D_2D_0E_0^{-6}-I),\quad s=\pm1.
\]
Both functions extend holomorphically at \(t=0\). On the disk \(R\), (3) gives \(\|L_6-I\|\le15C|t|\) by multiplying six factors, and \(\|L_6^{-1}-I\|\le16C|t|\) by inverse geometric series. Thus \(\|G_s(t)\|_{1/4},\|F_s(t)\|_{1/4}<10^{16}\) (for \(F_s\) use \(\|B_{v_2}-I\|\|L_6^{-1}\|+\|L_6^{-1}-I\|\)). These are bounds after division by \(t\), not semiclassical divisions of \(O(Nt)\) errors.

Write \(A_N=\sum_k c_k W_k\), where \(c_{(a,b)}=c^{\rm ord}_{b,a}=(-1)^{ab}c^{\rm mod}_{b,a}\). Here \(c^{\rm mod}\) denotes the finite modular-T coefficients of (2.3)–(2.4) in the [literal kick source](../spectral_research/proofs/research_continuation_2026_10_20/odd_trace_and_algebraic_rigidity.md), and \(c^{\rm ord}\) the ordinary shifted midpoint-symbol coefficients of its (5.2). The latter are the coefficients used below, including the shifted mixed kick. The first jet of a stripped conjugation with \(C_w\) is \(iN(A_\Sigma-C_w A_\Sigma C_w^{-1})\); hence its first-shore coefficient at Weyl label \(k\) is
\[
 iN[1-e_N(\Omega(w,k))]c_k\longrightarrow 2\pi\Omega(w,k)c_k
\]
as \(N\to\infty\), and the second-shore coefficient has the opposite sign in the limiting \(\Omega\). In \(G_s(0)\), only the \(s\) stripe survives. In \(F_s(0)\), the derivative of \(L_6^{-1}\) has stripe zero (each \(P_0B'_v(0)\) conjugated by \(C_v\) has the same label), so it disappears; \(D_2\)'s summed kick derivatives contribute both \(A_\Sigma\) and \(A'_\Sigma\). Thus the first jet for \(F_s\) is the same formula with \(w=v_2\) and \(c_k+c_{S^{-1}k}\). The remaining labels at stripe \(s\) are first-shore \(k=(s,b)\) and second-shore \(-k\). The actual \(a=\pm1\) momentum support is exactly within
\[
     \mathcal B=\{-8,-7,-6,-1,0,1,6,7,8\}.
\]
For \(F_s\) the transformed pure position labels have hop \(4b\), never \(s=\pm1\); transformed \(a=\pm1\) labels have hop \(3a+4b\). For \(s=-1\) the only transformed source is \(a=1,b=-1\), giving label \(k_*=(-1,-1)\); the opposite case is its negative. Thus no extra \(b\)-labels outside \(\mathcal B\) occur at order zero of these holomorphic divided functions, for large \(N\) (all relevant first-jet supports have length \(\le68\), so no modular collision at \(N>200\)).

## 3. Exact scaled derivation isolates needed elementary Weyl pairs

Define the actual derivation-like linear operation
\[
 \mathcal L_N O=\frac{N}{8\pi i}(E_0 O E_0^{-1}-O).
\]
At \(t=0\) it acts on both pair modes \(W_{(s,b)}\otimes I\), \(I\otimes W_{(-s,-b)}\) by the same multiplier
\[
 \xi_{s,b,N}=\frac{N}{8\pi i}(e_N(4b-3s)-1)\longrightarrow \xi_{s,b}=b-3s/4.
\]
The eigenvalues at the limit have separated integer differences. For \(h=1/50=.02\), every application of \(\mathcal L_N\) from a current analytic radius \(\rho\le1/4\) to \(\rho-h\ge0\), throughout the disk \(R\), has norm at most 33 (use 34 if rounding). Indeed write
\[
 \operatorname{Ad}(E_0)O=\operatorname{Ad}(C_v)O+
              [L_0-I,\operatorname{Ad}(C_v)O] L_0^{-1}.
\]
The bare multiplier is bounded by \(7/(4eh)<33\) with the radius loss. The correction by (2) divided by \(8\pi\) is at most \(\|L_0-I\|\|L_0^{-1}\|/[4(eh)^2]<.001\). In particular this estimate is not the bound \(N\|E_0-C_v\|\) that would destroy the fixed-coupling argument.

For \(b_0\in\mathcal B\) let
\[
 p_{s,b_0}(z)=\prod_{b\in\mathcal B,\ b\ne b_0}\frac{z-\xi_{s,b}}{\xi_{s,b_0}-\xi_{s,b}} .
\]
Apply it to \(\mathcal L_N\) on \(G_s,F_s\), losing .02 of radius per factor. There are exactly eight factors, each norm \(<50\) since denominators have absolute value \(\ge1\) and \(|\xi_{s,b}|<9\). The resulting operators in radius .09 are holomorphic with norm \(\le50^8 10^{16}<10^{30}\) on \(|t|\le R\). Cauchy's bound on their difference between literal \(\tau\) and zero is therefore \(<2\cdot10^{-30}\).

At \(t=0\) the finite multiplier converges to the displayed exact interpolation node and the finite first jets to their limiting coefficients. The convergence is in the coefficient norm (finite support). For explicit slack, \( |\xi_{s,b,N}-\xi_{s,b}|\le10^4/N\) on the finite labels from the exponential Taylor bound, and first-jet coefficient errors are bounded in radius .09 by \(10^9/N\) using \(|\Omega(v_2,k)|\le410\), total coefficient mass \(<8\), and \(|k|\le10\) in the selected stripes. The polynomial \(p\) on points of modulus \(\le10\) has sup \(\le20^8\) and derivative \(\le8\cdot20^7\). The leading stripe jet norm is \(<10^6\). These estimates give extraction error \(<10^{23}/N\) from its limiting selected pair. We may, e.g., take all \(N\ge10^{60}\); the finite-N error is then \(<10^{-30}\). Only sufficiently-large-\(N\) use is needed.

Now use the **exact native coefficient phases** (not arbitrary small nonzero Fourier coefficients). The source \(r(q+1/2)\cos(2\pi p-\alpha_0)/100\) has
\[
 c_{(-1,-1)}=-e^{i\alpha_0}/400,\quad
 c_{(1,-1)}=-e^{-i\alpha_0}/400,\quad
 c_{(1,0)}=e^{-i\alpha_0}/200,\quad
 \cos\alpha_0=-3/5,\quad\sin\alpha_0=4/5.
\]
For \(k_*=(-1,-1)\), \(\Omega(v,k_*)=-1\) and \(\Omega(v_2,k_*)=-7\). Thus the extracted \(G_{-1}\) mode \(b=-1\), divided by its limiting first coefficient \(\alpha=2\pi(-1)c_{(-1,-1)}\), gives within \(3\cdot10^{-28}\) of
\[
 W_{k_*}\otimes I+r\,I\otimes W_{-k_*},\qquad r=e^{-2i\alpha_0}.
\]
The extracted \(F_{-1}\) at the same mode, divided by its limiting first coefficient
\(\beta=2\pi(-7)[c_{(-1,-1)}+c_{(1,-1)}]=2\pi(-7)(3/1000)\), gives within \(3\cdot10^{-28}\) of
\[
 W_{k_*}\otimes I+I\otimes W_{-k_*}.
\]
Indeed \(S^{-1}k_*=(1,-1)\); thus the second ratio is exactly one, from the sum of the conjugate native coefficients. The divisors have \(|\alpha|>1/100\), \(|\beta|>1/10\). The ratio separation is \(|1-r|=2|\sin\alpha_0|=8/5\). Solving these two linear equations gives actual generated operators approximating \(W_{k_*}\otimes I\) and \(I\otimes W_{-k_*}\), respectively, with radius-.09 errors \(<10^{-26}\). This separation detects the actual mixed kick; no generic irreducibility argument is used.

Similarly the \(G_{+1}\) extracted mode \(b=0\), divided by \(2\pi(-3)c_{(1,0)}\) of modulus \(>1/20\), gives an operator \(<10^{-26}\) from \(W_{(1,0)}\otimes I+r' I\otimes W_{(-1,0)}\), \(r'=e^{2i\alpha_0}\). All three approximants above arise from the three actual chronological generators by the explicitly described stripes, products, inverses, and at most eight scaled derivation operations.

Let \(\mathcal C_N(B,C)=[B,C]/(2i\sin(\pi/N))\). For low elementary Weyls with symplectic form one this yields *exactly* the Weyl of the summed label. At radius loss .02 its bilinear norm bound is \(\pi/(N\sin(\pi/N))(e\cdot.02)^{-2}<600\) by (2) and \(N\sin(\pi/N)\ge2\). Commute the isolated first \(W_{(-1,-1)}\) approximant with the just constructed grouped \((1,0)\) generator; the opposite-shore part commutes, giving the first \(W_{(0,-1)}\) approximant. Then commute with the adjoint of the isolated first \(W_{(-1,-1)}\) approximant; the result gives the first \(W_{(1,0)}\) approximant. Each indicated symplectic form equals one. On the second shore use the isolated \(W_{(1,1)}\) with the grouped \((-1,0)\) second component (divide the commutator by its unit phase \(r'\)), then its isolated adjoint to obtain \(W_{(0,1)}\) and \(W_{(-1,0)}\). Take adjoints as needed. The first bracket's error is \(<10^{-22}\) at radius .07 by the bilinear norm bound and leading norm \(<3\); the second is \(<10^{-18}\) at .05 by the same bound. For example each bilinear-error estimate is \(600(\|B_{\rm ideal}\|\|e_C\|+\|C_{\rm ideal}\|\|e_B\|+\|e_B\|\|e_C\|)\). Thus we have four actual operators \(\widetilde W_i\) approximating the four one-shore primitive Weyls \(W_i\), with weighted coefficient errors
\[
        \sum_k |k|_1|(\widetilde W_i-W_i)_k|
                <10^{-16}<1/2 .                                         \tag{4}
\]
Indeed \(\sup_{x\ge0}xe^{-.05x}<8\). This weighted form, not a mere operator-norm approximation, is important for coercivity at fixed nonzero coupling.

## 4. Propagate commutator defects and absorb the fixed perturbative errors

Let \(X\) belong to the equal-offset range with \([D_0,X]=0\), and put \(e_X=\max_{j=1,2}\|[X,D_j]\|_{\rm HS}\). We work at the literal \(t=\tau\) now. Every stripe projection of an operator has \(X\)-commutator norm at most that of the original operator, by the exact commutation with \(D_0\) and unitary triangle inequality. The inverse identity gives \([X,E_0^{-1}]=-E_0^{-1}[X,E_0]E_0^{-1}\). In evaluated matrices \(\|E_s\|\le1\) (unitary average), \(\|E_0^{-1}\|\le2\). Hence \(G_s\)'s defect is \(\le4e_X/\tau\), or use \(10 e_X/\tau\). \(F_s\)'s defect via the six-factor inverse Leibniz rule is \(\le1000 e_X/\tau\). Both are \(<10^{84} e_X\) at \(\tau=10^{-80}\). For any intermediate \(O\),
\[
 \|[X,\mathcal L_NO]\|\le N(12\|[X,O]\|+6\|O\|e_X)
\]
is a generous upper bound from the product commutator rule, the inverse bound, and the factor \(N/(8\pi)\); including subtraction of a node \(|\xi|<9\) keeps the bound below \(100N\max(\|[X,O]\|,10^{31}e_X)\) along our interpolation polynomials. Indeed intermediate operator norms are \(\le10^{30}\) by the same radius estimates, and node denominators have absolute value \(\ge1\). Eight factors give a bound \(10^{100}N^8 e_X\). Normalizations and the two-equation separation cost fixed factors with product \(<10^3\), giving \(10^{103}N^8e_X\) for the isolated and normalized grouped operators. For the two scaled elementary commutators, \((2|\sin(\pi/N)|)^{-1}\le N/4\); using their operator norms \(<4\), each such operation costs at most \(5N\) times the larger input defect. Adjoints preserve commutator norm because \(X\) need not be Hermitian: more precisely \(\|[X,O^*]\|=\|[X^*,O]\|\), and we can obtain the same bound for \(X^*\) since \(D_0,D_1,D_2\) are unitary and \(\|[X^*,D_j]\|=\|[X,D_j]\|\). Hence all four approximants obey
\[
           \|[X,\widetilde W_i]\|\le10^{108}N^{10}e_X.                     \tag{5}
\]
These conservative constants are not optimized.

Let \(M_X=\max_i\|[X,W_i]\|\). For every integral tensor label \(k\), its Weyl is a scalar times the word in four primitive Weyls and inverses corresponding to its coordinates, hence \(\|[X,W_k]\|\le |k|_1 M_X\) by unitary telescoping. Applying this bound to the coefficient errors (4) absorbs the fixed tiny physical perturbation:
\[
 M_X\le10^{108}N^{10}e_X+\tfrac12 M_X,\qquad
 M_X\le2\cdot10^{108}N^{10}e_X.                                         \tag{6}
\]
In particular no comparison \(N\tau\ll1\) or \(1/N\) disparity against a fixed \(O(\tau)\) error is made.

In the actual orthonormal tensor Weyl coefficients, each primitive commutator has squared modulus multiplier \(|e_N(u)-1|^2\) for its complementary coordinate. For every nonzero total four-label at least one such coordinate is nonzero modulo \(N\), whose chord distance from one is \(\ge 4/N\). Parseval therefore gives, for any scalar-orthogonal \(X\),
\[
  \sum_i\|[X,W_i]\|^2\ge 16N^{-2}\|X\|^2,\qquad M_X\ge2N^{-1}\|X\|.
\]
Together with (6) this proves the explicit actual **three-observation coercivity**
\[
        \boxed{\quad e_X\ge10^{-108}N^{-11}\|X\|
                  \quad([D_0,X]=0,\ X\perp I\otimes I).\quad}             \tag{7}
\]
In particular it applies to the two one-copy traceless factors.

## 5. Two-step true monitored norm loss, not an eigenvector-only argument

Let \(X\) be a unit vector in the equal-offset two-traceless range, \(Y=A^2 X\). The two successive orthogonal-projection losses obey
\[
 \ell_1=\|(I-\Pi_{\rm eq})VX\|,\quad
 \ell_2=\|(I-\Pi_{\rm eq})V\Pi_{\rm eq}VX\|,\quad
 L_{\rm loss}=1-\|Y\|^2=\ell_1^2+\ell_2^2 .
\]
This is Pythagoras at each step of the actual unitary compression. Also \(\|Y-V^2X\|\le\ell_1+\ell_2\le\sqrt{2L_{\rm loss}}\). \(Y\) commutes exactly with \(D_0\), and both \(Y\) and \(\Pi_{\rm eq}VX\) remain in the two-traceless reducing space (each single-offset projector preserves scalar/traceless). Because \(D_j=B_{\rm phys}^jD_0B_{\rm phys}^{-j}\) and \(V=\operatorname{Ad}B_{\rm phys}\),
\[
 \|[Y,D_1]\|=\|[V^{-1}Y,D_0]\|
 \le2\|V^{-1}Y-\Pi_{\rm eq}VX\|
 \le 2(\sqrt2+1)\sqrt{L_{\rm loss}}<5\sqrt{L_{\rm loss}} ,
\]
and \(\|[Y,D_2]\|\le2\|V^{-2}Y-X\|\le2\sqrt{2L_{\rm loss}}\). If \(L_{\rm loss}>1/2\) the desired bound is trivial. Otherwise \(\|Y\|\ge1/\sqrt2\); (7) gives \(5\sqrt{L_{\rm loss}}\ge10^{-108}N^{-11}/\sqrt2\). Hence \(L_{\rm loss}\ge10^{-218}N^{-22}\). Taking square roots using \(\sqrt{1-u}\le1-u/2\) proves (1).

This is a norm-power estimate, so no eigenbasis conditioning or Jordan constants occur. The exact native pair-only trace identity of TRACE1893 can now be given its dimension-time bound \(N^4\exp(-10^{-219} N^{-22}\lfloor m/2\rfloor)\) on the two-traceless contribution; its previously described scalar/all-zero subtraction remains as in that source. This only decays nontrivially at polynomially longer than Heisenberg times of order larger than \(N^{22}\log N\). It does not evaluate the actual pair-only subtotal in the pinned band. The proof bypasses the earlier qualitative Floquet torus closure and transcendence argument by exploiting the specific nonreal mixed kick phase and the bare second chronological recurrence, with explicit coefficient-norm control.
