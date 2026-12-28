# Improved \(N^{-6}\) actual equal-offset norm gap by long polar Fourier extraction

**Companion to BGS-TRACE-1902.** Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Separate prospective improvement of the already audited polynomial \(N^{-22}\) theorem; do not overwrite that source.** Keep exactly its literal odd-dimensional native operator, equal-offset two-traceless range, \(D_j=(U_N\otimes U_N)^j D_0(U_N\otimes U_N)^{-j}\), and compression \(A\). All Weyl phases, stripped Taylor bounds, exact stripe functions \(G_s,F_s\), and native first jets referred to here are from §§1–3 of [the polynomial \(N^{-22}\) proof](native_equal_offset_polynomial_norm_gap.md). No new physical coupling or modified Floquet matrix is used. The auxiliary polar matrices are functions of the three actual chronological generators, used only to estimate their commutants.

**Theorem.** For all sufficiently large odd \(N\),
\[
                    \boxed{\quad\|A^2\|\le1-10^{-200}N^{-6}.\quad}         \tag{1}
\]
Consequently the true norm powers satisfy \(\|A^m\|\le\exp(-10^{-200}N^{-6}\lfloor m/2\rfloor)\). The improvement comes from replacing repeated \(N\)-scaled derivations by exact long conjugation averages, whose action on smooth low Weyl polynomials remains uniformly controlled. This is a true polynomial dimension-time bound but still far from the Heisenberg scale. The earlier \(N^{-22}\) proof remains a separate fallback.

## 1. Analytic long-power lemma (no \(N\tau\) assumption)

Use exactly the twisted \(\ell^1\) Fourier algebra of the preceding proof, with \(\|B\|_\rho=\sum |B_k|e^{\rho|k|_1}\) and bare Weyl phase conjugation preserving all such norms. Let \(C\) be any single tensor Weyl and \(J=\exp K\) a nearby unitary in this algebra (\(K\) evaluated matrix skew-Hermitian), \(\|K\|_\rho\le b\). Take \(U=JC\). For \(\rho>\rho_0>\rho_1>0\), \(m\le N\) nonnegative integer, and any \(O\) at radius \(\rho_0\),
\[
 \|\operatorname{Ad}(U)^m O-\operatorname{Ad}(C)^m O\|_{\rho_1}
     \le \frac{c_0 b}{1-c_0 b}\,\|O\|_{\rho_0},
 \quad c_0=\frac{2\pi}{e(\rho-\rho_0)(\rho_0-\rho_1)},\quad c_0 b<1 .       \tag{2}
\]
Here \(e\) in the denominator is Euler's number. This compares the conjugation on analytic observables, not the unitaries themselves in operator norm after \(N\) powers.

Proof: let \(K_j=\operatorname{Ad}(C)^jK\), so \(\|K_j\|_\rho\le b\). Then \(U^m=\prod_{j=0}^{m-1}\exp K_j\,C^m\) and its adjoint is the corresponding product of \(\exp(\operatorname{ad}K_j)\) on \(\operatorname{Ad}(C)^m O\). For \(\sigma\le\rho_0\), \(h>0\),
\[
  \|[K_j,O]\|_{\sigma-h}
     \le\frac{2\pi b}{N e^2(\rho-\rho_0)h}\|O\|_\sigma .
\]
Indeed each Weyl commutator has factor at most \(2\pi |k|_1|l|_1/N\), and the \(K_j\) label derivative is paid from the fixed external analytic margin \(\rho-\rho_0\), leaving only one derivative loss \(h\) on the observable. For any total \(q\ge1\) commutators, allocate each a radius decrement \(h=(\rho_0-\rho_1)/q\). In the ordered expansion of \(m\) exponentials, the sum of coefficients with total order \(q\) is \(m^q/q!\), by the multinomial identity. The total norm bound is therefore
\[
 \left(\frac{2\pi b q}{N e^2(\rho-\rho_0)(\rho_0-\rho_1)}\right)^q
       \frac{m^q}{q!}\|O\|_{\rho_0}
 \le (c_0 b)^q\|O\|_{\rho_0},
\]
using \(m\le N\) and \(q^q/q!\le e^q\) (from \(\log q!\ge q\log q-q\)). Summing the convergent geometric series proves (2). The ordered series represents the actual matrix product because each exponential's norm series is absolutely convergent at fixed \(N\), finite product, and the total homogeneous regrouping above is absolutely convergent at the reduced radius. This proves a controlled deformation even for a number of powers proportional to \(N\); no uncontrolled loss per clock is accumulated.

