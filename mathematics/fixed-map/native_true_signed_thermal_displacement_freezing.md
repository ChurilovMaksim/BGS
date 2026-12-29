# Signed thermal freezing in displacement variation, including the intrinsically decoded full matching

Use the genuine fixed W6 rooted coefficients \(\beta_X=\beta_{N,m}(\mathfrak h X)\) over the bare periodic group \(G_m=\operatorname{Fix}L^m\) of the native cat \(L\), all large odd \(N\) and \(N<m<2N\). All original phases and proper repetitions are included. Set \(b_X=|\beta_X|\), \(D_m=\sum_X b_X^2=1+O(e^{-c m})\), \(\ell=\log(2N)\). Choose **any** nonnegative Hölder \(v\) on the bare torus vanishing exactly at 0, not necessarily even. Measure true root pairs with the physical sensor
\[
 V(\mathfrak h X,\mathfrak h Y)=v(Y-X),\quad
 E(a)=\sum_{j=0}^{m-1}v(L^j a),\quad w(a)=e^{-K E(a)} .
\]
This is a fixed physical Hölder sensor in the actual nonlinear system, e.g. take \(v(u)=2-\cos(2\pi u_1)-\cos(2\pi u_2)\); its physical expression need not be analytic or invariant under physical translations. More generally the same conclusions hold if the pullback of a physical nonnegative Hölder sensor, with the same exact diagonal zero set, is \(v(Y-X)+B(LX,LY)-B(X,Y)\) for a fixed Hölder \(B\). On true closed pairs its whole energy is **exactly** \(E(Y-X)\), by telescoping. This is a restriction on the observable, not a phase approximation or a change of map.

Put \(\Delta=\min_{u\ne0}\sum_{j\in\mathbb Z}v(L^j u)>0\) over homoclinic torus displacements and let \(\mathcal G\) be the finite nonempty set of minimizing time-shift classes, as in the actual homoclinic theorem and its ground-gas refinement (AH 72296cfe, CG ab159e0c). Define the true signed aligned marginal and its off-zero counting variation by
\[
 p_K(a)=w(a)\sum_{X\in G_m}\beta_X\overline{\beta_{X+a}},
 \qquad S_m(K)=\sum_{a\ne0}|p_K(a)| .
\]
The inner (center-root) summation here is signed. The left side is already maximized over **all** complex displacement tests of modulus at most one, with no Fourier regularity, no sparse-itinerary restriction, and no need to identify the ground species individually.

**Theorem 1 (half-temperature comparison).** There exist \(B_0,c,C>0\), depending on the fixed map and sensor, for which
\[
 \begin{split}
 K\ge[\log\ell+B_0]/(2\Delta)&\quad\Longrightarrow\quad
       S_m(K)\le C e^{-c m/\ell},\\
 K\ge\kappa\ell&\quad\Longrightarrow\quad
       S_m(K)\le C_\kappa e^{-c_\kappa m}\quad(\text{every fixed }\kappa>0).
 \end{split}                                                         \tag{1}
\]
In particular \(p_K\) differs from \(D_m\delta_0\) by that small signed-measure norm. The double-log condition is a **sufficient** regime, not an asserted sharp threshold. It is far warmer than positive total-variation isolation. At \(K=[\log\ell+B]/(2\Delta)\) for any fixed \(B\ge B_0\), the actual term-by-term absolute aligned mass \(Z_m(K)=\sum_{X,Y}b_X b_Y w(Y-X)\) satisfies
\[
 \log[Z_m(K)/D_m]\sim c_{\rm ph}e^{-B/2}\,m/\sqrt{\ell},\qquad c_{\rm ph}>0.          \tag{2}
\]
Thus phase cancellation and positive-mass growth apply to the **same** detector at the **same** clocks; arbitrary rootwise testing, as opposed to displacement testing, cannot satisfy (1).

