# Every fixed polynomial arithmetic subgroup spacing: native nonzero charge gap by iterated exact quantum echoes

**Registry:** BGS-TRACE-1988. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Actual unbalanced affine gap for any fixed $\beta<1$.** The true native arithmetic subgroup theorem formerly reached balanced design only for $h=o(\sqrt N)$, and its unbalanced counterpart reached $h=O(\sqrt N)$by a relative translated-kick echo. We now extend the **unbalanced** strict contraction to every divisor $h\mid N$, $h\le N^\beta$, with fixed $\beta<1$, using a bounded (depending on $\beta$) number of exact group commutators. The analytic input is uniform Sobolev transport on the smooth integer-label quantum torus, prior to finite-$N$ aliasing. Iterated finite differences gain their full product of small shifts on the *exact right generator*. A last adjustable subgroup power calibrates the bounded nonconstant phase. No high-frequency Egorov assertion outside its proved rate is needed. There is no balanced design assertion at these spacings.

## 1. Statement

Fix $0<\beta<1$and fixed nonnegative actual tensor orders $p\ne q$. Let $N$run over odd dimensions, $U_N=K_NM_N$, $K_N=e^{iN\tau A_N}$, $\tau=10^{-80}$, and $Z=W_{v_0}$, $v_0=(0,1)$, with the exact native ordinary integer-lift Weyl convention. For $h\mid N$, $1\le h\le N^\beta$, put $K=N/h$, $D_0=R_{p,q}(Z)$, $V=R_{p,q}(U_N)$ and
\[
 P_c^{[h]}=K^{-1}\sum_{m\bmod K}e_K(-cm)D_0^{hm}.
\]
For every affine residue $c_i\bmod K$and every low coset representative $b_i^0\in\{0,\ldots,h-1\}$,
\[
 \boxed{\|P_{c_2}^{[h]}V D_0^{b_1^0}P_{c_1}^{[h]}V D_0^{b_0^0}P_{c_0}^{[h]}\|\le\rho_{p,q,\beta}<1} .        \tag{1}
\]
The constants and sufficiently-large-$N$threshold are uniform in the indicated divisors and residues. This holds also after tensoring $D_0,V$with arbitrary-dimensional unitaries $D_B,V_B$with $D_B^N=I$and scalar commutator of $D_B,V_B^{-1}D_BV_B$, as in the maintained stable spectator theorem. No spectator dimension or representation degree bound is needed. The actual degrees remain fixed and unequal.

## 2. Exact smooth rotation-algebra transport, uniformly in N

Use the unaliased smooth integer-label Fourier space $\mathcal A_N=\{f=\sum_{k\in\mathbb Z^2}f_k e_k : f_k\text{ rapidly decreasing}\}$, $e_k(z)=e^{2\pi i k\cdot z}$, with exact product and involution
\[
             e_k\star_N e_l=e^{\pi i\omega(k,l)/N}e_{k+l},\qquad e_k^*=e_{-k}.                   \tag{2}
\]
Here $\omega$is the alternating form in the ordinary integer-label Weyl product; reversing all Fourier phase conventions simultaneously has no effect on the proof. Associativity is exact by bilinearity. The matrix evaluation $\operatorname{Op}_N(e_k)=W_k$is an exact unital *-homomorphism, including all integer aliases, by the ordinary Weyl product identity. On smooth symbols it converges absolutely in ordinary operator norm. A translation $T_a f(z)=f(z+a)$is an exact *-automorphism, and $T_{Jv/N}$evaluates to conjugation by $W_v$. The exact backward bare map on integer labels preserves $\omega$ and is congruent to identity modulo 2; thus bare conjugation of the evaluation equals evaluation of the corresponding unimodular label push-forward. In particular no ordinary/modular half-sign is discarded. All of these statements hold before reducing Fourier labels modulo N.

