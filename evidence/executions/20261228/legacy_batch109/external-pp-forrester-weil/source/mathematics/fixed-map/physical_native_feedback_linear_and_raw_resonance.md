# Signed linearization and resonance compensation for the physical orbit phase

Original fixed-\(\tau\) zero-character Weyl family \(U_N\), odd \(N\) (thus literal \(41^n\)); \(w(t)=16(1-4|t-3/2|)^2_+\), \(\mathcal V_N(V)=\sum_m w(m/N)|\operatorname{tr}_N V^m|^2\). Use the same [physical lift](physical_native_corrected_prequantum_bridge.md) and its [finite-history unitary comparison](physical_native_uncorrected_orbit_spectral_response.md). **BGS-TRACE-848.** There is no new native computation or claim of \(o(1)\) removal or \(8/3\). The genuinely signed linear term is isolated unconditionally to an error \(O(N/(\log N)^2)\); its value still requires an estimate.

## 1. Whole phase response linearized one more half logarithm

Let \(A_N=Q_N(a_T)\) be the actual real finite-history generator in TRACE-847 (T a small multiple of log N). Write \(A=A_N-\operatorname{tr}_N(A_N)I\) since any common scalar rotation cancels from \(\mathcal V_N\). For any fixed bounded \(\lambda\), put \(V_\lambda=e^{i\lambda A/N}U_N\). The physically corrected band is \(\lambda=0\) and b-free band \(\lambda=-1\), up to a common rotation and the stated \(O(N^{-1-\delta})\) norm match. The exact signed derivative at the physical endpoint is
\[
  D_N(A)=-2\sum_m (m/N) w(m/N)\,\Im\bigl[
    \overline{\operatorname{tr}_N U_N^m}\,\operatorname{tr}_N(AU_N^m)\bigr].
\tag{1}
\]
It is unchanged by replacing \(A\) by a conjugation average of any finite depth. In fact set \(J=\lfloor c\log N\rfloor\) and
\[
 B=J^{-1}\sum_{k=0}^{J-1}\operatorname{Ad}_{U_N}^kA,\quad
 X=J^{-1}\sum_{k=0}^{J-2}(J-1-k)\operatorname{Ad}_{U_N}^kA.
\]
Then \(X-\operatorname{Ad}_{U_N}X=A-B\), \(\|B\|=O(1)\), \(\|X\|=O(J)\). Just as in the actual finite-history variance proof (fixed-order symbol calculus and \(\sup_T\|a_T\|_{C^\alpha}<\infty\), logarithmic time Egorov, mixing of area), \(\|B\|_{2,N}^2\le C/J\); this norm is the normalized HS norm, not merely the variance of the diagonal. Applying the scalar power series with its second-order norm remainder to each exponential gives uniformly for bounded \(\lambda\)
\[
 \left\|e^{-i\lambda X/N}V_\lambda e^{i\lambda X/N}-e^{i\lambda B/N}U_N\right\|
             \le C_\lambda J^2/N^2.
\]
Both approximants here are unitary. By TRACE-765 §K (or the normalized single-resolvent \(\ell^2\) trace comparison), their canonical difference costs \(O(J^2G(U_N)/N)=O(\log N)\), since the Poisson pair moment \(G(U_N)=O(N/\log N)\) by TRACE-115. The base unitary slightly moved by \(O(1/N)\) has comparable \(G\). Similarity on the left preserves every trace exactly.

