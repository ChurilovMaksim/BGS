# An exact dyadic obstruction to recovering the literal pinned spectrum from complete compatible-deck laws

**Registry:** BGS-TRACE-1740. Scoped analytic result; independent mathematical review and finite certificates; mandatory exact-head checks remain pending.

**Candidate theorem.** This is an all-dimension structural obstruction, not a proof of failure of the asymptotic BGS law. Its alternatives are the four actual compatible one-step boundary characters in the same fixed trigonometric-polynomial family, not arbitrary synthetic arrays or \(N\)-dependent localized perturbations.

For \(N=41^n\), \(n\ge1\), use the original fixed symbol \(g\), Weyl carriers \(W_v\), and bare metaplectic \(M_N\). Keep the physical \(\tau=10^{-80}\), allowing an auxiliary real \(s\) in the proof, with final specialization \(s=N\tau\). In the ordinary integer Weyl convention of TRACE-522, define
\[
 A(x)=\sum_{v\in\mathbb Z^2}\widehat g_v e(v\cdot x)W_v,\qquad
 B(x)=e^{isA(x)}M_N,\quad
 T=\begin{pmatrix}3&2\\4&3\end{pmatrix},\ R=T^{\mathsf t},\
 B_m(x)=B(x)B(Rx)\cdots B(R^{m-1}x),
\]
where \(e(t)=e^{2\pi it}\). The original pin is \(B(0)\). Let
\[
 H=(\tfrac12\mathbb Z/\mathbb Z)^2,\quad J(h_1,h_2)=(-h_2,h_1),\quad
 {\cal K}_m=\ker(R^m-I:\mathbb T^2\to\mathbb T^2),\quad
 \Delta_m=|\det(R^m-I)|.
\]
For \(a\in H\), write \(B^{[a]}(x)=B(x+a)\). This is the quantization with the actual translated symbol \(g(\,\cdot+a)\), the **same** fixed bare metaplectic, Weyl support, Fourier coefficient moduli and coupling, independently of \(n\).

**(i) Exact complete indistinguishability of deck laws.** For every \(m\ge1\), all individual \(h\in(\mathbb Z/N)^2\), and every function \(\Psi\) on the finite set of sampled \(N\times N\) return matrices,
\[
 \frac1{\Delta_m}\sum_{(R^m-I)x=h/N}
 \Psi\!\left(B_m^{[a]}(x)W_{Jh}\right)
 =
 \frac1{\Delta_m}\sum_{(R^m-I)x=h/N}
 \Psi\!\left(B_m(x)W_{Jh}\right).
\tag{1}
\]
Thus all same-matrix moments and all spectral functions of these complete *per-deck* mixtures agree, not only the second or fourth moment or an asymptotic limit. The formula also holds with the natural joint marks of several such returns on any nonempty common compatible sampling fibre. For a character \(k\in\mathbb Z^2/(T^m-I)\mathbb Z^2\) marking \(x\) by \(e(k\cdot x)\), the marked moment is multiplied by \(e(-k\cdot a)\). Every mark trivial on \(H\), including **every odd-order conductor** and every \(41\)-primary conductor, is therefore exactly unchanged. This covers all even lattice characters, not just small frequencies.

**(ii) Nonidentical actual pinned values.** Let
\[
 I_{a,m}(s)=|\operatorname{Tr}B(a)^m|^2,\qquad
 C_a(s)=N^{-2}\sum_{m\ge1}w(m/N) I_{a,m}(s),\qquad
 w(z)=16(1-4|z-3/2|)_+^2 .
\tag{2}
\]
For every nonzero real algebraic \(s\), in particular the original \(s=N\tau\), the five real numbers
\[
                  1,\quad C_a(s)\quad(a\in H)
\tag{3}
\]
are linearly independent over \(\mathbb Q\). In particular all four genuine boundary-character values are distinct; even the unlimited exact data in (1), and all marks trivial on \(H\), cannot determine the zero-character value *within this family*. No rational mixture of the other pin values recovers it. The same assertion with \(C_a\) replaced by \(I_{a,m}\) holds for each nonresonant clock \(5\nmid m\). The three nontrivial dyadic parity sums of the actual native deck Fourier coefficients in the full canonical window, defined below, are nonzero (each is transcendental).