We will use unitary polars in the same algebra. If \(E=L C\), \(\|L-I\|_\rho\le\delta<10^{-3}\), define
\[
   P(E)=E(E^*E)^{-1/2}=J C,\qquad J=L(L^*L)^{-1/2}.
\]
The inverse square root is given by the binomial series about the identity; \(\|L^*L-I\|_\rho\le2\delta+\delta^2\le3\delta\). The absolute series gives \(\|(L^*L)^{-1/2}-I\|_\rho\le2(3\delta)\), hence \(\|J-I\|_\rho\le10\delta\). Its logarithm \(K=\log J\) is given by its convergent series, \(\|K\|_\rho\le20\delta\). Evaluation produces an exactly unitary polar, and its logarithm is skew-Hermitian because the evaluated unitary is within norm \(<1/2\) of identity and the power series agrees with its principal spectral logarithm. This avoids any assumption of an approximate bare group representation on all high-frequency matrices.

We also need the actual defect cost. If \(X\) has \(\max(\|[X,E]\|_{\rm HS},\|[X,E^*]\|_{\rm HS})\le e_E\), then
\[
                   \|[X,P(E)]\|_{\rm HS}\le10 e_E.                      \tag{3}
\]
The matrix factors \(\|E\|_{\rm op}\le2\), \(S=E^*E-I\) has norm \(<.01\), \(\|[X,S]\|\le4e_E\); the binomial derivative absolute sum is \(.5(1-\|S\|)^{-3/2}<1\), and its value norm \(<2\). Thus the product commutator bound for \(E(1+S)^{-1/2}\) is \(2e_E+2\cdot4e_E\le10e_E\). This is an exact matrix result. If \(E\)'s construction has the stated bound in terms of actual chronological defects, its adjoint has the same bound, by applying the result to \(X^*\) and using unitary conjugate generators as in the preceding proof.

## 2. First long exact Fourier average: isolate the two shores

Recall \(E_0=L_0 C_v\), \(\|L_0-I\|_{.25}\le2\cdot10^{14}|\tau|\le2\cdot10^{-66}\). Let \(U_0=P(E_0)\); its \(K\) bound in §1 is \(b\le4\cdot10^{-65}\). Use (2) with radii \(\rho=.25,\rho_0=.20,\rho_1=.15\); \(c_0<1000\). For \(O=G_s(\tau)\) or \(F_s(\tau)\), both \(\|O\|_{.20}<10^{16}\) by the earlier un-interpolated jet bound, hence the long-power error for all \(0\le m<N\) is \(<8\cdot10^{-46}\) in radius .15.

For each selected label \(k=(s,b_*)\) take the actual Fourier average
\[
 \mathcal Q_k(O)=\frac1N\sum_{m=0}^{N-1} e_N[-m(4b_*-3s)]
                              \operatorname{Ad}(U_0)^m(O).
\]
Replacing \(U_0\) by bare \(C_v\) costs at most the just-proved \(8\cdot10^{-46}\), regardless of the number of powers. The bare average is precisely the coefficient selector of \(4b-3s\) modulo \(N\) on the first-order paired modes described in the preceding proof: their support \(b\in\mathcal B\) has no alias for \(N>200\). Replacing \(G_s(\tau),F_s(\tau)\) by their values at zero costs \(<2\cdot10^{-44}\) in the same radius by Cauchy on the previous disk \(R=10^{-20}\), since both holomorphic divided functions on the stated disk have norm at most \(10^{16}\). Their exact nonzero first-jet coefficients converge to the native limiting ones with discrepancy \(<10^9/N\) as already checked, without the interpolation polynomial. For \(N\ge10^{60}\) the additional error is \(<10^{-51}\). Thus the long-averaged \(G_{-1}\), \(F_{-1}\) at \(k_*=(-1,-1)\) have the same two leading grouped modes as the preceding proof, with absolute error \(<3\cdot10^{-44}\) in radius .15:
\[
 \alpha(W_{k_*}\otimes I+r I\otimes W_{-k_*}),\quad
 \beta(W_{k_*}\otimes I+ I\otimes W_{-k_*}),\qquad
 |1-r|=8/5,\ |\alpha|>.01,\ |\beta|>.1 .
\]
The native coefficients, \(r=e^{-2i\alpha_0}\) and the real transformed sum \(c_{(-1,-1)}+c_{(1,-1)}=3/1000\), are exactly those explicitly calculated in that proof. Normalize and solve the two equations to get \(A_1,A_2\) approximating \(W_{k_*}\otimes I,I\otimes W_{-k_*}\), each with error \(<10^{-39}\) in radius .15. The same average for \(G_{+1}\) at \(l=(1,0)\), divided by its nonzero known limiting coefficient, gives an operator \(G\) within \(10^{-39}\) of
\[
                 W_l\otimes I+r' I\otimes W_{-l},\qquad |r'|=1.
\]
There are no N-scaled interpolation derivations in this construction.

