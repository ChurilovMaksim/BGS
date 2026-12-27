# Literal translated-kick mismatch on every nonzero Pell orbit

**Claim:** `BGS-TRACE-1079`.


Actual \(N=p^n,\ p=41,\ T=5N/p,\ U_N=K_NM_N\), \(\tau=10^{-80}\). Let \(\delta\) be any nonzero N-grid translation on the torus, and let \(K_z\) denote the literal kick with the symbol translated by \(z\), as in the maintained [complete deck theorem](physical_full_deck_weyl_matrix_20261208.md). Then uniformly in this translation, in any Pell clock \(m=kT\), \(k\ge1\),
\[
 \frac1m\sum_{j=0}^{m-1}
       |\operatorname{tr}_N(K_{S^j\delta}^*K_N)|
     \le C_\tau N^{-1/23},                                   \tag{1}
\]
and hence the average of \(\|K_{S^j\delta}-K_N\|_{2,N}^2\) is \(2+O_\tau(N^{-1/23})\). Here \(\|\cdot\|_{2,N}\) is normalized Hilbert--Schmidt. The same assertion holds with inverse time and in either symplectic label convention. This is a true positive all-Pell-date diagnostic of the literal K. It does not bound the signed product of these translated kicks or the first return trace.

## Arithmetic orbit average

Reduce \(\delta\) to its primitive grid \(P=p^s\), \(1\le s\le n\), so its orbit has at least one unit coordinate modulo p. In split coordinates for S with Hensel square root of 2, the q coordinate takes the exact form
\[
 q_j=\frac{C\lambda^j+D\lambda^{-j}}{P}\pmod1,\qquad
 \lambda=3+2\sqrt2,
\]
with \(C,D\bmod P\) at least one a p-adic unit (both split eigenvectors have unit q components). The project bare arithmetic gives order \(T_s=5p^{s-1}\), which divides every \(kT\); \(\langle\lambda\rangle\) consists of all lifts of its five nonzero mod-p residues. Let \(\mu_s\) be the q-coordinate distribution on that orbit.