Write $\|f\|_{H^m}^2=\sum_k\langle k\rangle^{2m}|f_k|^2$, $\|f\|_{\ell^1_m}=\sum_k\langle k\rangle^m|f_k|$with $\langle k\rangle=(1+|k|^2)^{1/2}$. The trace $(f)_0$is cyclic and $(f^*\star f)_0=\sum_k|f_k|^2$; in particular this is a positive definite Hilbert structure, unrelated to the nonfaithful finite matrix trace on this unaliased space. For self-adjoint $b$, the real-time generator $\mathcal L_b f=iN[b,f]_{\star_N}$is skew-adjoint for the $H^0$scalar product (on smooth functions), by trace cyclicity. For integer $m\ge1$,
\[
 \|[\Lambda^m,\mathcal L_b]f\|_2\le C_m\|b\|_{\ell^1_{m+1}}\|f\|_{H^m},\qquad \Lambda^m e_k=\langle k\rangle^m e_k.       \tag{3}
\]
Indeed its coefficient at $k+l$includes $2N\sin(\pi\omega(k,l)/N)(\langle k+l\rangle^m-\langle l\rangle^m)$, whose magnitude is at most
\[
 C_m |k|^2 |l|(\langle k\rangle^{m-1}+\langle l\rangle^{m-1})
       \le C'_m\langle k\rangle^{m+1}\langle l\rangle^m.
\]
Weighted convolution and Young's inequality give (3). For $m=0$ the difference is zero. Also the undifferentiated generator satisfies
\[
 \|\mathcal L_b f\|_{H^m}\le C_m\|b\|_{\ell^1_{m+1}}\|f\|_{H^{m+1}}.                     \tag{4}
\]
This follows directly from $N|\sin(\pi\omega/N)|\le C|k||l|$and $\langle k+l\rangle^m\le C_m\langle k\rangle^m\langle l\rangle^m$.

Let $Q'=Q\star iN b(s)$, $Q(0)=1$, with a smooth self-adjoint time-dependent symbol $b$. For each fixed N, these exact equations have smooth star-unitary solutions on finite intervals, obtained by the convergent time-ordered series in each weighted $\ell^1_m$Banach algebra (where $\|f\star g\|_{\ell^1_m}\le C_m\|f\|_{\ell^1_m}\|g\|_{\ell^1_m}$); uniqueness gives compatibility, and differentiating $Q^*\star Q$or $Q\star Q^*$gives unitarity. The conjugation $f_s=Q(s)^*\star f\star Q(s)$solves $f_s'=-\mathcal L_{b(s)} f_s$. From (3), skew-adjointness, and Gronwall, its $H^m$ transport norm, in either forward or backward time, is at most
\[
 \exp\left(C_m\int_0^s\|b(u)\|_{\ell^1_{m+1}}\,du\right).               \tag{5}
\]
Thus (5) holds also for the inverse conjugation $\operatorname{Ad}_{Q(s)}$; time dependence causes no reversal error because it is the inverse propagator. For either conjugation, (4) and (5) give, on a uniformly bounded smooth family and $0\le s\le1$,
\[
 \|\operatorname{Ad}_{Q(s)}^{\pm1} f-f\|_{H^m}
   \le C_m s\sup_{u\le s}\|b(u)\|_{H^{m+4}}\|f\|_{H^{m+1}},                \tag{6}
\]
provided the fixed higher Sobolev bounds of b are uniform. The + sign follows by integrating the exact derivative $\operatorname{Ad}_Q\mathcal L_b f$on the fixed input f; the − sign follows either by inverse transport or the same evolution estimate. We used $\ell^1_j\le C H^{j+2}$in two dimensions. Constants in (3)–(6) are independent of N, despite the factor N in the original group dynamics. We henceforth suppress the star symbol in products within $\mathcal A_N$.