Neither (1) nor (3) implies that two different pin values cannot converge to the same limit. The argument below proves an arithmetic nonidentity at the actual fixed coupling, not a uniform-in-\(N\) physical trace gap.

## 1. The exact geometric symmetry and its physical meaning

The integer matrix \(R\equiv I\bmod2\) fixes \(H\), and \(|\det(R-I)|=4\), so \(H=\operatorname{Fix}R\). Thus
\[
 B_m^{[a]}(x)=B_m(x+a)
\]
as matrix products, because \(R^j a=a\bmod\mathbb Z^2\). Translation by \(a\) is a bijection of every affine fibre \((R^m-I)x=h/N\), with the original \(h\) and its endpoint \(W_{Jh}\) unchanged. The same is true of any intersection of such fibres. This proves (1), with the claimed character phase by substitution. The parity of \(k\) is well-defined modulo \((T^m-I)\mathbb Z^2\), and a character of odd order is trivial on the order-two subgroup \(H\). As \(N\) is odd, the physical parameter \(\theta=Nx\) translates by the very same \(a\). These four points are exactly the compatible physical twists at one step, not artificially inserted signs.

A more concrete one-step representation follows from the actual cover covariance (TRACE-522). For \(a=\epsilon/2\), \(\epsilon\in\{0,1\}^2\), put \(b=(N-1)\epsilon/2\in\mathbb Z^2\), \(x_N=\epsilon/(2N)\). Covariance gives, up to scalar phases only,
\[
 W_{Jb}^{-1} B(a) W_{Jb}
   \ \simeq\ B(x_N) W_{J(b-Rb)}
   \ \simeq\ B(x_N) W_{J(R-I)\epsilon/2}.
\tag{4}
\]
The final Weyl insertion is a fixed integer label; the two labels differ by an integer multiple of \(N\), hence at most a unit scalar in the ordinary convention. The actual translated pin can thus be seen as a boundary insertion rather than a different underlying random matrix model. The real-unitary estimate
\(\|B(x_N)-B(0)\|\le \pi|\tau|\sum_v|\widehat g_v|\,|v\cdot\epsilon|\) at \(s=N\tau\) is dimension-independent and small, but does **not** make a microscopic-spectrum comparison at scale \(1/N\).

## 2. First-response identity with the actual half-translation signs

Use a primitive \(N\)-th root \(\zeta=e^{2\pi i/N}\), \(h_2=2^{-1}\pmod N\), a lifted root \(r=\sqrt2\bmod N\) with \(r\equiv17\bmod41\), and \(\lambda=3+2r\). The order of \(\lambda\) is \(T_0=5N/41\). Indeed \(\lambda\bmod41=37\) has order five; \(v_{41}(\lambda^5-1)=1\) from \(A_5=3363,B_5=2378\) in the Pell expansion \(A_5+B_5r\), and binomial lifting gives the order for every \(n\). The two inverse split eigenvalues give the same order. For \(5\nmid m\) put
\[
 \kappa_m=\frac{\lambda^m+1}{4r(\lambda^m-1)}\pmod N .
\]
It is a unit. In raw Weyl coordinates (first index the hop, second the position frequency), completing the square in the metaplectic kernel, or conjugating \(M_N^m\) by the unique displacement solving \((I-S^m)w=(\ell,k)\), gives
\[
 \frac{\operatorname{Tr}(W(\ell,k)M_N^m)}{\operatorname{Tr}M_N^m}
      =\zeta^{\,\kappa_m(2k^2-\ell^2)},\qquad
 |\operatorname{Tr}M_N^m|=1.
\tag{5}
\]
Here \(S^m=\left(\begin{smallmatrix}A_m&2B_m\\B_m&A_m\end{smallmatrix}\right)\), \(A_m^2-2B_m^2=1\), and \(\kappa_m=B_m/(4(A_m-1))\). For completeness, with \(\det(w,S^mw)=B_m(w_1^2-2w_2^2)\), the cocycle phase of the conjugation is \(\det(w,S^mw)/2\); the quadratic norm of \((I-S^m)w\) is \(2(1-A_m)\) times that of \(w\). Since \(I-S^m\) is invertible, that trace relation before division implies all \(N^2\) Weyl coefficients have the same modulus; unitary Weyl Parseval then gives the trace magnitude one. This is the standard native calculation used in TRACE-1097 §§momentum and all translations. Ordinary Weyl coefficients must first be converted to raw convention; the half-translation signs remain the same in either.