For \(a\not\equiv0\bmod P\), reduce the phase conductor by \(u=v_p(a)\), leaving \(s'=s-u\) with a still-primitive split pair and unit frequency. For \(s'\ge2\) let \(k_0=\lfloor s'/2\rfloor\), \(\ell=\lceil s'/2\rceil\) and split each unit \(z\) in the Cartan orbit as \(z=z_0+p^\ell t\), \(t\bmod p^{k_0}\). Modulo \(p^{s'}\), the phase of a unit-frequency character is linear in t:
\[
 Cz+Dz^{-1}=Cz_0+Dz_0^{-1}
                  +p^\ell t(C-Dz_0^{-2}).
\]
The inner sum vanishes unless \(Cz_0^2=D\bmod p^{k_0}\). If just one of C,D is a unit the equation is impossible; otherwise it has at most two roots by Hensel. Thus the normalized Fourier coefficient is at most \((2/5)p^{1-\lfloor s'/2\rfloor}\). The \(s'=1\) trivial estimate gives the combined bound
\[
 |\widehat\mu_s(a)|\le C p^{-s/2}p^{v_p(a)/2}\quad
                (0<|a|\le P-1).
\]
The inexact absolute constant here depends only on fixed p. For \(1\le H\le P-1\), summing the valuation weight gives \(O(H)\) by the geometric series \(\sum_{u\ge0}p^{u/2}\lfloor H/p^u\rfloor\). Fejér on a short arc of width \(r\), with degree comparable to \(\min(1/r,P-1)\) and retaining its lower bound on that arc, therefore proves
\[
 \sup_{|I|=r}\mu_s(I)\le C(r+p^{-s/2})
\]
also for smaller arcs, by enlarging to width \(\asymp P^{-1}\). The finitely bounded largest arc lengths need only the probability bound.

## Natural kick and consequences

The existing complete-deck theorem for translated **literal** kicks gives
\[
 |\operatorname{tr}_N(K_z^*K_N)|
       \le C_\tau(1+N\operatorname{dist}_\infty(z,\mathbb Z^2))^{-1/21}.
\]
It is bounded pointwise on the reduced nonzero grid by \(C_\tau(p^s/N)^{1/21}\). Independently, the dyadic integration of this envelope using only the q marginal above gives the upper \(C_\tau(N^{-1/21}+p^{-s/2})\): the ball of radius \(2^r/N\) costs \(C(2^r/N+p^{-s/2})\), and the dyadic coefficient is \(2^{-r/21}\). Taking the minimum of the two bounds and splitting at \(p^s=N^{2/23}\) proves (1).

In particular for every fixed \(0<\epsilon<1\), on all but \(O_\tau(\epsilon^{-1}N^{-1/23}m)\) dates the normalized HS mismatch of the actual translated kick from the original satisfies \(\|K_{S^j\delta}-K_N\|_{2,N}^2\ge2-2\epsilon\). A proof that tries to implement a nonzero exact **grid** Weyl-gauge pulse with identical or small-difference physical kicks on its long bare tails cannot do so, even allowing any vanishing-density set of pulse dates. This does not address continuous lifted homoclinic paths; the obstruction is specifically to their exact discrete Weyl-gauge realization on the literal Pell period.

Equivalently, set \(G_j=U_N^{-j}T_{S^jv}U_N^j\) for any nonzero periodic Weyl label v, identifying its translation with the usual symplectic sign convention. Bare covariance gives the exact successive overlap
\[
 \operatorname{tr}_N(G_{j+1}^*G_j)
    =\operatorname{tr}_N(T_{S^{j+1}v}^*K_N T_{S^{j+1}v}K_N^*).
\]
Its average modulus obeys (1). Thus the actual conjugated Weyl frame accumulates near-maximal one-step displacements along almost all Pell dates. The endpoint \(G_m=U_N^{-m}T_vU_N^m\) can nevertheless be close to \(G_0\) in a coherent cycle; (1) is not a multiplicative contraction of these amplitudes. The coboundary comparison of the preceding note obeys analogous one-step estimates with coherent endpoint recurrence. No pinned unweighted rare-clock upper bound is claimed.

## Sharp orbit scale and fixed-test Bessel consequence

The stronger exponent \(1/21\) in fact holds in (1) and its mismatch consequences. Since every nonzero point on the primitive \(P\)-grid has torus max-distance at least \(P^{-1}\), start the dyadic shells at \(2^i/P\). Their masses are at most \(C(2^i/P+P^{-1/2})\) by the same q-marginal estimate, and the deck envelope there is at most \(C_\tau(P/N)^{1/21}2^{-i/21}\) up to an absolute factor. Summing \(0\le i\le\lceil\log_2 P\rceil\) gives
\[
  C_\tau \bigl[N^{-1/21}+(P/N)^{1/21}P^{-1/2}\bigr]
       \le C_\tau N^{-1/21}.
\]
The preceding arithmetic estimate is unchanged. For \(K_j=K_{S^j\delta}\), \(0\le j<T_s\), any fixed row \(i\) of their normalized HS Gram has off-diagonal absolute row sum bounded by \(C_\tau T_s N^{-1/21}\): the differences \(S^j\delta-S^i\delta\), after the invertible \(S^i\) is pulled into the exponent, have the form \(S^j\delta-S^i\delta\) with \(j\) traversing the original orbit. Their q-marginal is just the original q-marginal translated by the q-coordinate of \(S^i\delta\), while the nonzero grid-distance floor still holds. Weyl covariance gives the same deck modulus for differences. Thus by the Hermitian Schur bound and the synthesis/analysis norm identity, every test \(H\) independent of \(j\) satisfies
\[
 T_s^{-1}\sum_{j<T_s}|\operatorname{tr}_N(H^*K_{S^j\delta})|^2
  \le (T_s^{-1}+C_\tau N^{-1/21})\|H\|_{2,N}^2. \tag{2}
\]
Tests may depend on \(N,\delta\) and the literal dynamics, but not on the orbit index. The stronger mean mismatch and (2) also hold over every Pell clock by repetitions; the diagonal term remains \(1/T_s\) and is not \(1/m\).


## Signed Pell trace with one defect, and sharper primitive-orbit Bessel

Choose the Weyl translation convention \(K_z=D_z^*K_N D_z\), so \(\operatorname{Ad}(M^j)D_z=D_{S^jz}\) up to harmless scalar phase. Switching to the alternative convention replaces \(S\) by its inverse. Let \(Q_j=M^jK_NM^{-j}\), and \(m=kT\). The bare arithmetic gives \(M^m=\zeta_m I\); hence \(Q_{j+m}=Q_j\) and \(U_N^m=Q_0\cdots Q_{m-1}M^m\). Replace **only** \(Q_j\) in this product by \(D_\delta^*Q_jD_\delta\) for the same nonzero global displacement \(\delta\) at each tested date, leaving all other factors literal. This is a separate one-defect product for each j; denote its normalized trace \(r_{m,j}(\delta)\). By cyclicity and \(\operatorname{Ad}(M^{-j})\), each cyclic complement becomes the same fixed \(R_m=Q_1\cdots Q_{m-1}\), which gives the exact complex identity
\[
  \zeta_m^{-1}r_{m,j}(\delta)
    =\operatorname{tr}_N(K_{S^{-j}\delta} R_m)
    =\zeta_m^{-1}\operatorname{tr}_N(K_{S^{-j}\delta}K_N^*U_N^m). \tag{3}
\]
Thus (2) bounds the mean **squared signed physical trace** of these one-defect full-length products by \(T_s^{-1}+C_\tau N^{-1/21}\), uniformly in \(m=kT\). Simultaneously translating every \(Q_j\) by the same \(D_\delta\) instead preserves the unmarked trace exactly. In that case the complement also translates with the orbit index and (2) does not apply.

There is a stronger bound on growing primitive conductor. Write \(K_N=\sum_w\kappa_w D_w\) in a phase convention with the Weyl basis orthonormal in normalized HS, and \(p_w=|\kappa_w|^2\). Use the actual global Weyl purity bound \(\gamma=\sum_w p_w^2\ll_\tau N^{-3/2}\) (frozen sharp global native Weyl moment result). Let \(\mu\) be the entire translation orbit's uniform measure. In this basis the positive frame operator \(\mathcal F=T_s^{-1}\sum_j|K_{S^j\delta}\rangle\langle K_{S^j\delta}|\) has matrix \(\kappa_w\overline{\kappa_{w'}}\widehat\mu(w-w')\) up to simultaneous sign convention. Delete zero coefficients and apply the weighted Schur bound with weight \(|\kappa_w|\) to get
\[
 \|\mathcal F\|\le \sup_w\sum_{w'}p_{w'}|\widehat\mu(w-w')|. \tag{4}
\]
Indeed the absolute matrix is symmetric, and its weighted row quotient is exactly the right-hand row sum.

At any frequency difference the Weyl commutator is an invertible linear form in the split coordinates of \((w-w')\bmod P\). Write the orbit phase \(A z+Bz^{-1}\), with \(A=C f_+(w-w')\), \(B=D f_-(w-w')\), where \(C,D\bmod P\) are the split coordinates of \(\delta\) on its reduced grid, and the coordinate pair \(f_+,f_-\) is invertible modulo \(p^s\). The interchange/units caused by the alternating form are absorbed in the \(f_\pm\). Set \(u=\min(s,v_p(A),v_p(B))\), with valuation of zero truncated at s. The same stationary residue proof above, now applied to these \(A,B\), gives
\[
 |\widehat\mu(w-w')|\le C P^{-1/2}p^{u/2}.
\]
This includes \(u=s\), where the character is constant. Since \(C,D\) are not both nonunits, \(u\ge r\) enforces at least one primitive linear congruence at modulus \(p^r\) on \(w'\). Its number of solutions in the complete \(N\)-grid is at most \(N^2p^{-r}\), so Cauchy with \(\gamma\) gives mass at most \(C_\tau\min(1,N^{1/4}p^{-r/2})\). Bound \(p^{u/2}\) by \(\sum_{r=0}^u p^{r/2}\) and sum at most \(s+1\) levels in (4). This proves
\[
 \|\mathcal F\|\ll_\tau P^{-1/2}N^{1/4}(1+\log P)
 \qquad\text{for all primitive split pairs.} \tag{5}
\]
If **both** \(C,D\) are units, then \(u\ge r\) imposes two independent congruences, at most \(N^2 p^{-2r}\) solutions, and mass at most \(C_\tau\min(1,N^{1/4}p^{-r})\). The geometric level sum is \(O_\tau(N^{1/8})\) (split at \(p^r=N^{1/4}\)), so
\[
 \|\mathcal F\|\ll_\tau P^{-1/2}N^{1/8}. \tag{6}
\]
In particular at \(P=N\) the mean \(\frac1m\sum_j|r_{m,j}(\delta)|^2\) is \(O_\tau(N^{-1/4}\log N)\) on every primitive orbit and \(O_\tau(N^{-3/8})\) on the both-unit primitive orbits. Take the minimum with (2) where needed. Neither conclusion replaces \(r_{m,j}(0)=q_m\) by a nonzero translation, and neither assumes a non-adaptive proof for multiple correlated defects.


### Two useful refinements

The logarithm in (5) is unnecessary. Applying Cauchy--Schwarz directly to the weighted row bound (4) and using character Parseval on the full \(N^2\) grid gives
\[
  \|\mathcal F\|\le\sqrt{\gamma}\left(\sum_{\xi\in G_N}
       |\widehat\mu(\xi)|^2\right)^{1/2}
      =\sqrt{\gamma}\frac{N}{\sqrt{T_s}}
      \ll_\tau N^{1/4}P^{-1/2}.
\]
Thus (5) improves to \(O_\tau(N^{-1/4})\) at full primitive conductor. The both-unit refinement (6), \(O_\tau(N^{-3/8})\) at full conductor, is unchanged. For the basic geometric Gram in (2), only subtract the fixed physical center \(S^i\delta\); no invariance of the Euclidean torus metric under \(S^i\) is used.

The physical one-slot trace and every corresponding Bessel bound also hold at general \(m\), up to a prefix factor \(T_s\lceil m/T_s\rceil/m\le1+T_s/m\). The exact physical modified factor at date \(j\) is \(K_{S^{-j}\delta}M\), not the conjugated block after stripping the bare map; cyclicity of an ordinary U-word gives \(\operatorname{tr}_N(K_{S^{-j}\delta}M U^{m-1})=\operatorname{tr}_N(K_{S^{-j}\delta}K^*U^m)\). Use the same fixed test \(MU^{m-1}\), and bound the multiplicity of each orbit site in a length-m prefix. The Pell formulation (3) merely makes the global translated consequence particularly transparent. A separate doubled-space result treats growing numbers of independently Bernoulli temporal defects without a one-slot factorization; its unmarked endpoint is likewise open.

Independent 27 December scope clarification: the uniform translated-kick overlap bound holds for every nonzero grid displacement. The fixed-test estimate (2) gives a vanishing one-slot mean square only when the reduced conductor P=41^s tends to infinity (in particular full-grid primitive P=N), with the displayed prefix factor controlled; fixed reduced P does not imply this o(1) conclusion.