There is also a fixed-smooth classical comparison in these norms. Replace $2N\sin(\pi\omega/N)$by $2\pi\omega$ in the generator. The cubic sine remainder, weighted convolution as above, gives
\[
 \|(\mathcal L_{b,N}-\mathcal L_{b,\mathrm{cl}})f\|_{H^m}
       \le C_m N^{-2}\|b\|_{\ell^1_{m+3}}\|f\|_{H^{m+3}}.                 \tag{7}
\]
For a fixed smooth real b and a fixed classical-time compact interval, the classical Hamiltonian transport is smooth, with bounded fixed Sobolev norms for each fixed input. Using (5) and Duhamel on the difference of the exact quantum and classical transport yields O($N^{-2}$) in each fixed $H^m$. This recovers the native fixed-symbol sine estimate in the unaliased algebra. It does not involve a growing Fourier carrier.

## 3. Exact small-shift right generators and their iterated finite differences

Let $e=Jv_0$as in the critical echo proof (with the stated ordinary-label convention $e\cdot(1,-1)=-1$). The literal generator $a$is a fixed real finite Fourier polynomial in $\mathcal A_N$, evaluating to the actual $A_N$. Set
\[
 K(s)=\exp_\star(iN\tau T_{s e}a),\quad E(s)=K(0)^*K(s),\quad \mathcal E(s)=\text{backward bare transform of }E(s).
\]
All are exact smooth star-unitaries. Its exact right generator $\mathcal E'=\mathcal E iN B_0(s)$ is the backward bare transform of
\[
       \tau\int_0^1 e_\star^{-iN\tau u T_{s e}a}(T_{s e}\partial_e a)e_\star^{iN\tau u T_{s e}a}\,du .   \tag{8}
\]
This is the direct derivative of the exponential in the Banach algebra, with the same exact Duhamel orientation as the critical echo. Since translation is an exact automorphism, the integrand before bare transform is exactly the translate of the integrand for s=0. By (5)–(7), for every fixed m the symbols $B_0(s)$are uniformly bounded in $H^m$, and
\[
              \|B_0(s)-b_*\|_{H^m}\le C_m(s+N^{-2}),                       \tag{9}
\]
where $b_*$is the fixed classical principal symbol of the bare transform of (8) at s=0. The translation dependence in (9) is controlled by one extra uniform derivative; no derivative of a finite matrix alias or residual is taken. In particular this b* is exactly $\tilde b_0$of the critical theorem and has its fixed nonzero Fourier coefficient at $k_*=(7,-5)$, from the literal coefficient $|c_{(1,-1)}|=1/400$and the leading $\tau\partial_e a$term. Explicitly that earlier first-jet calculation proves $|\widehat{\partial_e b_*}(k_*)|>.6\tau-10^{24}\tau^2>0$. Hence $\partial_e^j b_*$has a nonzero k* coefficient for **every** fixed $j\ge1$, because $k_*\cdot e=-7$.

Fix $\eta=h/N$, an integer subgroup increment $n_1=h m_1$and shift $\delta_1=n_1/N\in(0,1)$(eventually $m_1=1$suffices), and fixed bare label $b=h w$, $w$the backward image of $v_0$(equal to $(-4,3)$). Use the directional translation notation $T_\delta=T_{\delta e}$. The auxiliary unitary $F_1(s)=(T_{\delta_1}\mathcal E(s))\mathcal E(s)^*$ has exact right generator
\[
      B_F(s)=\operatorname{Ad}_{\mathcal E(s)}(T_{\delta_1}B_0(s)-B_0(s)).                  \tag{10}
\]
For the actual first accessible group commutator, the order is different: define
\[
 H(s)=\mathcal E(s)^*(T_{\delta_1}\mathcal E(s))=\mathcal E(s)^*F_1(s)\mathcal E(s).
\]
Its exact right generator is
\[
             B_H(s)=\operatorname{Ad}_{\mathcal E(s)^*}B_F(s)+B_0(s)-\operatorname{Ad}_{H(s)^*}B_0(s).     \tag{11}
\]
Verify (11) by differentiating each of the three product factors: the left factor gives the right-generator summand $-H^* B_0 H$, the middle factor gives $\mathcal E^* B_F\mathcal E$, and the right factor gives $B_0$. These orderings are essential.

