# The critical coupling jets: an explicit induced strong limit, including phase-space observables

**Registry:** BGS-TRACE-2034. Scoped mathematical and finite verification; integrated exact-head checks remain required.

## 1. Statement

Let \(d\ge1\) be fixed and \(t_N\to0,\ N t_N^d\to s\ne0\) with finite real \(s\). Use all odd dimensions and the actual centered zero-characteristic \(K_N(t_N),M_N\) of TRACE-2024. The quotient \(G=J_d\) records classical word maps through the order-\(d\) coupling jet. Put \(\Lambda=\ker(J_d\to J_{d-1})\) and \(Q=J_{d-1}=G/\Lambda\). The group \(\Lambda\) is abelian (order-\(d\) elements commute modulo order \(d+1\)); \(Q\) has finite Følner sets as proved in TRACE-2032. No finite generation of \(\Lambda\) or finiteness of the groups is required.

For \(\ell\in\Lambda\), let \(h_\ell\) be the centered leading Hamiltonian coefficient in order \(d\) of any representing word, zero for the identity of \(\Lambda\). Define the character \(\chi_x(\ell)=\exp(is h_\ell(x))\), \(x\in\mathbb T^2\). Choose any section \(\sigma:Q\to G\) with \(\sigma(e)=e\), write \(\bar g\) for the quotient image, and put
\[
 c(g,a)=\sigma(\bar g a)^{-1}g\sigma(a)\in\Lambda,\qquad
 \rho_x(g)\delta_a=\chi_x(c(g,a))\delta_{\bar g a}
 \quad(a\in Q).
\]
The bare cat charge \(r(g)\in\mathbb Z\) descends to these groups. For a smooth torus symbol \(f\) and the cat pullback \(T_m\) defined by the exact ordinary-half Egorov convention, put
\[
 \Pi_x(f)\delta_a=(T_m^{-r(\sigma(a))} f)(x)\,\delta_a .
\]
Thus the comparison family acts on the concrete space \(\ell^2(Q)\), and a matrix coefficient adds the same fixed finite factor on both sides.

For every fixed finite collection of smooth torus observables and every fixed matrix Laurent \(*\)-polynomial \(P\) in the kick, cat and those observables (adjoints allowed; inverses only for unitary letters), the norm of the actual matrix expression tends to the following **deterministic supremum**:
\[
 \lim_N\|P(K_N(t_N),M_N,(\operatorname{Op}_N(f))_f)\|
   =\sup_{x\in\mathbb T^2}
       \|P(\rho_x(q),\rho_x(m),(\Pi_x(f))_f)\|.
\]
For a self-adjoint polynomial the finite spectra converge in Hausdorff distance to the closure of the union over \(x\) of the displayed family spectra. There is no averaging of the physical matrix in the definition of its norm. The formula is independent of the arbitrary section; it also follows from the proof that sections give unitarily equivalent fibers. At \(d=1\), choosing \(\sigma(j)=m^j\) in \(Q=J_0=\mathbb Z\), the cat is the bilateral shift and the kick is multiplication by \(j\mapsto\exp(is(T_m^{-j}g)(x))\), so this case is an explicit family along bare cat orbits. At higher critical orders one must retain the nontrivial extension cocycle and its character from the Hamiltonian jet. Merely using the unrestricted group norm of \(J_d\) would not in general enforce the phase data.

The assertion is for fixed observables/words and probes norm and macroscopic spectral support. It is not a local law or a Heisenberg-time assertion and does not give a new strong result at literal fixed coupling.

## 2. Top Hamiltonians, exact fiber representation and covariance

By TRACE-2024 the logarithmic generators of a product of two identity-at-zero word maps add to leading order when both have contact at least \(d\). More explicitly \(b^{uv}_t=b^u_t+T_u(t)b_t^v\), \(T_u(t)=I+O(t^d)\), and the coefficients of order \(d-1\) add, including when one coefficient is zero. Inversion negates that coefficient. All these Hamiltonians are normalized to exactly zero area mean. A word trivial in \(J_d\) has vanishing coefficient through order \(d\); consequently \(h_\ell\) is well-defined and additive, and \(\chi_x\) is a character. If \(g\) has bare charge \(r\), conjugating a top jet by \(g\) acts on its order-\(d\) derivation by the zero-time pullback \(T_m^r\). Indeed \(T_g(t)(I+t^d L_h+O(t^{d+1}))T_g(t)^{-1}=I+t^d L_{T_m^r h}+O(t^{d+1})\) on fixed smooth symbols. Centering removes the additive constant. This is consistent with the pullback convention used for \(\Pi_x\).