Write \(a=(a_q,a_p)\) and \(\epsilon=(-1)^{2a_q}\), \(\eta=(-1)^{2a_p}\). Exact cyclic differentiation gives
\[
 I'_{a,m}(0)
   = i m\sum_{j\in E} d_j(\epsilon,\eta)
         (\zeta^{\kappa_m j}-\zeta^{-\kappa_m j}),
 \qquad E=\{1,2,71,72,97,98,127,128\},
\tag{6}
\]
with
\[
\begin{array}{c|rrrrrrrr}
 j&1&2&71&72&97&98&127&128\\ \hline
 1000d_j&6(1-\epsilon)\eta&100\epsilon&3\eta&-50&6\epsilon\eta&900\epsilon&3\eta&-50 .
\end{array}
\tag{7}
\]
To see the coefficients explicitly, the real Fourier coefficients of \(r(q)=(1-\cos14\pi q)(1+\cos2\pi q)\) are \(r_0=1,\ r_{\pm1}=1/2,\ r_{\pm7}=-1/2,\ r_{\pm6}=r_{\pm8}=-1/4\). The actual diagonal real coefficients at \(k\) are \(\mathbf1_{|k|=7}/2+r_k/10-\mathbf1_{k=0}/10\), and paired sine terms are imaginary and cancel at equal \(k^2\). The raw two hopping coefficients have real part \(-3r_k/1000\) each; the two imaginary parts cancel. Multiplication by \(\epsilon^k\eta^\ell\) implements the shift. Group by \(j=2k^2-\ell^2\), then subtract the coefficient at \(-j\). In particular the \(j=\pm1\) pair contributes \(6(1-\epsilon)\eta\), rather than zero at the original pin. This accounts for all actual Fourier labels. For \(5\mid m\), \(S^m=I\bmod41\). Conjugation by primitive-last-digit translations \((N/41)w\) commuting with \(M_N^m\) multiplies the trace of each nonconstant actual support Weyl by some nontrivial 41st root. The support labels are primitive modulo 41, and the constant coefficient is zero. Hence the first response vanishes for these \(m\), at all four shifts.

## 3. Exclusive prime-power carrier residues and exact linear independence