From (9), translation Taylor with one further derivative, and (6) for $\mathcal E$generated by uniformly smooth $B_0$, the symbol (10) satisfies, for every fixed m and $0\le s\le\eta\le1$,
\[
  \|B_F(s)-\delta_1\partial_e b_*\|_{H^m}\le C_m\delta_1(s+\delta_1+N^{-2}),\qquad
  \|B_F(s)\|_{H^m}\le C_m\delta_1.                                         \tag{12}
\]
The last term in (11) differs from $B_0$by O($s\delta_1$) in each fixed norm: use
\[
 \operatorname{Ad}_{H^*}-I=
 \operatorname{Ad}_{\mathcal E^*}(\operatorname{Ad}_{F_1^*}-I)\operatorname{Ad}_{\mathcal E},
\]
(5) for both outer conjugations and (6) for $F_1$, using the small generator in (12). The first term in (11), by (6) again, changes $B_F$by O($s\delta_1$). Thus the same two estimates (12) hold for $B_H$.

Conjugate H(s) by the fixed bare Weyl $W_{-b}$and by the low coset factor $Z^{-b_0^0}$, expressed as the corresponding exact translations of the unaliased symbol. Denote the resulting unitary $Q_1(s)$. These translations have size O($\eta$), so its exact right generator $B_1$satisfies (12) with an additional O($\eta\delta_1$) error. At $s=\eta$, by exact ordinary-lift covariance, $U_N^{-1} Z^h U_N=\operatorname{Op}_N(\mathcal E(\eta))W_b$ up to an irrelevant scalar, and indeed
\[
 (Z^{-b_0^0}U_N^{-1} Z^h U_N Z^{b_0^0})^{-1} Z^{n_1}
 (Z^{-b_0^0}U_N^{-1} Z^h U_N Z^{b_0^0}) Z^{-n_1}
       =\gamma_N\operatorname{Op}_N(Q_1(\eta)),                              \tag{13}
\]
where $\gamma_N=e_N(\omega(n_1 v_0,b))$is exactly the bare commutation scalar. Insert the exact Weyl factor, then use conjugation covariance; (13) is precisely the first critical echo identity with possibly unequal small shifts. The low coset Weyl factors commute with $Z^{n_1}$, so only a conjugation survives. No approximation to $\gamma_N$ is made.

For any fixed number $j\ge2$of additional finite differences, choose positive subgroup shifts $\delta_i=hm_i/N$for $2\le i\le j$ and recursively define
\[
 Q_i(s)=(T_{\delta_i}Q_{i-1}(s))Q_{i-1}(s)^*,\qquad
 B_i(s)=\operatorname{Ad}_{Q_{i-1}(s)}(T_{\delta_i}B_{i-1}(s)-B_{i-1}(s)).       \tag{14}
\]
The second formula is the exact right-generator identity, from differentiating the quotient. All $Q_i(0)=1$. Set $\Delta_i=\prod_{r=1}^i\delta_r$. For each fixed maximum number j and each fixed Sobolev order m, (12), (14) imply by induction
\[
 \begin{split}
 \|B_i(s)\|_{H^m}&\le C_{i,m}\Delta_i,\\
 \|B_i(s)-\Delta_i\partial_e^i b_*\|_{H^m}&\le C_{i,m}\Delta_i(s+\eta+\delta_1+\cdots+\delta_i+N^{-2}) .        \tag{15}
 \end{split}
\]
Here the shifts are at most 1, all symbols remain real/self-adjoint, and the constants are uniform in all shifts and N. To see the raw product gain, apply the exact translation difference to both terms of the preceding (15). For the error, $\|T_\delta R-R\|_{H^m}\le C\delta\|R\|_{H^{m+1}}$; the main symbol has Taylor remainder O($\Delta_{i-1}\delta_i^2$). Conjugation by $Q_{i-1}$has uniform (5), and by (6) its change to a fixed smooth input in the translated main term is O($s\Delta_{i-1}\Delta_i$) using the preceding small generator. All assertions are for every fixed m, so finitely many larger Sobolev orders needed by (5)–(6) are available inductively. There is no multiplication of an uncontrolled matrix O($N^{-2}$) residual by a large carrier. The full gain follows from the unaliased smooth exact generators.