For \(X\) with \([D_0,X]=0\), retain \(e_X=\max_{j=1,2}\|[X,D_j]\|_{\rm HS}\). The original stripe/linear/inverse expressions \(G_s,F_s\) obey \(\|[X,G_s]\|,\|[X,F_s]\|\le10^{84}e_X\) at τ, as established in §4 of the preceding proof, and \(\|[X,E_0]\|,\|[X,E_0^*]\|\le e_X\) (adjoint by \(X^*\)). By (3), \(\|[X,U_0]\|\le10 e_X\). Hence taking the *actual* average \(\mathcal Q_k\) costs only one power of \(N\): by unitary telescoping,
\[
  \|[X,\mathcal Q_k(O)]\|\le\|[X,O]\|+2N\|O\|_{\rm op}\|[X,U_0]\|
                               \le10^{85}N e_X ,
\]
where \(\|O\|\le10^{16}\). Scaling and the two-equation solution increase the constant by at most \(10^3\), so all \(A_i,G\) defects (and their adjoints by \(X^*\)) are bounded by \(10^{88}N e_X\).

## 3. Second long average: split a different primitive without commutator derivatives

Polar-normalize \(A_1\) to \(U_1=P(A_1)\); write \(A_1=L_1(W_{k_*}\otimes I)\), with \(\|L_1-I\|_{.15}<2\cdot10^{-39}\) by the weighted norm and \(|k_*|_1=2\). The logarithmic nearby-unitary factor has bound \(b<4\cdot10^{-38}\) by §1. Apply (2) with \(\rho=.15,\rho_0=.13,\rho_1=.09\), \(c_0<3000\), and \(O=G\), \(\|G\|_{\rho_0}<3\). The long-power error is \(<10^{-33}\) for all \(m<N\).

The bare \(W_{k_*}\otimes I\) adjoint has nontrivial eigenphase \(e_N(\Omega(k_*,l))=e_N(1)\) on the first mode \(W_l\otimes I\), and phase one on the second mode \(I\otimes W_{-l}\). Therefore the **zero-frequency** actual average
\[
     G_2=\bar r' N^{-1}\sum_{m=0}^{N-1}\operatorname{Ad}(U_1)^m G
\]
is within \(10^{-32}\) in radius .09 of \(I\otimes W_{-l}\) (bare sum cancels the first mode exactly, and use the small initial error of \(G\)). Then \(G_1=G-r'G_2\) approximates \(W_l\otimes I\), with error \(<2\cdot10^{-32}\). Multiplication by the earlier approximants \(A_1,A_2\) and removal of the exact Weyl multiplication phase now gives \(W_{k_*+l}\otimes I=W_{(0,-1)}\otimes I\) and \(I\otimes W_{-k_*-l}=I\otimes W_{(0,1)}\). These products need no scaled commutator. Adjoints give the four primitive Weyls with all errors \(<10^{-30}\) in radius .09, and consequently weighted first-moment coefficient error \(<10^{-29}<1/2\).

By (3), \(\|[X,U_1]\|\le10^{89} N e_X\). The second actual average gives \(\|[X,G_2]\|\le10^{88}N e_X+2N\cdot3\cdot10^{89}N e_X\le10^{91}N^2e_X\). Subtracting and multiplying, using the bounded operator norms \(<3\) and their adjoint bounds, gives for all four primitive approximants \(\widetilde W_i\),
\[
             \|[X,\widetilde W_i]\|\le10^{94}N^2e_X.                     \tag{4}
\]
All calculations take place on the actual finite matrix algebra. This proof never compares a near-identity factor's \(N\)-th power in raw op norm to the identity; (2) on analytic observables is the crucial replacement.

## 4. Absorption, primitive Poincaré and the actual two-step monitor

Exactly as in the earlier proof, put \(M_X=\max_i\|[X,W_i]\|\) for the four elementary one-shore Weyls. Every tensor Weyl label \(k\) is a scalar times the corresponding primitive word, so \(\|[X,W_k]\|\le |k|_1 M_X\). The just-proved weighted first-moment approximation errors absorb in (4), yielding \(M_X\le2\cdot10^{94}N^2 e_X\). Primitive-Weyl Parseval for scalar-orthogonal \(X\) gives \(M_X\ge2N^{-1}\|X\|\). Thus for \([D_0,X]=0\),
\[
                  e_X\ge 10^{-94}N^{-3}\|X\| .                            \tag{5}
\]
For \(X\) a unit vector of the true equal-offset two-traceless range and \(Y=A^2 X\), the exact orthogonal projection computation of §5 in the previous proof gives \([Y,D_0]=0\), \(\|Y\|^2=1-L_{\rm loss}\), \(\max_{j=1,2}\|[Y,D_j]\|\le5\sqrt{L_{\rm loss}}\), and \(Y\perp I\otimes I\). If \(L_{\rm loss}\le1/2\), (5) implies \(5\sqrt{L_{\rm loss}}\ge10^{-94}N^{-3}/\sqrt2\); else the bound is trivial. Thus \(L_{\rm loss}\ge10^{-190}N^{-6}\), and the square-root inequality gives (1) with the stated still more conservative constant \(10^{-200}\).

This uses true two-step contraction, not exact peripheral eigenvalues or a pseudospectral estimate. The improvement reduces the time scale of sufficient decay from \(N^{22}\log N\) to \(N^6\log N\) (constant depending on the literal map). Both remain much longer than the Heisenberg band; no full native form-factor evaluation is asserted.