**Theorem 2 (deterministically decoded all-shore signed measure).** For \(r\) positive and \(r\) negative labeled shores take the once-counted positive Boolean matching mask
\[
 W_s(X,Y)=w(L^sY-X),\quad U(X,Y)=1-\prod_{s=0}^{m-1}(1-W_s),\quad
 T_\sigma=\prod_i U(X_i,Y_{\sigma(i)}),\quad U_r=1-\prod_{\sigma\in S_r}(1-T_\sigma).
\]
On each actual tuple decode \(\hat\sigma\) maximizing \(T_\sigma\), then each \(\hat s_i\) maximizing \(W_s(X_i,Y_{\hat\sigma(i)})\), breaking ties by any fixed deterministic rule. Set \(\hat a_i=L^{\hat s_i}Y_{\hat\sigma(i)}-X_i\).
Push the genuine signed or complex density \(U_r\prod_i\beta_{X_i}\overline{\beta_{Y_i}}\) forward to \((\hat\sigma,\hat{\mathbf s},\hat{\mathbf a})\), and divide by \(M_{m,r}\), the original positive once-counted *hard geometric multiset* mass. Denote the resulting measure by \(\zeta\); it need not be nonnegative and its total mass is not assumed to be one. Let \(\Pi_{m,r}\) be uniform permutation and independent uniform \(m\)-clock lag in each labeled pair, times the point mass at \(\mathbf a=\mathbf0\). There is a fixed \(\varepsilon_0>0\) such that for every \(\log(1+r)=o(m)\) with \(r e^{-K\Delta}\le\varepsilon_0\), one has
\[
 \begin{array}{ll}
 K\ge[\log\ell+B_0]/(2\Delta):&
          \|\zeta-\Pi_{m,r}\|_1 \le C e^{-c m/\ell},\\
 K\ge\kappa\ell\quad(\kappa>0\ {\rm fixed}):&
          \|\zeta-\Pi_{m,r}\|_1\le C_\kappa e^{-c_\kappa m}.
 \end{array}                                                         \tag{3}
\]
Constants may be decreased to absorb the declared subexponential growth; onset may depend on the sequence. These are simultaneous bounds over every unit-bounded complex test of the decoded permutation, lags and **full displacement vector**, hence also its full recovered pulse histories. They do not include arbitrary tests reading the center roots.

For clarity, let \(a_{\rm ph}(K)=c_{\rm ph}e^{-K\Delta}\) be the actual physical ground activity here. At every \(mr a_{\rm ph}(K)\to\Lambda\in(0,\infty)\), \(\log(1+r)=o(m)\), the stronger line of (3) holds. The unsigned law of the same intrinsic decoded measurement from 418971f2 has nonempty probability tending to \(1-e^{-\Lambda}\) and its pooled activation process is Poisson. In original hard-mass units its **positive** nonempty mass tends to \(e^\Lambda-1\), whereas its full **signed displacement variation on the nonempty event** is \(O(e^{-c m})\). This is not a signed Poisson approximation; it is signed concentration on absence of activation, despite a nontrivial observed unsigned gas.

## 1. Phase-bearing input and small positive class pressure

Let \(C_m(a)=\sum_X\beta_{X+a}\overline{\beta_X}\), in the full ordinary winding convention; thus \(p_K(a)=w(a)\overline{C_m(a)}\). We use two distinctly phase-bearing inputs. The maintained physical_logarithmic_blank_winding_suppression_2026-12-04.md, theorem and §7 final paragraph, gives uniformly throughout this all-odd band
\[
 \sum_{a\ne0:\,\sigma(a)\le m/(1000\ell)} |C_m(a)|\le Ce^{-c m},
\]
where \(\sigma\) counts the nonzero wraps of the **original centered** lift \(z_j\in[-1/2,1/2)^2\) of \(L^ja\). This is an absolute sum *after* the center phases, unlike the long-blank union estimate in the same paper. Secondly exact all-character Bloch inversion and finite Parseval give
\[
 \sum_{a\in G_m}|C_m(a)|^2
  =\operatorname{mean}_{\chi\in\widehat G_m}|{\textstyle\sum_X}\chi(X)\beta_X|^4
  \le N^2D_m.                                                         \tag{4}
\]
Indeed each full allowed character labels a genuine \(N\)-dimensional unitary return up to a common phase; its trace has absolute value at most \(N\), and the quadratic Parseval mean is \(D_m\). Full twist selection, including nonprimitive sectors, is in §§1–2 of the preceding all-odd source; compare TRACE1862's full-prefix companion (4) for the same identity. No random-phase input, identification modulo a coprime quotient, or positivity of \(C_m\) occurs.