Let $\kappa_N=N\eta\Delta_j$remain uniformly bounded and suppose $\eta+\sum_{i\le j}\delta_i\to0$. Evaluate the exact evolution in matrices, use $\|\operatorname{Op}_N(f)\|\le\|f\|_{\ell^1_0}\le C\|f\|_{H^2}$and unitary Duhamel. Integrating (15) over s in $[0,\eta]$, we obtain
\[
 \boxed{\operatorname{Op}_N(Q_j(\eta))=\operatorname{Op}_N\big(e^{i\kappa_N\partial_e^j b_*}\big)+
    O_j\big(\kappa_N(\eta+\textstyle\sum_{i\le j}\delta_i+N^{-2})+N^{-1}\big)} .        \tag{16}
\]
The last $N^{-1}$is the fixed smooth Weyl product approximation for the exponential at bounded $\kappa_N$, exactly as in the critical proof, obtained by differentiating in the bounded exponential parameter and unitary Duhamel. Uniform estimates hold for bounded parameter because the symbol is fixed smooth. Every intermediate unitary in (14) may be far from identity in matrix norm; we did not assume otherwise.

## 4. Calibrating the echo and excluding nonzero charge

Suppose the gap (1) fails; take near-survivors of a sequence of permitted dimensions/residues with loss $L\to0$. If $\eta=h/N$satisfies $N\eta^2\to0$on a subsequence, the maintained subsquare-root unbalanced theorem already contradicts this (choose a vanishing envelope containing that sequence). If $N\eta^2$has a positive bounded limit subsequence, the critical proof applies. Otherwise pass to a subsequence $N\eta^2\to\infty$. Since $\eta\le N^{-(1-\beta)}\to0$, the least integer $r\ge3$such that $N\eta^r\le1$is bounded in terms of $\beta$alone. Pass to a subsequence with r fixed. Then $N\eta^{r-1}>1$. If this is bounded along a subsequence, pass to a finite positive limit, and use $j=r-2$with all $\delta_i=\eta$so $\kappa_N=N\eta^{r-1}\to\kappa>0$. Otherwise $N\eta^{r-1}\to\infty$; set $j=r-1$, choose $\delta_1=\cdots=\delta_{j-1}=\eta$, and
\[
                 \delta_j=m_N\eta,\qquad m_N=\lceil1/(N\eta^r)\rceil .
\]
Then $1\le\kappa_N=N\eta^r m_N\le2$, and $\delta_j\le\eta+1/(N\eta^{r-1})\to0$. Pass to a subsequence with $\kappa_N\to\kappa\in[1,2]$. Thus in either case all shifts are exact integer subgroup shifts, tending to zero, with bounded j and a bounded positive phase limit; the chosen integer powers are eventually less than K (since shift <1). There is no use of a continuous power of a quantum observation. In the truly supercritical branch j≥2 (the j=1 bounded case would contradict $N\eta^2\to\infty$).

The near-survivor of (1) is projectively fixed, up to $O(\sqrt L)$, by **every** integer power of the subgroup observations at its three dates, as in the exact finite projection identity of the previous native affine theorems. In particular (13) is a fixed word in the first two available subgroup generators; its scalar phases cancel as a group commutator. Then each expression (14) at $s=\eta$is implemented by conjugating the preceding word by $(Z^h)^{m_i}$and multiplying by its inverse. The bare scalar of (13) cancels exactly at the first recursive step, and any scalar-commutator spectator's first commutator is scalar and further commutators identity. The number of factors is at most a constant times $2^j$with j bounded in terms of $\beta$, independent of the integer powers $m_i$; projective all-power fixing avoids a word length proportional to the magnitude of an exponent. Thus each exact word fixes the near-survivor up to $O_\beta(\sqrt L)$. Low coset translations are exactly those already included in (13). The argument on the arbitrary-dimensional spectator uses no actual-to-spectator quantization or norm dimension factor.