Write \(W_\lambda=e^{i\lambda B/N}U_N\). In its moving instantaneous eigenbasis put \(x_i=N\theta_i\) in radians (locally continuous lift), \(B_{ij}\) its entries, and
\[
 k(t)=N^{-1}\sum_m w(m/N)\cos(mt/N),\quad F_i=\sum_j k'(x_i-x_j),\quad
 R_i=\sum_j\bigl[1+d_N(x_i-x_j)^2\bigr]^{-1}.
\]
Here \(d_N\) is shortest distance mod \(2\pi N\). For the non-smooth tent, each function \(t^\ell w(t)\), \(\ell=0,1,2\), has continuous compact support and piecewise derivative of bounded variation; the absolute sum of second differences on the mesh \(1/N\) is at most \(\operatorname{TV}((t^\ell w)')/N\). Twice summing by parts gives \(|k^{(\ell)}(t)|\le C/(1+d_N(t)^2)\). The original short-log trace bound + positive Fejér gives \(R_i\le C N/\log N\), uniformly in \(\lambda\), since the path has a matched maximum angular move \(O(1/N)\).

For simple spectrum, differentiating the eigenvalue equation gives \(x_i'=B_{ii}\) and
\[
 x_i''=\frac1N\sum_{j\ne i}|B_{ij}|^2\cot\!\left(\frac{x_i-x_j}{2N}\right).
\]
For example, the offdiagonal component of the eigenvector derivative is \(i B_{ji}/[N(1-e^{-i(\theta_i-\theta_j)})]\); taking twice its real pairing with \(B_{ij}\) gives the displayed cotangent and sign. Then the exact full energy Hessian is
\[
 \mathcal V_N''(W_\lambda)=
  N^{-1}\sum_{i,j}k''(x_i-x_j)(B_{ii}-B_{jj})^2
  +2N^{-2}\sum_{i<j}|B_{ij}|^2\cot\big((x_i-x_j)/(2N)\big)(F_i-F_j).
\tag{2}
\]
There are no diagonal-only spectral assumptions in the bound. If \(d_N(x_i-x_j)\le1\), integrate \(k''\) over the shortest segment and use comparable Poisson denominator to get \(|F_i-F_j|\le C d_N(x_i-x_j)(R_i+R_j)\). If \(d_N\ge1\) use \(|F_i|+|F_j|\le C(R_i+R_j)\). Since \(N^{-1}|\cot|\le C/d_N\), both cases give \(|\cot(F_i-F_j)/N|\le C(R_i+R_j)\). Diagonal term has the same weighted estimate by \((a-b)^2\le 2a^2+2b^2\). Thus
\[
 |\mathcal V_N''(W_\lambda)|
 \le C N^{-1}\sum_i R_i\langle \psi_i,B^2\psi_i\rangle
 \le C(\max_i R_i)\|B\|_{2,N}^2=O(N/(\log N)^2).
\tag{3}
\]
For degeneracies, approximate the unitary at the clock endpoint while keeping B fixed, apply simple-spectrum algebra there, and pass in the second derivative of the finite trace polynomial and maximum-load bound. No eigenvector regularity or small denominators survive in (3).

Integrate (3) and use (1), which is exact also with B. Let \(P_{N,s}(m)\) be the same corrected graph trace, with coefficient s b/N. Then uniformly for bounded real s,
\[
 N^{-2}\sum_m w(m/N)|P_{N,s}(m)|^2-\mathcal V_N(U_N)
       =(s-1)D_N(A)+O(N/(\log N)^2).
\tag{4}
\]
Indeed the \(O(\log N)\) gauge match, \(O(N^{1-\delta}/\log N)\) true band-to-unitary comparison, and exponentially small graph error are absorbed. This does not improve the order of the full difference unless one independently bounds the **signed first variation**. Known TRACE-410 frame and the physical Abel cap yield \(D_N=O(N/(\log N)^{3/2})\); they cannot set it to zero. A unitary symmetry taking \(U\mapsto e^{i\alpha}U^*\), \(A\mapsto A\) would force \(D_N=0\), but exact all-power projective reflection is excluded at these original odd N (TRACE-779), so do not import a time-reversal-based sign. Exchanging pair shores flips both the phase difference and marked difference, leaving the derivative even rather than cancelling it.

## 2. A sign on truly isolated tight clusters, not on the full spectrum

Let C be a group of q phases, all in a single unfolded arc of width \(\ell<\pi/(2\cdot7/4)\) throughout a parameter interval, with other phases at shortest unfolded distance at least g>0. Restrict energy to both indices in C, call it \(\mathcal V_C\). Then \(k''\le-c_\ell<0\) on their differences for large N (positive Riemann sum of \(t^2 w(t)\) and \(\cos(t x)\ge c_\ell\)). In (2) keep C in the forces, and keep the accelerations from all B couplings. The internal \(i,j\in C\) Hessian contribution is
\[
 -c_\ell q N^{-1}
 \left(\sum_{i\in C}(B_{ii}-\bar B_C)^2+
              \sum_{i\ne j\in C}|B_{ij}|^2\right),
\]
as an upper bound (adjust the constant). For the diagonal speeds this uses
\(\sum_{ij\in C}(B_{ii}-B_{jj})^2=2q\sum_i(B_{ii}-\bar B_C)^2\).
For offdiagonal couplings, \(F_i-F_j=(x_i-x_j)\int_0^1\sum_{r\in C}k''(x_j+t(x_i-x_j)-x_r)\,dt\), and \((x_i-x_j)\cot((x_i-x_j)/(2N))/N\) is positive and uniformly bounded below by \(1\) in the arc. Outside couplings enter with \(F_i\cot((x_i-x_j)/(2N))\). Use \(|F_i|\le C q\ell\) since \(k'(0)=0\), and \(|\cot|/N\le C/g\). Therefore
\[
 \mathcal V_C''\le -c_\ell \frac qN
     \left\|B_{CC}-q^{-1}\operatorname{Tr}(B_{CC})I_C\right\|_F^2
       + C\frac{q\ell}{Ng}\|B_{C\bar C}\|_F^2 .
\tag{5}
\]
In particular a genuinely reducing block gives a strictly concave internal energy unless B is scalar on it; if all its angles agree at the base, its first derivative vanishes and the correction decreases its internal contribution to quadratic order. For coincident labels the separated cluster's Riesz-trace energy is analytic near this parameter and follows by approximating the internal eigenangles by simple ones with the external gap retained. Neither spectral block reduction nor the required cluster/density control is shown for the actual map. This sign is only a local diagnostic, not valid for the off-cluster whole-band contribution.

## 3. The exact graph-energy Hessian itself, by analytic comparison

The Hessian rate in (3) also holds for the actual unmasked graph sum, not merely the auxiliary unitary. Let \(s\) denote the scalar multiplier and define \(\mathcal E_N(s)=N^{-2}\sum_m w(m/N)P_{N,s}(m)\overline{P_{N,\bar s}(m)}\), holomorphic. For any fixed bounded complex s disk the real-packet/Duhamel estimates of TRACE-765 and TRACE-778/847 apply to the scalar polynomial insertion of size O(1/N), with the same norms (use \(|s|\) and absolutely convergent Duhamel; for a complex phase b the graph radial exponent is bounded by \(e^{C_s m/N}\)). The same fixed spectral gaps and uniform matrix Taylor estimates hold there, as does the graph trace tail \(O(e^{-c m})\) in normalized traces for m comparable to N. Parity in transverse ε does not require s real. The finite-history symbol \(Q(a_T)\) remains Hermitian and independent of s, hence the analytic matrix match \(B_s=e^{i(s-1)Q(a_T)/N}U+O(N^{-1-\delta})\) is uniform there. The unitary cohomological conjugacy used in §1 is a bounded invertible similarity for complex s, and the same Taylor product estimate costs \(O(J^2/N^2)\); no need for the similarity to be unitary off the real axis. The common rotation cancels from the holomorphic trace square as well, since the scalar mean of \(A_N\) is real.

For completeness the near-unitary \(\ell^2\) trace comparison works between **two** arbitrary matrices \(X,Y\) at op-distance \(\le K/N\) from a common unitary \(U\), with \(\delta=\|X-Y\|\), to accommodate complex s. Interpolate \(X_t=X+t(Y-X)\), use \(|z|=r=e^{-a/N}\) with fixed \(a>2K+2\), and exact \(R_t=R_U(I-z(X_t-U)R_U)^{-1}\). Then \(\|R_t\|_{2,N}\le2\|R_U\|_{2,N}\). For \(E=Y-X\) the leading tr_N\(E R_U\) has L² bound \(\delta\sqrt{G_{2a}(U)}\) by the diagonal Poisson identity; the error \(\operatorname{tr}_N(E z R_U(X_t-U)R_t)\) has pointwise bound \(2\delta (K/N)\|R_U\|_{2,N}^2\), and its L² norm is bounded by \(C\delta\sqrt{G_{2a}}\) since \(\|R_U\|_{2,N}^2=(1-r^2)^{-1}P_r*\mu_U\). Parseval, cyclic differentiation of the trace powers and integration imply \(\ell^2_{m\le C N}\) normalized trace difference \(O(N\delta\sqrt G)\); each endpoint's \(\ell^2\) norm is \(O(\sqrt G)\) by comparison to U. The same product estimate holds when Y and X are evaluated at bar s in the conjugated factor. This supplies a uniform **holomorphic** energy comparison of size \(O(N\delta G)\). Applying Cauchy on circles of a fixed smaller radius around bounded real s makes the \(O(\log N+N^{1-\delta}/\log N)\) band/gauge errors propagate to the first and second derivatives. Hence the exact unmasked \(\mathcal E_N''(s)=O(N/\log^2 N)\) for bounded real s and \(\mathcal E_N'(1)=D_N(A)+O(\log N+N^{1-\delta}/\log N)\). In particular the opposite exponential thin-layer second derivatives in §5 must compensate in the genuine graph trace, not just in a unitary surrogate. No estimate stronger than current cap for the first derivative, and no full limit claim.

## 4. The true feedback mark and its positive half-pressure variance

Let \(H=\operatorname{id}+u\) conjugate bare \(L\) to \(F\), with \(\|u\|_{\mathcal A}<10^{14}\tau\), TRACE-625 §3 / primitive-diagonal note §2. Here \(\mathcal A\) is ordinary bare Fourier \(\ell^1\), stable under products and isometric composition with \(L^{\pm1}\). The finite lift of TRACE-765 §C has an invariant real vertical graph \(\beta_\infty\), and in fact its pullback by H belongs to \(\mathcal A\), not merely to a Hölder space. Prove it directly on the fixed point equation: along the kick solve \(C_t L H(z)=Lz+u_t(z)\) in \(\mathcal A\), \(\dot u_t=X_g(Lz+u_t)\). For the finitely many Fourier labels in g, \(\|e(d\cdot (Lz+u_t))\|_{\mathcal A}\le\exp(2\pi|d|_1\|u_t\|_{\mathcal A})\). The derivative estimate gains only \(2\pi|d|_1\); with the small initial \(u_0=L u\), the \([0,\tau]\) solution stays below \(10^{16}\tau\) in norm (use \(|d|<10,\sum |g_d|<2\)). The same estimates together with the absolute polynomial coefficient bounds of TRACE-765 §D put the vertical kick and its first derivative in the Wiener ball of radius \(1/2\) at uniform losses bounded by \(10^{21}\) per unit kick time. To see the coefficient conversion, multiply each weighted vertical polynomial coefficient by the horizontal \(\exp(2\pi|d|_1\|u_t\|_{\mathcal A})<2\) and apply the Banach algebra product/derivative bound on vertical radius \(1/2\) versus the stated coefficient radius 2. Thus the kick Lipschitz factor is at most \(\exp(10^{21}\tau)\) and its displacement at 0 at most \(10^{21}\tau\). The bare vertical step contracts all components by \(\lambda^{-1}<.172\) (max-component norm); compose with \(L^{-1}\), which is isometric, to obtain an \(\mathcal A\)-graph contraction below .2. This gives the same graph as the unique small real continuous graph, and along real histories preserves the real-control slice of TRACE-765 §J. The central b integral divided by \(i\), denoted \(c(z)\), is then real Wiener by the same coefficient sums. It is also Hölder: the finite graph history converges in sup by .2^j with at most exponential derivative growth on the physical base; interpolate to a small Hölder exponent and then pull back by the Hölder H. For periodic roots \(C_{m,H(z)}=S_m c(z)\) exactly because the invariant graph gives the unique cyclic fibre.

The pressure \(p(t)=P_L(-\phi/2+tc)\) has \(p''(0)=\sigma_c^2>0\). On a primitive mixing Markov code use Parry–Pollicott Ch. 4, Props. 4.11–4.12 ([primary PDF, printed pp. 61–62](https://numdam.org/item/AST_1990__187-188__1_0.pdf#page=66)): variance zero iff cohomologous to a constant. The same proof applies to the Hölder pullback on the code. Every toral periodic point has a periodic lift of period a multiple (the shift permutes the finite fibre under a full base period), so zero variance would force every physical period average \(C_m/m\) equal. TRACE-765 §I supplies two different fixed point \(C_1\)'s with difference \(>9000\tau\), contradicting that assertion. This argument uses the actual b, not the older separately defined Gaussian first jet.

## 5. True raw-action arcs, including the two separate responses

Use \(d_x=|\det(I-DF^m(x))|^{-1/2}\), \(Z_m=\sum_xd_x\),
\(v\) the half-weight in TRACE-625, and \(P=P_L(-\phi/2)>0\).
The auxiliary actions use the same level-one winding convention as
TRACE-625 and TRACE-827; the common metaplectic phase cancels on the
two shores. Under the product of independent laws \(d_x/Z_m\) define
\(\varphi=2\pi(A_y-A_x)\bmod 2\pi\) and
\(D=C_{m,y}-C_{m,x}\). The physical carrier is \(e^{iN\varphi}\),
not \(e^{i\varphi}\). In this section \(m\asymp N\).

At a periodic root the exact weight is
\[
 d_x=r_m(1-\lambda^{-m}\exp(2S_m v))^{-1},
 \qquad r_m=\lambda^{-m/2}\exp(S_m v)=\exp(-S_m\phi/2).
\]
The rightmost equality is asserted on periodic roots; the displayed
functions of \(v\) give the chosen Wiener extensions. The determinant
ratio in this formula has bounded Wiener norm and differs from \(1\)
exponentially in \(m\), since \(\|v\|_{\mathcal A}<10^{-3}\).
The periodic pressure expansion used in TRACE-802 §§2–3, applied to
\(-\phi/2+z c\) as in §4 and restricted to a small complex tilt disk,
gives
\[
 Z_m=e^{Pm}(1+O(e^{-c_0m})),\qquad
 \mathbb E e^{z C_{m,x}}=e^{m(p(z)-P)}(1+O(e^{-c_0m})).
\]
To remove Markov-boundary cycles and the determinant ratio for complex
\(z\), first bound their absolute contributions at the real tilt, then
shrink the complex disk so \(p(\Re z)-\Re p(z)\) is smaller than the
fixed relative gap. In particular with \(p''(0)=\sigma_c^2>0\),
uniformly on any bounded complex disk of \(s\),
\[
 \mathbb E e^{is C_{m,x}/N}\,\mathbb E e^{-is C_{m,x}/N}
       =1-\sigma_c^2 m s^2/N^2+O(N^{-2}).
\]

Here is the weighted raw-angular estimate needed for exponentially
small intervals. For \(0<|k|<K_0\) the normalized half-tilt Chern-twist
gap of [TRACE-828 §2](physical_native_raw_action_layers_and_alias_projection.md)
at the real potential \(-\phi/2\) persists after adding \(i\zeta c\).
Only \(\zeta=s/N\) and \(\zeta=\xi/\sqrt m\) are used; \(s\) is bounded
and \(\xi\) fixed. The same finite-power norm gap and periodic-cylinder
estimate apply uniformly over this finite collection of charges; the
action obstruction does not depend on the appended mark. Here the
exponentially small determinant correction can also be estimated by
absolute mass after the mark. For \(|k|\ge K_0\), use the exact
[TRACE-625](physical_native_exact_wiener_sector_harmonics.md) auxiliary
comb cap at \(|k|\). The multiplier carrying its exact Fresnel
amplitude to \(d_xe^{i\zeta C_{m,x}}\) has Wiener norm at most
\(\exp(Cm/|k|+C|\zeta|m\|c\|_\mathcal A+O(1))\).
Choose \(K_0\) fixed and large, so those costs are at most \(Pm/8\)
at large \(m\). Thus for a fixed \(0<\kappa\le 7P/8\) every nonzero
marked raw Fourier character on one shore is \(O((1+|k|)e^{-\kappa m})\).
The pair-law bound is the product of the one-shore coefficients
at opposite arguments, also for complex \(s\); it is an absolute
square only on the real axis.

For an arbitrary arc \(I\) convolve its indicator with the normalized
Jackson kernel of degree \(J_{\rm ang}\asymp e^{2\kappa m/3}\).
Unmarked positive Fejér gives \(O(1/J_{\rm ang})\) probability in an
interval of this size (its Fourier upper error is
\(O(J_{\rm ang}^2e^{-2\kappa m})\)); integrating the fourth-power tail
around both endpoints bounds the smoothed-indicator error by the
same order. Bounded complex \(s\) changes the integrand modulus by
\(O(1)\). With the physical carrier \(e^{iN\varphi}\), the exceptional
index is \(k=-N\); its Jackson multiplier misses 1 by \(O(N/J_{\rm ang})\)
and is multiplied by \(O(1/N)\). All other terms are bounded by
\[
 Ce^{-2\kappa m}\sum_{|k|\le 2J_{\rm ang}}
      \frac{|k+N|^2}{1+|k|}
 \le C e^{-2\kappa m}\big[J_{\rm ang}^2+N^2\log(2J_{\rm ang})\big].
\]
The marked arc moment therefore factors, up to \(O(e^{-2\kappa m/3})\),
as \(\left(\int_I e^{iN\varphi}d\varphi/(2\pi)\right)\)
times the product of the \(k=0\) mark factors. The same proof without
the carrier and with the mark \(e^{i\xi D/\sqrt m}\) uses the analogous
uniform bound for each fixed \(\xi\).

Fix \(0<\alpha<2\kappa/3\), and let \(I_+\) and \(I_-\) have full radian
width \(e^{-\alpha m}\), centered on \(0\) and \(\pi\), respectively.
The conditional law of \(D/\sqrt m\) on either arc tends to
\(\mathcal N(0,2\sigma_c^2)\); divide the marked estimate by its
arc probability and use the analytic pressure expansion. This excludes
locking on the scale \(\sqrt m\), not the separate true statement
\(D/N=O_{\mathbb P}(N^{-1/2})\) for \(m\asymp N\).

Because \(N\) is odd, the physical carrier's cosine tends to \(1\)
and \(-1\), respectively, there. Subtract the \(s=0\) estimate from
\(s=1\) and take real parts. The exact selected correction from adding
\(b/N\) satisfies
\[
  \sum_{\varphi\in I_\pm}d_xd_y
     \Re\{e^{iN\varphi}(e^{iD/N}-1)\}
   =\mp\frac{\sigma_c^2 m}{2\pi N^2}e^{(2P-\alpha)m}(1+o(1)).
\]
With an analytic product replacing the real part (average the paired
two shore orientations), Cauchy's estimate applies on bounded \(s\)
disks: the selected second derivatives have the same formula with
twice the leading coefficient. Same-cycle pairs contribute zero to
the responses. Removing imprimitive shores changes them by \(O(Z_m)\)
(the one-shore absolute imprimitive weight is \(O(1)\), by the
double-repeat pressure bound); \(\alpha<P\) makes that negligible.
For conditional laws, same-primitive-cycle mass is \(O(m)\) by pressure
at the squared weight, also negligible at the angular scale used.

Consequently even a very narrow raw-action arc does not justify
termwise dismissal of the actual phase feedback. Each separately
selected exponential response must be compensated by its complement:
the unmasked response has the polynomial estimate in §1 (and the
unmasked Hessian the bound in §3). This does **not** assert an
exponential response in the complement of the union of the two arcs.
TRACE-828 already had raw arcs and opposite signs for a selected
sector energy, not for the response to the true feedback, its positive
variance, or its conditional Gaussian law. Neither the sign of the
unselected first variation nor the physical limit \(8/3\) is obtained.