For every fixed element \(g\in G\) choose a word representative and call its actual unitary value \(V_N(g)\). All group products are preserved up to \(o_{\rm op}(1)\) for fixed letters, because every kernel word of the evaluation to \(J_d\) has contact higher than \(d\) and tends to \(I\) in norm by TRACE-2024. Its critical-case estimate gives the stronger top information
\[
       V_N(\ell)=\operatorname{Op}_N(\chi_\bullet(\ell))+o_{\rm op}(1)
          \quad (\ell\in\Lambda).
\]
This statement is about the full operator, not its trace. For any fixed smooth \(f\), fixed-word Egorov and \(t_N\to0\) give
\[
 V_N(g)\operatorname{Op}_N(f)V_N(g)^*
     =\operatorname{Op}_N(T_m^{r(g)}f)+o_{\rm op}(1).
\]
Indeed the transported smooth symbol tends to its bare pullback in each fixed smooth norm; no division by a small \(t_N\) occurs here. Ordinary finite Weyl products of fixed smooth symbols equal quantization of their product up to \(o_{\rm op}(1)\). Hence, for fixed polynomials, these rules put the expression in the form
\(\sum_{g\in S}\operatorname{Op}_N(f_g)V_N(g)+o_{\rm op}(1)\), with smooth matrix-valued \(f_g\) and finite \(S\).