A nonzero centered wrap requires \(d(L^ja,0)\ge r_0>0\): if its sup norm is below \(1/(4\|L\|_\infty)\), the next \(L z_j\) is strictly inside the centered cell. Therefore \(E(a)\ge v_0\sigma(a)\), \(v_0=\min_{d(u,0)\ge r_0}v(u)>0\), on all displacements, also at half-cell ties. Only this simple witness uses the original centered chart; the optional shifted chart used to enumerate ground species does not redefine \(\sigma\).

Define the pure class partition \(\mathcal P_m(t)=\sum_{a\in G_m}e^{-t E(a)}\). The general toral pressure theorem cf8362ef (2), applied on the *same* torus to the homogeneous reference \(f=-\log\lambda\), \(b_X=e^{-m\log\lambda/2}\), gives
\[
 \log\mathcal P_m(t)
       =m |\mathcal G| e^{-t\Delta}(1+O(e^{-\eta t}))+O(e^{-cm})       \tag{5}
\]
for large \(t\), and \(m\) sufficiently large compared with \(1+t\). Indeed \(f\) has pressure zero; there is exactly zero modulus-correction error and \(B_u=0\). The normalized positive aligned partition is exactly \(\mathcal P_m(t)\), since for each \(a\) it has precisely \(|G_m|\) equally weighted pairs. The ground energy \(A_u(X)\) is constant for every \(X\) because the sensor is displacement-only, so all minimizing energies equal \(\Delta\) identically. This homogeneous partition counts classes for an upper bound and does **not** substitute homogeneous amplitudes in \(p_K\). For the true physical positive moduli instead \(f=-\phi\), so
\(c_{\rm ph}=\sum_{u\in\mathcal G}\int e^{B_u(X)}d\mu(X)\in(0,\infty)\)
and the comparison error in (5)'s actual \(Z_m/D_m\) analogue also includes \(O(1/N)\). This proves (2). For the coboundary extension all finite pair costs agree; alternatively the two-sided extra sum on a homoclinic also vanishes: \(B(X,X)\) is constant since it is a continuous \(L\)-invariant diagonal function, and both endpoint values approach that same constant by homoclinicity.

Choose \(t_*=(\log\ell)/\Delta\), so (5) gives \(\log\mathcal P_m(t_*)\le C_* m/\ell\) eventually with a fixed constant. Set \(h=m/(1000\ell)\). On high support \(\sigma>h\), if \(2K\ge t_*\) then
\[
 \sum_{\sigma>h}|C_m(a)|e^{-K E(a)}
 \le N\sqrt{D_m}\left[\sum_{\sigma>h} e^{-2K E(a)}\right]^{1/2}
 \le N\sqrt{D_m}\exp\left[\tfrac12\log\mathcal P_m(t_*)
                          -\tfrac12(2K-t_*)v_0 h\right].              \tag{6}
\]
For \(2K\Delta\ge\log\ell+B_0\), take \(B_0/\Delta\) strictly greater than \(1000(C_*+2)/v_0\); the right side is at most \(Ce^{-cm/\ell}\), since \(\ell=o(m/\ell)\). For \(K\ge\kappa\ell\), \(2K-t_*\ge\kappa\ell\) eventually, giving \(C_\kappa e^{-c_\kappa m}\). Adding the low-support input (where \(0\le w\le1\)) proves (1). In particular the factor 2 multiplying \(\Delta\) comes from actual all-twist squared phase control before the high-support pressure tilt. No sharpness of that factor is implied.

## 2. Transfer through the actual nonlinear matching union without paying a factorial