Finally set $g_j=\partial_e^j b_*$. It is a fixed real nonconstant smooth symbol by the native stripe in (9). Choose a sufficiently small fixed rational $v\ne0$such that $F_v=T_vg_j-g_j$is nonconstant (avoid the discrete k* periods) and $\kappa(p+q)\|F_v\|_\infty<\pi$. One final commutator with $(Z^h)^{\ell_N}$, $\ell_N/K\to v$, cancels any remaining scalar at the operator level. From (16) and fixed smooth Weyl calculus its one-actual-endpoint principal symbol is $e^{i\kappa F_v(z)}$in operator norm. At fixed actual degree, tensor telescoping gives the full physical outgoing/incoming principal phase $e^{i\kappa\sum_a n_a F_v(z_a)}$, $n_a=+1,-1$, tensored with spectator identity. This word also fixes the near-survivor up to $o(1)$.

Since $K=N/h\ge N^{1-\beta}\to\infty$, the genuine all-parameter common classical observation groups act invariantly on every positive Husimi limit of the actual marginal of the near-survivor, by the same exact projective all-power fixation, fixed-time Egorov and vanishing low coset shifts as the preceding native subgroup theorem. The final word's expectation is 1. A unit-circle function with expectation 1 is 1 almost surely. By the small phase range and $\kappa>0$, this implies the real charge relation $\sum_a n_a F_v(z_a)=0$almost surely. On every exact invariant physical equality-pattern stratum of this marginal, the maintained actual distinct-pair invariant rigidity yields Haar one-point marginals and pairwise product Haar for distinct representatives. The variance of that relation is therefore exactly $\operatorname{Var}_{m_0}(F_v)\sum_C(\sum_{a\in C}n_a)^2$. The variance is zero only if every class charge vanishes, contradicting $p-q\ne0$. All compactness and probability arguments here concern only fixed actual tensor degree. This proves the claimed uniform (1), including with the scalar spectator class.

## 5. Conditional unequal moments and remaining scope

For independently uniform marks in any prescribed residue cosets $b_j^0+h\mathbb Z/K$and any surjective affine constraint system with k rows over $\mathbb Z/K$, the unchanged exact character expansion of the subgroup theorem gives an unbalanced operator norm bound $K^k\rho_{p,q,\beta}^{\lfloor(d-1)/2\rfloor}$. Actual trace moments cost at most $N^{p+q}/K$per character term by subgroup rank (or $N^{p+q}$with a deterministic unit spectator matrix coefficient, via slicing). Thus all fixed unequal actual trace moments vanish on Heisenberg clocks for $k=o(d/\log N)$at every fixed polynomial spacing exponent $\beta<1$, even with arbitrary low residues prescribed. No balanced moments, full Gaussian law, pin comparison, or deterministic BGS conclusion follow. The proof does not cover superpolynomial approaches to $h\asymp N$with unbounded echo order; the fixed-order Sobolev constants and word lengths are not asserted uniform in j. At $h=N$ the subgroup is trivial, so no such strict gap could hold.

**Dependencies and verification boundary.** Maintained native ordinary integer-lift Weyl and bare covariance, fixed literal first-jet stripe and actual pair invariant uniqueness, native projective all-power fixing, subgroup character expansion, subcritical arbitrary spectator and critical unbalanced echo. The new proof is the uniform exact quantum-torus Sobolev transport (3)–(7), the exact ordered iterated finite-difference recursion (10)–(16), and bounded-order subgroup calibration in §4. Finite tests/Lean accompany the exact algebra, Sobolev multiplier budget and calibration, not the full analytic theorem or unrestricted BGS.