Define the full rational odd fold
\[
 W(b)=\sum_{m\equiv b\bmod T_0} m\,w(m/N),\qquad
 v_{\kappa_b}=W(b)-W(-b)\quad(5\nmid b),
\]
and \(v_k=0\) on all other units \(k\bmod N\). The map \(b\mapsto\kappa_b\) is injective on the nonresonant residues modulo \(T_0\) by the fractional linear formula and the order of \(\lambda\). For \(n\ge2\) it identifies lift fibres: \(\kappa_b=\kappa_{b'}\bmod N/41\) iff \(b=b'\bmod T_0/41\). Its four image classes modulo 41, in the order \(b=1,2,3,4\bmod5\), are
\[
             \{31,13,28,10\}.
\]
Every such unit residue class is filled, by the injectivity and count \(N/41\) in each class. Let \(P_j\) permute the coefficient basis by multiplication of its unit index by \(j\). Here every \(j\in E\) is a unit. The canonical response in (6) is
\[
 C'_a(0)= iN^{-2}\operatorname{ev}\left(\sum_{j\in E}d_j(\epsilon,\eta)P_jv\right),
 \quad \operatorname{ev}(u)=\sum_{k\in(\mathbb Z/N)^\times}u_k\zeta^k .
\tag{8}
\]
The kernel of this map on **rational** vectors is exactly the subspace constant on each lift fibre modulo \(N/41\). Indeed a polynomial of degree \(<N\) vanishes at \(\zeta\) iff it is divisible by \(\Phi_{41^n}(X)=\sum_{j=0}^{40}X^{jN/41}\), giving disjoint 41-term copies. For \(n=1\) such a polynomial supported only on units must vanish coefficientwise, because its zero coefficient at the origin precludes a nonzero constant multiple of \(\Phi_{41}\).

Crucially four residues in the combined translates of the support of \(v\) are **exclusive**. Modulo 41 the displayed residues arise from just one \(j\in E\) and one input class \(\kappa_b\bmod41\):
\[
 (j,\ k_{\rm in},\ k_{\rm out})=(72,31,18),\ (98,31,4),
                    \ (127,31,1),\ (97,31,14).
\tag{9}
\]
This is direct arithmetic on just \(8\times4\) pairs. No other \(j\)-term enters these entire output residue classes, at any prime-power level.

On the input class 31 the vector \(v\) is not fibre-constant. For \(n\ge2\) use the four indices \(b_i=1+iT_0/41\), \(i=0,1,2,3\), in one common lift fibre. Put \(c=5/41\), \(x=b_i/T_0\); all four have \(0<x<.1\), including \(n=2\). On \(|x|<.1\),
\[
 W(xT_0)/N=H_0(x)=
 16\!\sum_{u=11,12} c(u+x)(4c(u+x)-5)^2
 +16\!\sum_{u=13,14} c(u+x)(7-4c(u+x))^2.
\]
Only these four translated periods occur, because the support and kink in the \(u+x\) coordinate are \(10.25,14.35\), and \(12.3\). The difference \(H_0(x)-H_0(-x)\) is a cubic with leading coefficient \(2048c^3\ne0\), so its third finite difference at spacing \(1/41\) is nonzero. The four fold values are not all equal. For \(n=1\), the exact integer fold with weights \(m(N-|4m-6N|)_+^2\) gives \(W_{\rm int}(1)-W_{\rm int}(4)=148550-133086=15464\), proving the same required nonzero coefficient at 31 after scaling.

Suppose that a rational linear combination of the four analytic response functions in (8) vanishes, with coefficients \(c_{\epsilon,\eta}\). Using (9), each exclusive residue class has just its own scalar times a non-fibre-constant rational vector (or a nonzero coordinate for \(n=1\)). Thus membership in the cyclotomic rational kernel forces the four scalar identities
\[
 \sum c_{\epsilon,\eta}=0,\quad
 \sum \epsilon c_{\epsilon,\eta}=0,\quad
 \sum \eta c_{\epsilon,\eta}=0,\quad
 \sum \epsilon\eta c_{\epsilon,\eta}=0,
\]
by (7) for 72,98,127,97, respectively. Inverting the four-by-four Walsh matrix gives every \(c_{\epsilon,\eta}=0\). For a single clock \(5\nmid m\), the same argument takes the rational vector supported at \(\kappa_m,-\kappa_m\) with weights \(+1,-1\). If its class is not 31, the same exclusive-output argument follows after multiplying all indices by \(\kappa_m^{-1}\): the coefficients \(72,98,127,97\) and their negatives are pairwise distinct and distinct from other signed \(E\)-indices modulo 41. The resulting supported coefficient is nonzero in the rational quotient at every level.

To transfer this exact derivative argument to the **physical** pin at \(s=N10^{-80}\), analytically extend every intensity as \(\operatorname{Tr}(e^{isA(a)}M_N)^m\,\operatorname{Tr}(e^{isA(a)}M_N)^{-m}\). Each half-translated generator has algebraic entries and algebraic distinct-eigenvalue projectors, including if some eigenvalues repeat, and \(M_N\) is algebraic. Each intensity, and hence finite canonical sum, is a finite exponential polynomial with algebraic frequencies and coefficients. Any rational relation between numerical values and 1 at nonzero algebraic \(s\) forces the identical relation between the corresponding analytic functions: collect equal frequencies, then apply [Lindemann–Weierstrass](https://arxiv.org/abs/2306.14352) to the distinct algebraic exponents \(is\nu\), including zero. Taking the derivative at 0 and using the preceding independence makes all four coefficients vanish, then also the constant. This proves (3). There is no illicit application of a Galois automorphism to a numerical transcendental quantity.

## 4. The three missing signed parity sectors of the actual native Fourier inversion

At \(h=0\), denote the actual character coefficient
\[
 C_m(k)=\frac1{\Delta_m}\sum_{x\in{\cal K}_m}
        e(k\cdot x)|\operatorname{Tr}B_m(x)|^2,
 \quad k\in\mathbb Z^2/(T^m-I)\mathbb Z^2 .
\]
Parity \(\chi=k\bmod2\) is defined on this quotient. Every \(a\in H\) has \(B_m(a)=B(a)^m\). Finite Fourier inversion (with the specified positive sign convention) gives
\[
 C_a(s)=\sum_{\chi\in\{0,1\}^2}e(-\chi\cdot a)\,\mathcal P_\chi(s),
 \quad
 \mathcal P_\chi(s)=N^{-2}\sum_m w(m/N)\sum_{k\bmod2=\chi} C_m(k).
\tag{10}
\]
Thus the four parity-class sums \(\mathcal P_\chi\) are exactly the Walsh transforms of the four real canonical pin values. By (3), the five real numbers \(1,\mathcal P_{00},\mathcal P_{10},\mathcal P_{01},\mathcal P_{11}\) are rationally linearly independent. Moreover each \(\mathcal P_\chi\) is transcendental: if it were algebraic at nonzero algebraic \(s\), Lindemann–Weierstrass would make its analytic function constant, contrary to its nonzero derivative just proved. In particular **all three missing nontrivial parity sums in (10) are nonzero in the original literal physical Fourier inversion at every tower level**. This concerns coherent signed sums, not the absolute or squared coefficient mass. Information invariant under \(H\), including arbitrarily many \(41\)-primary character tests, addresses only the trivial parity sector. Exact reconstruction must break this symmetry. It remains possible that the nontrivial parity sums tend to zero in the fixed-coupling limit; this theorem does not decide that quantitative asymptotic question.

## 5. A quantitative but explicitly bare susceptibility version

There is also a uniform, dimension-scaled quantitative statement at the bare coupling slope in the arithmetic ensemble. In (8) replace \(\zeta\) by \(\zeta^u\) for each \(u\in G_N=(\mathbb Z/N)^\times\), as in TRACE-1516/1519, and denote the Walsh slope by \(\mathcal P'_{\chi,u}(0)\). Let
\[
 \eta_0(x)=H(x)-H(-x),\quad
 H(x)=\sum_{z\in\mathbb Z} (5/41)(z+x)\,w((5/41)(z+x)),\quad
 b(x)=\eta_0(x)-41^{-1}\sum_{r=0}^{40}\eta_0(x+r/41),\quad
 B_*=\int_0^1 b(x)^2\,dx>0 .
\]
Positivity follows already from the odd cubic: if the continuous \(b\) vanishes identically, \(\eta_0\) is \(1/41\)-periodic, contradicting the nonzero third difference on the four equally spaced points \(x,x+1/41,x+2/41,x+3/41\) in \((-0.1,0.1)\).

For all real \(z_\chi\), uniformly in their directions,
\[
 \liminf_{N=41^n\to\infty}
 N\,\mathbb E_{u\in G_N}\left|\sum_\chi z_\chi\mathcal P'_{\chi,u}(0)\right|^2
 \ \ge\ \frac{B_*}{40}
       \big[(.05z_{00})^2+(.9z_{10})^2
                       +(.003z_{01})^2+(.006z_{11})^2\big].
\tag{11}
\]
Indeed let \(\Pi\) average coefficient vectors on fibres modulo \(N/41\). Subtracting the discrete Fourier sums at nonunits from all residues gives
\(\mathbb E_{u\in G_N}|\operatorname{ev}(P_u w_0)|^2
=(N/\varphi(N))\|(I-\Pi)w_0\|_{\ell^2,\mathrm{counting}}^2\).
All \(P_j\) commute with \(\Pi\). The vector \(v_\perp=(I-\Pi)v\) at \(\kappa_t\) equals \(N b(t/T_0)\), and on the residue 31, \(t=1\bmod5\) runs through a complete mesh of \(N/41\) points. Hence \(N^{-3}\|v_\perp|_{31}\|^2\to B_*/41\) by a Riemann sum. Restrict the coefficient norm in (8) to the four disjoint exclusive classes (9); their coefficients for the four Walsh components are exactly \(-.05 z_{00},.9z_{10},.003z_{01},.006z_{11}\). All remaining classes only increase the squared norm. Multiplying by \(N/\varphi(N)=41/40\) after the \(N^{-3}\) scaling gives (11). This is a lower bound with no cross-term cancellation or nonlinear p-adic equidistribution assumption. It shows a quantitatively nondegenerate missing sector in the **bare response**. It is not a metric lower bound at \(s=N\tau\).

## 6. Scope, sources, and controls

- [TRACE-522](https://github.com/ChurilovMaksim/BGS/blob/91d25a6b39052faefd2650cfec09c28cf475b730/mathematics/fixed-map/physical_native_bloch_higher_moment_floor.md) supplies the actual equivariant one-body cover and true compatible endpoint correction. [TRACE-1613](https://github.com/ChurilovMaksim/BGS/blob/55fa9da5d3592569ece1ffceb689dc223926c411/mathematics/fixed-map/native_literal_heisenberg_uniform_deck_conditional_energy.md) proves the asymptotic individual-deck energy, not reconstruction.
- [TRACE-1097](https://github.com/ChurilovMaksim/BGS/blob/91d25a6b39052faefd2650cfec09c28cf475b730/mathematics/fixed-map/algebraic_power_characteristic_rigidity.md) gives powered-characteristic translation rigidity, including half translations, but compares full spectra under an assumed exact characteristic equality. It does not prove (3), per-deck law ambiguity, or the actual parity-resolved canonical signed nonidentities. The explicit raw data and specialization method are compatible with TRACE-1516/1519. The registry comparisons TRACE-1241 (auxiliary algebraic-unit action rephases and dyadic twists) and TRACE-1310 (linear readout/word-marker obstructions and localized nonnative cocycles) have different hypotheses from these four exact native-compatible one-step choices. This is a scoped internal novelty comparison, not a literature priority assertion.
- Itzhack Dana, [Renormalization of Quantum Anosov Maps: Reduction to Fixed Boundary Conditions (2000)](https://arxiv.org/abs/nlin/0005038), treats the finite compatible Bloch characters and their exact renormalization to larger-dimensional fixed-boundary problems. We do not claim new existence of the four Bloch sectors or rely on his renormalization theorem. Our additional point is the exact invariance of all deck laws under these actual shifts and the explicit nonzero scalar parity sums at a far algebraic pin.
- External input in (3) is the linear form of Lindemann–Weierstrass (e.g. S. A. Popescu, [arXiv:2306.14352](https://arxiv.org/abs/2306.14352)). The other steps are finite arithmetic, Weyl trace algebra and a Riemann sum.

**Verification.** half-character-deck-replay.py reproduces the eight raw signed coefficients, four Cayley classes, exclusive carriers, all four Walsh columns, and finite exact fold quotient checks at \(N=41,41^2,41^3\); optional independent dense literal-bare derivatives at all four characters and \(N=41\), clocks 1–11, agree to \(2.42\cdot10^{-13}\). HalfCharacterDeckFinite.lean compiles in Lean 4.33.1: exclusive residue guards, Walsh table, and \(n=1\) fold have no axioms; rational inversion and cubic difference use only standard Lean axioms. The finite code is not a direct validation of extremely large physical spectra; the analytic argument, cyclotomic kernel and nonzero-algebraic specialization are mathematical proofs, not fully Lean-formalized.

**Boundary of the result.** The exact indistinguishability concerns complete return-matrix laws on each fibre and every character trivial on \(H\), not the full labelled \(x\)-dependent cocycle with arbitrary noninvariant marks. It does not show two different asymptotic limits or rule out a theorem proving universality simultaneously for all four characters. Instead it identifies exact, genuinely native symmetry-breaking scalar sums which must be handled if one attempts to compute the pin by recovering it from such averaged data.