Fiber-side, \(c(g_1g_2,a)=c(g_1,\bar g_2 a)c(g_2,a)\), so the shifts with unit weights give genuine unitary representations \(\rho_x\). Moreover
\(\rho_x(g)\Pi_x(f)\rho_x(g)^*=\Pi_x(T_m^{r(g)}f)\), since \(r(\sigma(\bar g a))=r(g)+r(\sigma(a))\). At \(\ell\in\Lambda\), \(c(\ell,a)=\sigma(a)^{-1}\ell\sigma(a)\), giving \(\rho_x(\ell)=\Pi_x(\chi_\bullet(\ell))\) by the top conjugation calculation. Thus the same normal form is legitimate for the limiting polynomial. Changing the section to \(\sigma'(a)=\sigma(a)l_a\), \(l_a\in\Lambda\), multiplies the weight on \(a\to\bar g a\) by \(\overline{\chi_x(l_{\bar g a})}\chi_x(l_a)\), a diagonal unitary conjugation.

## 3. Upper norm by finite Følner compression with symbols

For a fixed nonempty \(F\subset Q\), use the exact isometry
\[
  I_{N,F}v=|F|^{-1/2}\sum_{a\in F}\delta_a\otimes V_N(\sigma(a)^{-1})v .
\]
For \(S\) fixed, take rows in \(E=F\cup\bigcup_{g\in S}\bar g F\). The finite rectangular block representing one term \(f_g V(g)\), on a column \(a\in F\) with row \(b=\bar g a\), is
\[
  \operatorname{Op}_N(T_m^{-r(\sigma(b))} f_g)\,V_N(c(g,a)),
\]
zero elsewhere. At a row \(b\in F\cap\bar g F\), acting with this block on \(I_{N,F}\) matches \(I_{N,F}\operatorname{Op}_N(f_g)V_N(g)\) up to \(o_{\rm op}(1)\) after normalization: covariance and \(c(g,a)\sigma(a)^{-1}=\sigma(b)^{-1}g\) give the identity. At the remaining rows of \(\bar g F\triangle F\) the norm contribution is at most \(C_g \sqrt{|\bar g F\triangle F|/|F|}\), using bounded matrix-symbol operator norms, and orthogonality of row coordinates. Sum over finitely many \(g\). Matrix amplifications use the same isometry on each coefficient coordinate.

For fixed \(F,S\) each finite block entry is in norm \(o(1)\) from quantization of the smooth matrix function \((T_m^{-r(\sigma(b))} f_g)(x)\chi_x(c(g,a))\), by the top-jet norm approximation and the Weyl product estimate. The rectangular matrix \(A_F(x)\) of the sum of those symbols is exactly the compression (columns \(F\), rows \(E\)) of
\(P_x=\sum_g\Pi_x(f_g)\rho_x(g)\). In particular \(\sup_x\|A_F(x)\|\le\sup_x\|P_x\|\).

For completeness, the elementary fixed-matrix sharp norm bound
\(\limsup_N\|\operatorname{Op}_N(A_F)\|\le\sup_x\|A_F(x)\|\) does not assume positivity of Weyl quantization. Choose \(u>\sup_x\|A_F(x)\|\); the finite positive matrix \(u^2 I-A_F^*A_F\) has a smooth square root \(D(x)\) on the compact torus by smooth functional calculus uniformly away from zero (equivalently the convergent binomial series in \(A_F^*A_F/u^2\), with each fixed derivative bounded by a polynomial times geometric decay). The ordinary matrix-valued fixed-symbol product law gives
\[
  \operatorname{Op}_N(A_F)^*\operatorname{Op}_N(A_F)
    +\operatorname{Op}_N(D)^*\operatorname{Op}_N(D)
    =u^2 I+o_{\rm op}(1).
\]
Drop the second nonnegative square, then let \(u\) decrease. It follows that the upper norm for \(P_N\) is at most \(\sup_x\|P_x\|+\sum_{g\in S}C_g\sqrt{\epsilon}\) for an \(\epsilon\)-Følner set of the finitely many quotient shifts. First pass to \(N\to\infty\) with this finite set fixed, then \(\epsilon\downarrow0\). No estimate uses uniform Egorov on growing group words.

## 4. Lower norm: the critical marked trace sees the full induced spectrum

Use the normalized trace on the fixed coefficient factor of dimension \(D_0\). The critical marked word theorem gives, for every fixed polynomial in the joint algebra,
\[
 \lim_N(\operatorname{tr}_{D_0}\otimes\operatorname{tr}_N)(P_N)
 =\tau(P):=\frac1{D_0}\sum_{\nu=1}^{D_0}
 \int_{\mathbb T^2}\!
    \langle e_\nu\otimes\delta_e,P_x(e_\nu\otimes\delta_e)\rangle\,dx.
\]
Indeed in normal form a letter \(g\notin\Lambda\) has nonzero cat exponent or first jet of order \(<d\), hence its marked trace vanishes by TRACE-2024. For \(g\in\Lambda\) it gives \(\int f_g(x)\chi_x(g)\,dx\), exactly the indicated identity-coordinate coefficient. The resulting \(\tau\) is tracial, being the limit of finite traces for all joint polynomials.

To see why this mean supplies a **supremum** norm, fix \(0<c<\sup_x\|P_x\|\) and choose a unit vector \(v\) with finite group support \(F_0\) such that \(\langle v,P_x^*P_xv\rangle>c^2\) at some \(x_0\). Each finite matrix coefficient is continuous in \(x\), hence this strict inequality persists on an open set \(O\) of positive area. Write \(T_x=P_x^*P_x\), and take an integer \(a\ge1\). Positivity gives
\[
 \sum_{\nu,\,h\in F_0}\langle e_\nu\otimes\delta_h,
       T_x^a(e_\nu\otimes\delta_h)\rangle
       \ \ge\ \langle v,T_x^a v\rangle
       \ \ge\ \langle v,T_x v\rangle^a>c^{2a}\qquad(x\in O).
\]
The second inequality is scalar Jensen in the spectral measure of the unit vector. For each \(h\) choose a lift \(g_h\in G\). The vector \(\rho_x(g_h)\delta_e\) is a unit scalar times \(\delta_h\); the phase cancels on diagonal matrix coefficients. Consequently the integral sum over \(\nu\) at each \(h\) is \(D_0\tau(V(g_h)^* T^a V(g_h))=D_0\tau(T^a)\) by traciality. Integrate the nonnegative sum over the full torus and bound it below by its integral over \(O\):
\[
        D_0 |F_0|\,\tau(T^a)\ge |O|\,c^{2a}.
\]
Finite normalized trace powers give \(\liminf_N\|P_N\|\ge \tau(T^a)^{1/(2a)}\). Sending \(a\to\infty\), then \(c\uparrow\sup_x\|P_x\|\), proves the lower norm. This proof needs no norm continuity of the infinite family \(x\mapsto P_x\); continuity on finite-support vectors is enough. For self-adjoint polynomials, use the norm conclusion for every scalar polynomial in \(P\) and compact polynomial separation exactly as in TRACE-2032. The target compact set is the closure of the fiber spectra, bounded uniformly by the polynomial norm.

**Scope and consistency checks.** At \(d=1,\ \sigma(j)=m^j\) the displayed formula is the familiar weighted shift over the physical cat orbit; at higher critical degree it is induced from the actual order-\(d\) Hamiltonian characters, not from Haar-distributed phases. The formula deals with fixed polynomial tests in the original matrices and arbitrary fixed smooth observables. It neither asserts individual eigenvalue convergence at mean-spacing resolution nor a solution of deterministic BGS. All asymptotics used are TRACE-2024 (critical centered jets, Egorov and marked trace), TRACE-2032 (elementary finite Følner property) and the ordinary fixed-symbol product estimates of TRACE-106. Induced representations and Følner arguments are standard devices; no external priority claim is made.