Let \(P_r=\sum U_r\prod b_{X_i}b_{Y_i}\) and \(Z=Z_m(K)\). The full Hellinger-decoding theorem 418971f2 (1) and joint-kernel assertion hold uniformly at \(K\ge K_0\), \(\log(1+r)=o(m)\). In positive probability units its intrinsic tuple with decoded labels has counting-TV error \(O(e^{-c_1m+o(m)})\) from a model of independent aligned draws with density \(b_X b_{Y'}w(Y'-X)/Z\), a uniform \(\sigma\) and independent uniform \(s_i\), and \(Y_{\sigma(i)}=L^{-s_i}Y'_i\). Moreover \(P_r=r!(mZ)^r(1+O(e^{-c_1m+o(m)}))\), \(M_{m,r}=r!(mD_m)^r(1+O(e^{-c_1m+o(m)}))\). Both approximations refer to genuine geometric multiplicities including repeats. Passing from probability TV to the unhalved \(\ell^1\) norm costs at most 2.

Multiply each tuple of **both** positive laws by its true phase \(\prod_i\beta_{X_i}\overline{\beta_{Y_i}}/(b_{X_i}b_{Y_i})\) (use zero at a zero modulus), and then push forward to the joint labels and differences. This costs no \(\ell^1\) norm. Under the reference law the phase is invariant under the reroot and permutation of the negative shore; actual orbit rotations have the same complex \(\beta\). The aligned *signed* displacement marginal is thus exactly \(p_K/Z\) for each pair independently. Including the two scalar normalizations above, or first using unnormalized mixture mass \(r!(mZ)^r\), gives
\[
 \left\|\zeta-\operatorname{Unif}_{\sigma,\mathbf s}
                         \otimes (p_K/D_m)^{\otimes r}\right\|_1
 \le C e^{-c_1m+o(m)}(Z/D_m)^r .                                      \tag{7}
\]
Here \(\|p_K\|_1\le Z\) controls normalization errors. A positive TV estimate *in units of \(P_r\)* cannot in general be used directly in hard units. This factor is essential.

For any \(a\), \(\sum_X b_X b_{X+a}\le D_m\) by finite translation and Cauchy, hence \(Z/D_m\le\mathcal P_m(K)\). By (5) and monotonicity,
\[
 r\log(Z/D_m)\le C m\,r e^{-\widetilde K\Delta}+C r e^{-c m},
 \quad \widetilde K=\min(K,m/B_1),
\]
for large fixed \(B_1\) meeting the separation requirement of (5). In the capped case \(re^{-m\Delta/B_1}=o(1)\), since \(\log(1+r)=o(m)\). Otherwise take the declared \(\varepsilon_0\) so small that \(C\varepsilon_0<c_1/4\). Thus (7) costs \(O(e^{-c' m})\) in actual hard units. In particular it costs no \(r!\) nor an untracked large unsigned factor. The resulting signed product has **exact** mass 1 on \(\mathbf a=0\), since \(p_K(0)=D_m\). By additivity of counting variation on the disjoint coordinate atoms,
\[
 \left\|(p_K/D_m)^{\otimes r}-\delta_{\mathbf0}\right\|_1
                         =(1+S_m(K)/D_m)^r-1 .                          \tag{8}
\]
Use (1) and \(\log(1+r)=o(m)\) when \(K\ge\kappa\ell\). For the first line of (3), if \(K<\ell\), then \(r\le\varepsilon_0e^{K\Delta}\le\varepsilon_0(2N)^\Delta\), so polynomially growing \(r\) is absorbed in its \(e^{-c m/\ell}\) bound; when \(K\ge\ell\) use the second line. This proves (3).

At \(mr a_{\rm ph}(K)\to\Lambda\), \(K=\Delta^{-1}(\log(mr)+O(1))\), so both the strong cooling line and \(r e^{-K\Delta}\le\varepsilon_0\) hold. A decoded vector is zero exactly on the hard multiset predicate: a true perfect hard match gives \(T_\sigma=1\); a maximizing product then has every \(U=1\), and \(U=1\) iff a lag has \(W_s=1\), i.e. exact equality. The converse follows by the decoded matching directly. This reasoning includes ties and imprimitive orbits. The unsigned activation assertions are those of 418971f2 Theorem 2; subtracting the empty atom and using (3) proves the stated contrast. At \(r=1\), the all-offset Boolean signed subtotal is \(M_{m,1}(1+O(e^{-c m/\ell}))\) even at the fixed-\(B\) strength of (2) where the unsigned subtotal diverges relative to it. When the sensor is even in displacement, this once-counted reroot-symmetric soft factor consequently retains the known matched \(+4\) after the canonical normalized clock sum, with no evaluation of the distinct complementary target \(-4/3\). Compare TRACE652 D2: that earlier signed theorem treats regular fixed-analytic masks, a compact Wiener class of tests, and an offset *sum*, not these arbitrary displacement marginals of the nonlinear matching union. Neither conclusion determines the unmasked pair law, Sine₂, or cancellation with arbitrary center-sensitive observations.
