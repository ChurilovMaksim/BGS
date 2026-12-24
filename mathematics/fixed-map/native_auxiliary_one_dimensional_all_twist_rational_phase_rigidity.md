# Exact auxiliary one-dimensional all-twist rigidity of rational primitive phase changes

**Stable claim:** BGS-TRACE-1240

**Independently audited scoped theorem.** Use the literal corrected plane Weyl kick and metaplectic normalization of the actual BGS map at the nonzero **algebraic literal** \(\tau=10^{-80}\). At auxiliary integer dimension \(K=1\), the exact comb trace identity is valid for every twist fixed by the d-period linear return. Suppose a comparison assigns dimension-independent primitive action shifts in \(\mathbb Z[1/41]/\mathbb Z\), hence algebraic 41-power roots of unity for the unit multipliers (with the genuine repeat law). If the rephased auxiliary \(K=1\) plane sectors still have all their twisted d-return traces of modulus exactly one, then at every odd \(d\) with \(3\nmid d,\ 5\nmid d\) the rephasing is constant on each of two prescribed index-two cosets of the bare root group. These constants are fixed by the two period-one root phases through the repeat law. In particular, if the primitive period-one actions were unchanged already at auxiliary \(K=1\), **every period-d primitive action is unchanged modulo1** for all such d. These d form a positive-density set (density \(4/15\)) of clocks. This is a concrete, stronger exact auxiliary twist constraint absent from the finite-block comparison preserving numerical W17/charge caps. It is not a bound on the actual physical high-clock unmarked trace and does not solve BGS.

The crucial extra input is the exact all-twist one-dimensional unitarity constraint, not the numerical bound alone. For \(K=1\), merely \(|\operatorname{Tr}_{\rm twist}|\le1\) for every twist would in fact force equality if the sector moduli remain unchanged, because Parseval and the actual all-twist equality give total squared norm equal to the number of twists. The proof uses Lindemann–Weierstrass at the actual rational nonzero coupling, not a generic-\(\tau\) argument, and the special extremal level sets of the literal Hamiltonian.

## 1. Exact algebraic scalar fibre return at \(K=1\)

Use the definitions from the audited exact odd trace source §§2–5 and the all-integer comb extension in physical_primitive_diagonal_phase_modulus_joint_20261208.md §1. Let \(L=\left(\begin{smallmatrix}3&-4\\-2&3\end{smallmatrix}\right)\), \(G_d=\operatorname{Fix}(L^d)\) in the bare torus. The dual twist labels are \(\chi=(\alpha,\delta)\in\operatorname{Fix}((L^d)^T)\), with associated character on \(G_d\)
\(\zeta_\chi(X)=e(\chi\cdot (L^d-I)X)\), \(e(s)=e^{2\pi i s}\). This identification follows from \(G_d\cong\mathbb Z^2/(L^d-I)\mathbb Z^2\), via \(X\mapsto(L^d-I)X\). Each twist coordinate is rational.

At K=1 the integer Weyl lattice representation \(R_{(a,b)}=e(bq)f(q-a)\) has normalized quotient functional
\[
 \Theta_\chi f=\sum_{n\in\mathbb Z}e(-\alpha n)f(\delta-n).
\]
It satisfies \(\Theta_\chi R_{(a,b)}=e(\alpha a+\delta b)\Theta_\chi\) by shifting n. The corresponding twist comb distribution is
\[
 C_\chi=\sum_{n\in\mathbb Z} e(-\alpha n)\delta(q-\delta-n),
\]
also with character \(e(\alpha a+\delta b)\) under \(R_{(a,b)}\). These combs are normalized in the same way at all twists, using the one-dimensional Hilbert quotient. Covariance \(\mu_L R_n=R_{Ln}\mu_L\) sends \(\chi\) to \(\chi'=L^{-T}\chi\). In the associated phase-space coordinates \(x=(q,p)=(\delta,-\alpha)\), this is exactly \(x'=Lx\), by the symplectic identity \(J L^{-T}=LJ\) for \(J=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)\). The kick preserves each twist.

For a Fourier mode \(e^{2\pi i(kq+lp)}\), the plane Weyl operator at K=1 is \(\mathcal T_{(-l,k)}=(-1)^{kl}R_{(-l,k)}\). The corrected plane symbol has coefficient \((-1)^{kl}c_{kl}\), where \(c_{kl}\) is that of \(f-1/10\) in the literal finite Hamiltonian. This is exactly the correction of the audited odd descent source §5; the mixed term has l=±1, so the half-shift of q supplies the sign. The effective scalar Hamiltonian on the K=1 twist fibre is thus
\[
 a_\chi=\sum_{k,l}c_{kl}e(-l\alpha+k\delta)=f(\delta,-\alpha)-1/10.
\]
It is real algebraic since all \(c_{kl}\) are algebraic and all twist coordinates rational. The plane kick is \(\exp(i\tau \operatorname{Op}_{h_1}a)\) in these conventions (the factor K is 1), so the corresponding scalar on an outgoing twist is \(e^{i\tau a_\chi}\).

The one-step metaplectic scalar is also algebraic at every rational twist. Here is a direct argument to fix this issue, not using an unproved statement about abstract metaplectic phases. The exact kernel at K=1 is \(C_1 e(F_0(Q,q))\), \(C_1=e_8(1)/2\), \(F_0=-(3Q^2-2Qq+3q^2)/8\), \(e_8(s)=e(s/8)\). Apply it distributionally to \(C_\chi\):
\[
 C_1\sum_{n\in\mathbb Z} e(-\alpha n)e(F_0(Q,\delta+n)).
\]
Choose a positive integer L0 multiple of 8 and four times the denominators of \(\alpha,\delta\). Split \(n=r+L_0 k,\ 0\le r<L_0\). All k-dependent phase terms except \(Q L_0 k/4\) are integers: the quadratic term \(-3L_0^2k^2/8\), mixed \(-3rL_0k/4\), twist \(-\alpha L_0 k\), base \(-3\delta L_0k/4\). Therefore the k sum is exactly \((4/L_0)\sum_{j\in\mathbb Z}\delta(Q-4j/L_0)\). The residual coefficient on any rational Q in this comb is a finite sum of roots of unity times the algebraic prefactor \((4/L_0)C_1\). By covariance the full result is a scalar multiple of \(C_{\chi'}\); its coefficient at the prescribed representative \(\delta'\in[0,1)\) is the scalar, nonzero by the exact fibre unitarity. This coefficient is algebraic by the finite Gauss calculation (and the modulus is one by unitarity). This also ensures \(\delta'\) belongs to the residual support whenever the coefficient is nonzero. The twisted-comb normalizations are those of the all-character trace identity; no \(\tau\)-dependent metaplectic factor is introduced.

Hence the actual auxiliary scalar d-return at every fixed twist, including all \(\chi\in\widehat G_d\), is
\[
 v_\chi(\tau)=\rho_\chi e^{i\tau A_\chi},\qquad |\rho_\chi|=1,\quad
 \rho_\chi\ \text{algebraic},\quad
 A_\chi=\sum_{t=0}^{d-1}\big(f(L^t(\delta,-\alpha))-1/10\big)
                \in\overline{\mathbb Q}\cap\mathbb R .       \tag{1}
\]
The choice of outgoing instead of incoming kick merely cyclically shifts the sum on a periodic twist. The product of algebraic metaplectic scalars gives \(\rho_\chi\). The exact auxiliary all-twist comb formula gives
\[
 v_\chi(\tau)=\sum_{X\in G_d}\zeta_\chi(X)b_{1,d}(X),
\]
where \(b_{1,d}\) is the plane sector coefficient with the physical common scalar convention. If a convention suppresses a common unit scalar, restore it to obtain this equality; it does not alter any modulus or rephasing constraint.

## 2. Lindemann–Weierstrass forces disjoint single-action-class supports

Let \(\eta_X\) be the total rephase at a root of \(G_d\): for least period e|d and its primitive orbit gamma, \(\eta_X=e((d/e)\Delta S_\gamma)\). Suppose these are 41-power roots of unity and the rephased auxiliary sector sum has modulus one for every \(\chi\):
\[
 \left|\sum_X\zeta_\chi(X)\eta_X b_{1,d}(X)\right|=1.        \tag{2}
\]
Set \(U_\eta=\mathcal F\operatorname{diag}(\eta_X)\mathcal F^{-1}\) for the normalized finite character Fourier transform (forward sign \(+\)). It is a unitary matrix, with algebraic entries. Then the new return vector is \(U_\eta v(\tau)\). Partition the dual twist set into classes C_A of equal real algebraic action value \(A_\chi=A\). The class vector \(v_A\) has components \(\rho_\chi\) on C_A and zero elsewhere. Hence at every output character \(\chi\),
\[
 (U_\eta v(\tau))_\chi=\sum_A q_{\chi,A}e^{i\tau A},
                    \qquad q_{\chi,A}=(U_\eta v_A)_\chi
                         \in\overline{\mathbb Q}.
\]
On taking modulus square and grouping distinct algebraic differences \(D=A-A'\), condition (2) says
\[
 \sum_D \left(\sum_{A-A'=D}q_{\chi,A}\overline{q_{\chi,A'}}-\mathbf1_{D=0}\right)
                       e^{i\tau D}=0 .
\]
The exponents \(i\tau D\) for distinct D are distinct algebraic numbers, since actual \(\tau\ne0\) is algebraic. Their coefficients are algebraic. Lindemann–Weierstrass exact linear independence thus forces every coefficient to be zero. Thus the same finite exponential polynomial has modulus exactly one for **all** real coupling values t. If it had at least two nonzero frequency coefficients, let A_max and A_min be the largest and smallest real frequencies among them. The nonzero difference \(A_{\max}-A_{\min}\) occurs for precisely this pair in their nonzero support, contradicting the zero coefficient just established. Hence there is exactly one nonzero \(q_{\chi,A}\), of modulus one.

Consequently the vectors \(U_\eta v_A\) for distinct A have mutually disjoint supports and every nonzero entry has modulus one. Unitarity of \(U_\eta\) gives
\[
           |\operatorname{supp}(U_\eta v_A)|
                     =\|U_\eta v_A\|_2^2=|C_A|.           \tag{3}
\]
The proof allows arbitrary degeneracies of A inside a class; no unjustified distinctness among all actual periodic action sums is assumed.

## 3. Explicit extremal action classes at odd \(d,\ 3\nmid d\)

For the literal (2.3) Hamiltonian,
\[
 f(q,p)=c(q)+(1-c(q))a(q,p),\quad c(q)=\cos14\pi q,\quad
 a(q,p)=(1+\cos2\pi q)
       [.1+.01\sin2\pi q+.01\cos(2\pi p-\alpha_0)].
\]
Thus \(0\le a\le.24<1\) and the bracket is≥.08>0. Therefore \(-1\le f\le1\). The maximum is attained exactly at \(q\in\frac17\mathbb Z/\mathbb Z\), any p; the minimum exactly at \(q=1/2\), any p. A periodic orbit action sum of f attains \(+d\) or \(-d\) only if every point lies in the corresponding extremal level set.

For the minimum q=1/2 fixed at all clocks, the first coordinate of \(L(q,p)\) forces \(4p=0\bmod1\). On that set the second coordinate maps \(p\mapsto 3p\bmod1\). At odd period d the only fixed p values are 0 and 1/2. Hence the minimum class \(C_-\) has exactly the two fixed twists \((\alpha,\delta)=(0,1/2),(1/2,1/2)\), with action \(A=-11d/10\).

For the maximum, q and the next q in \((1/7)\mathbb Z/\mathbb Z\) force \(p\in(1/28)\mathbb Z/\mathbb Z\). This finite torus subgroup is L-invariant. Its 7-primary component is the full \((\mathbb Z/7)^2\). Modulo7 the characteristic polynomial of L is \(x^2+x+1\), and \(L-I\) is invertible, so \(L^3=I,\ \operatorname{Fix}(L^d)=\{0\}\) on that component when \(3\nmid d\). Thus only the 2-primary part remains, q=0 and p∈(1/4)Z/Z. Again p→3p; at odd d only p=0,1/2. The maximum class \(C_+\) therefore consists exactly of the two fixed twists \((0,0),(1/2,0)\), with action \(A=9d/10\).

We need the exact common phases on these two classes. At the four fixed twists let \(\alpha,\delta\in\{0,1/2\}\) and choose L0=8 in the derivation of §1. Evaluate the output at Q=δ. Since \(F_0(\delta,\delta+r)=-(4\delta^2+4\delta r+3r^2)/8\), the one-step metaplectic scalar is
\[
 \rho^{(1)}_{\alpha,\delta}
   =\tfrac14\sum_{r=0}^7 e_8(1-4\delta^2-4\delta r-3r^2-8\alpha r).
\]
The four values are exactly
\[
 \begin{array}{c|cc}
 &\alpha=0&\alpha=1/2\\ \hline
 \delta=1/2&1&1\\
 \delta=0&-i&i
 \end{array}
\]
by finite integer-residue counts. For \(\delta=1/2\) both sums have four residues 0 and two each 3,7 (these latter cancel). For \(\delta=0,\alpha=0\) the residues are two each 1,5 and four 6; for \(\alpha=1/2\) two each 1,5 and four 2. These calculations use the exact common plane kernel normalization, not a phase approximation. For d odd, the d-return phases are powers of the one-step scalars: \(v_{C_-}\) has two equal entries 1; \(v_{C_+}\) has entries \((-i)^d,(i)^d=-(-i)^d\).

## 4. Index-two coset rigidity, and full phase rigidity at the stated clocks

Let \(\chi_*=(1/2,0)\), nontrivial order-two twist fixed by \(L^T\). Its character \(\zeta_*=\zeta_{\chi_*}\) on \(G_d\) is nontrivial, since the root/twist dual identification is exact. Put \(H^+=\{X:\zeta_*(X)=1\}\) (index two subgroup), \(H^-=\{X:\zeta_*(X)=-1\}\) (other coset).

By §3, inverse character Fourier transform of the two entries of \(v_{C_-}\) is a nonzero character multiple of \(1+\zeta_*(X)\), supported exactly on \(H^+\); likewise inverse transform of \(v_{C_+}\) is a nonzero character multiple of \(1-\zeta_*(X)\), supported exactly on \(H^-\). Multiplication by \(\eta_X\) does not change these supports. Any function supported on H+ has Fourier coefficients invariant under shifting twist by \(\chi_*\); a function supported on H− changes sign under that shift. Hence their Fourier supports are unions of pairs \(\{\chi',\chi'+\chi_*\}\). By (3), each \(U_\eta v_{C_\pm}\) has support size precisely two. It is therefore supported on exactly one such pair, with equal entries for the H+ function and opposite entries for H−. The nonzero entries all have modulus one by §2.

Taking inverse transforms and dividing the original nonzero function pointwise on its own coset now shows
\[
 \eta_X=c_\pm\,\zeta_{\Delta\chi_\pm}(X)
                  \quad (X\in H^\pm),\qquad |c_\pm|=1,      \tag{4}
\]
for some actual group characters \(\zeta_{\Delta\chi_\pm}\) (inverse signs can be absorbed into their labels). This is exact already for odd d with \(3\nmid d\); it only used algebraicity of the phase multipliers in §2.

Now if \(5\nmid d\) the finite group order \(|G_d|=|\det(L^d-I)|\) is coprime to 41. Indeed modulo41 the distinct eigenvalues of L are \(-4,10\): use \(\sqrt2=17\bmod41\), and both eigenvalues have order exactly 5 (direct modular powers; 10 is the inverse of −4). Thus \(L^d-I\) is invertible mod41 unless 5 divides d. For two points X,Y in the same coset, (4) implies that \(\eta_X/\eta_Y\) is a root of unity of order dividing \(|G_d|\), while by assumption it is a 41-power root. Their orders coprime forces \(\eta_X=\eta_Y\). Therefore the phase is constant on each of the two cosets at every stated d.

Finally each coset contains a period-one root. The restriction of \(\zeta_{\chi_*}\) on \(G_d\) to \(G_1\) is the corresponding character at period one raised to d, since \(L^d-I=\sum_{t=0}^{d-1}L^t(L-I)\), and \(\chi_*\) is invariant under \(L^T\). At odd d this is the same nontrivial order-two character. Thus both signs occur among the fixed roots. The constant of each coset equals the corresponding fixed-root primitive rephase raised to d. If period-one actions were unmodified at K=1, both constants are 1 and \(\eta_X=1\) on ALL \(G_d\) at these d. In particular for every primitive gamma of period d, \(e(\Delta S_\gamma)=1\), i.e. its dimension-independent action shift is zero modulo1, and hence its phase at every integer auxiliary or physical dimension is original. This is genuine phase rigidity on a positive-density set of periods for rational common-action comparisons satisfying the extra exact all-twist constraint.

Optional observation on cap vs equality: the actual K=1 twisted returns all have modulus1; hence finite Fourier Parseval gives \(\sum_X|b_{1,d}(X)|^2=1\) in the unnormalized forward convention. Rephasing preserves these moduli. Therefore if every rephased twisted trace merely satisfied the original cap \(\le K=1\), their average squared modulus would still be exactly1 and all must equal1. So this theorem may equivalently be imposed by reproducing the **literal K=1 auxiliary all-character cap on every twist** (with its exact constant1), not merely a fixed-band O(K) numerical cap. Existing finite-block comparisons preserve W17-form bounds at selected large dimensions, not this auxiliary cap at K=1.

The density of d with \(2,3,5\nmid d\) is \(4/15\). This proof does not assert rigidity for every period, for arbitrary nonalgebraic action changes, or for the infinite coupled exact closure problem. Nor does it estimate the true coherent sum of untouched primitive phases. It exposes a mathematically specific actual auxiliary constraint that the earlier numerical comparisons did not reproduce.


## 5. All applicable odd canonical clocks, including multiples of 5, freeze at the physical level

The preceding character conclusion (4) holds for every odd \(d,\ 3\nmid d\), without any condition on divisibility by 5. Its 41-primary character ratios become trivial after raising to the physical dimension \(N=41^n\) throughout the canonical band, even if they need not be trivial at the auxiliary dimension itself.

For completeness the exact 41-primary group exponent is elementary. As in the audited split Pell arithmetic, modulo 41 the eigenvalues \(-4,10\) of L have order 5. If \(5\nmid d\) then \(|G_d|\) is prime to 41. If \(5\mid d\), the direct matrix power gives
\[
 L^5-I=41\begin{pmatrix}82&-116\\-58&82\end{pmatrix}=41B_0,\qquad
 \det B_0=-4\not\equiv0\pmod{41}.
\]
Write \(d=5\cdot41^t u\) with \(u\) not divisible by 41. Over \(\mathbb Z_{41}\), raising \(I+41^s B\) to the 41st power gives
\(I+41^{s+1}(B+41C)\) for s≥1 by the binomial expansion (all higher terms have valuation≥s+2). Raising to the unit exponent u leaves the leading normalized matrix congruent to \(uB\bmod41\). Induction therefore proves
\(L^d-I=41^{1+t}B_d\) with \(B_d\) invertible over \(\mathbb Z_{41}\). Hence both 41-primary Smith exponents of \(G_d\cong\mathbb Z^2/(L^d-I)\mathbb Z^2\) equal \(1+v_{41}(d)\); its 41-primary exponent is exactly \(41^{1+v_{41}(d)}\).

By (4) the ratio \(\eta_X/\eta_Y\) for roots in the same H± coset is a character value, and also a 41-power root by hypothesis. Its order thus divides the 41-primary exponent just computed. If \(N\nmid d\), that order divides N (or is 1 for \(5\nmid d\)). It follows that \(\eta_X^N=\eta_Y^N\) within each coset. Each coset contains a period-one root, as in §4. If the two fixed-root action multipliers at the physical N equal one, then their repeated factors at d are one as well, so \(\eta_X^N=1\) for ALL X in \(G_d\). This assumption holds automatically for any fixed pair of 41-primary rational period-one action shifts as N tends along the tower, and for block-dependent shifts it holds under the intended exact primitive short-prefix protection at the physical N (pointwise protection, as in the previous coherent comparisons). No assumption that the phases are unchanged at auxiliary K=1 is needed for this physical-level conclusion.

The canonical clock interval \([5N/4,7N/4]\) contains no multiple of N. Thus on **every odd canonical clock \(d\) with \(3\nmid d\)**, of density \(1/3\), any such dimension-consistent rational comparison reproducing the exact K=1 all-twist cap and protecting the fixed roots at physical N must have \(\eta_X^N=1\) on the entire root group. Consequently its full physical trace, not only the primitive subtotal or matched terms, at these clocks is exactly \(\operatorname{Tr}U_N^d\). This is a restriction on the comparison and does not evaluate those actual trace values; in particular we have not shown a positive contribution from this one-third clock subset. It explicitly defeats arbitrary exact coherent finite-block first-trace fitting on that subset when the additional exact auxiliary cap and rational action compatibility are imposed. A similar statement holds at any clock satisfying odd d, \(3\nmid d\), \(v_{41}(d)<n\).


## 6. Galois high-digit rigidity on the minimum-action root coset for all periods

There is a further rigorous extension that does not require \(d\) odd or \(3\nmid d\). Assume the same rational 41-primary phase comparison, exact auxiliary K=1 all-twist cap, and physical pointwise protection of primitive periods one and two. For a physical dimension \(N=41^n\), write \(e_d=0\) if \(5\nmid d\), and \(e_d=1+v_{41}(d)\) otherwise; this is the 41-primary exponent index of \(G_d\) proved in §5. If \(2e_d\le n\), then **the physical phase multiplier \(\eta_X^N\) is exactly one on an explicit subset of \(G_d\) of size at least \(|G_d|/4\)** for EVERY d. For odd d this is the minimum-class index-two coset, including when \(3\mid d\). For even d it is one or two explicit quarter cosets, described below. In the canonical window the conductor condition fails only on a vanishing fraction \(O(N^{-1/2})\) of clocks: if \(2(1+v_{41}(d))>n\) then \(41^{\lfloor n/2\rfloor}\mid d\). The bound is on the number of roots, not their positive half-pressure mass.

### 6.1 Galois high-digit separation and a small sparse-unitary lemma

Let \(v_A\) be any action-class vector from §2. For finite \(G_d\), all its twist labels and root characters have rational denominators dividing the group exponent. By §1 the exact metaplectic scalar lies in a cyclotomic field whose 41-primary conductor exponent is at most \(2e_d\): in the finite Gauss formula all phase terms are rational quadratic expressions in twist coordinates and output point, divided by 8, and the rational summation prefactors and \(e_8(1)\) add no factors 41 to the conductor. The same is true of the original root characters. Thus a common cyclotomic field E contains all \(v_A\) and Fourier character entries with conductor's 41-adic valuation at most \(2e_d\le n\). Enlarge it to contain the \(N\)-th roots of unity. All \(\eta_X\) are 41-power roots; choose a finite \(R\ge n\) with all \(\eta_X\in\mu_{41^R}\) (root group finite). If \(R=n\), the physical multipliers already equal 1. Otherwise, in the enlarged cyclotomic field containing all phases, for every integer \(\ell\bmod41^{R-n}\) there is an automorphism fixing E and sending \(\zeta_{41^R}\mapsto\zeta_{41^R}^{1+41^n\ell}\), by the coprimality Chinese remainder theorem for the prime-to-41 part of the conductor. In particular
\[
       \sigma_\ell(\eta_X)=\eta_X(\eta_X^N)^\ell .
\]
All these automorphisms commute with complex conjugation, since the extension is cyclotomic and abelian.

Let \(u_A=\mathcal F^{-1}_{\rm unnorm}v_A\), \(S_A=\operatorname{supp}(\mathcal F_{\rm unnorm}(\eta u_A))\) (the usual forward character sum with no normalization, inverse normalized by group order). By §2–3, \(|S_A|=|C_A|=:s\) and all nonzero transformed coefficients have modulus one. Applying \(\sigma_\ell\) leaves the support set fixed and unit moduli unchanged. Decompose by physical phase value \(v\):
\[
 w_v(X)=\eta_X u_A(X)\mathbf1_{\{\eta_X^N=v\}},\qquad q_v=\mathcal F_{\rm unnorm}w_v .
\]
For every \(\ell\), \(\sum_v v^\ell q_v\) has support exactly \(S_A\), every nonzero entry modulus 1. Finite frequency orthogonality in \(\ell\) shows each \(q_v\) has support contained in \(S_A\). If \(w_v\ne0\), the elementary finite Fourier uncertainty inequality \(|\operatorname{supp} w_v|\ |\operatorname{supp}q_v|\ge g=|G_d|\) gives \(|\operatorname{supp}w_v|\ge g/s\). (Indeed \(\|q_v\|_\infty\le\sqrt{|\operatorname{supp}w_v|}\|w_v\|_2\), and \(\|q_v\|_2^2=g\|w_v\|_2^2\).) Since the \(w_v\) supports are disjoint, there are at most \(s\) nonzero ones.

We need the following fully elementary sparse-unitary fact: **in a cyclic 41-primary group, every set of t distinct exponents with \(2\le t\le4\) has a unique nonzero ordered difference.** Suppose not. Translate the first exponent to 0 and, for every ordered pair of distinct indices, choose a distinct ordered pair with the same difference. Encode these equalities as homogeneous integer linear relations in the remaining t−1≤3 exponents. Every row has Euclidean norm at most \(\sqrt8\). A real solution of these same relations with all t coordinates distinct would have a unique largest difference, contradiction. Hence its rational/real solution subspace is contained in the union of the finitely many pair-equality hyperplanes, and so in at least one such hyperplane (a vector space over an infinite field is not a finite union of proper subspaces). This means some pair-difference row lies in the rational row span of the encoded relations. Choose independent spanning relation rows and a nonsingular pivot minor of order ≤3, with nonzero integer determinant \(\Delta\) of absolute value at most \((\sqrt8)^3<41\) by Hadamard's bound. Cramer's rule expresses the forced pair-difference row as a rational combination with denominator dividing \(\Delta\). Multiplying by \(\Delta\) gives an integral row relation, valid modulo the original 41-power group order. Since \(\Delta\) is invertible modulo that order, the pair of original exponents are equal, contradiction. This proves the sparse difference fact. Consequently a nonzero trigonometric polynomial on a finite cyclic 41-power group with at most four frequency support elements and constant modulus must be a monomial: the unique difference of any support of size≥2 has a nonzero coefficient in its squared modulus, impossible.

Apply this to each scalar function \(\ell\mapsto\sum_v v^\ell q_v(\chi)\), \(\chi\in S_A\), when \(s\le4\). We proved it has at most four frequencies; its modulus is identically1. Thus exactly one nonzero \(q_v(\chi)\) occurs at each such \(\chi\), of modulus1. In particular the nonzero supports \(S_v=\operatorname{supp}q_v\) now form a disjoint partition of \(S_A\). If there are b≥2 distinct nonzero \(w_v\), apply the support uncertainty inequality again and sum over their disjoint supports:
\[
 |\operatorname{supp}u_A|\ \ge\ g\sum_v |S_v|^{-1}
                              \ \ge\ gb^2/s.               \tag{5}
\]
For \(s=2\) or \(s=4\), this is incompatible with \(\operatorname{supp}u_A\) of size at most \(g/2\). In that situation there is just one v: **the physical phase \(\eta_X^N\) is constant on the entire support of \(u_A\)**. This Galois argument handles even periods whose minimum-class metaplectic coefficients are not all the same.

### 6.2 Explicit minimum-action supports at every clock

For odd d, the minimum class C− of §3 has two fixed twists, regardless of divisibility by 3. Its inverse Fourier support is exactly the H+ coset of size g/2. At even d it has exactly four twists \(\alpha\in(1/4)\mathbb Z/\mathbb Z,\delta=1/2\), as already seen from q=1/2 throughout the orbit. The Gauss scalar formula in §3, now evaluated also at \(\alpha=1/4,3/4\), gives the one-step scalars \(e_8(1),e_8(5)\) respectively (for α=1/4, there are two residues 0,4 and four residue1; for α=3/4, two 0,4 and four5). Their product along the period-two loop is \(-i\). The fixed twists still have scalar1. Thus the d-return coefficients at these four twists are, in order α=0,1/4,1/2,3/4,
\[
                    (1,s_d,1,s_d),\qquad s_d=(-i)^{d/2}.
\]
Write \(\chi_{1/4}=(1/4,0)\), invariant under \((L^d)^T\) for even d. Its group character \(\zeta_{1/4}\) has exact order4 by duality. With a nonzero common phase and factor \(g^{-1}\), the inverse Fourier transform on \(G_d\) of the minimum class vector is
\[
       (1+\overline{\zeta_{1/4}(X)}^2)
                        (1+s_d\overline{\zeta_{1/4}(X)}).
\]
Thus it vanishes unless \(\zeta_{1/4}(X)=\pm1\). If \(s_d=1\) it is supported exactly on the quarter coset \(\zeta_{1/4}=1\); if \(s_d=-1\), exactly on the quarter coset \(\zeta_{1/4}=-1\); and if \(s_d=\pm i\) it is supported on the union of both such quarter cosets (half the group). In particular \(|C_-|=4\) and support ≤g/2 for every even d. The Galois argument of §6.1 proves a single common physical ratio on this entire minimum-class support.

That support always contains an unchanged root of least period at most two. For odd d or even \(s_d\ne-1\), the root X=0 is in it. For \(s_d=-1\) we have \(d\equiv4\bmod8\). The restriction of \(\zeta^{(d)}_{1/4}\) to \(G_2\) is \((\zeta^{(2)}_{1/4})^{d/2}\), by \(L^d-I=\sum_{t=0}^{d/2-1}L^{2t}(L^2-I)\) and twist invariance under \(L^2\). The period-two twist has order4, so there is a root in \(G_2\) with \(\zeta^{(2)}_{1/4}=i\); \(d/2\equiv2\bmod4\) sends it to −1 at d. Thus the minimum-class phase constant is 1 whenever the physical primitive phases of periods one and two were unchanged.

For every d in the physical band satisfying \(2e_d\le n\), irrespective of its divisibility by 2,3,5, this establishes the exact unchanged minimum-class root subset of size at least g/4. It is a direct algebraic consequence of the auxiliary twist cap plus the rational phase law and literal scalar Hamiltonian, not a perturbative estimate. It does not infer that all phases outside that subset are free, and it does not infer a positive actual signed trace from the unchanged roots.


## 7. All odd clocks: an actual isolated length-three action class with nowhere-zero inverse character vector

The remaining odd clocks divisible by 3, including arbitrary multiples of 7, can be handled by one explicitly identified nonextremal actual action class. The key is a cyclotomic denominator bound before an exact finite enumeration, not a numerical claim of globally distinct action sums. This improves the earlier odd-clock coverage to all odd physical clocks satisfying \(2e_d\le n\), hence density \(1/2\) of the canonical window up to a vanishing density of high-41-primary exceptions. As before exact auxiliary K=1 cap and protected physical fixed-root phase are assumed.

### 7.1 A finite denominator bound for an action class of strongly negative mean

Take the explicit period-three orbit of L in physical twist coordinates
\[
 (5/14,12/14)\longmapsto(9/14,12/14)
               \longmapsto(7/14,4/14)\longmapsto(5/14,12/14).
\]
The three q-coordinates all have \(c(q)=\cos14\pi q=-1\). At the first two \(\cos2\pi q<0\), so \(f=-1+2a\le-.76\) (use \(a\le.12(1+\cos2\pi q)\)); at the third q=1/2, f=−1. Therefore the orbit mean of f is at most −.84, strictly less than −3/4. It is an algebraic number in \(\mathbb Q(\zeta_{28})\), denoted \(a_*\). For every \(3\mid d\) define the action class of interest as \(A_\chi=d(a_*-1/10)\).

We claim that any periodic twist whatsoever with mean f equal to \(a_*\) has coordinates of denominator dividing 784, before considering d odd. Let its actual rational denominator be D, and average the orbit f sum over the Galois automorphisms of \(\mathbb Q(\zeta_{\mathrm{lcm}(D,28)})\) fixing \(\mathbb Q(\zeta_{28})\). The target \(a_*\) is fixed; the coefficients of the literal f are fixed because they are in Q(i); and each automorphism acts on twists by multiplying their rational coordinates by its unit exponent. Thus all conjugates have the same target mean f, and at every point f≥c(q).

Call a q-coordinate good if \(7q\) has denominator dividing 28, equivalently \(196q\) integral modulo1. For a bad q, the mean under these automorphisms of \(e(7q)\) has modulus at most 1/2. To verify this exactly, use CRT for the prime-power parts of its denominator. If any 2 or 7 part exceeds the base conductor exponent of 28, averaging the higher digits with exponent fixed at 1 modulo the base p-power gives zero, by finite geometric sum in that prime. If instead a prime p outside \(\{2,7\}\) occurs, averaging its units has normalized Ramanujan sum zero for p-power order ≥p², and −1/(p−1) at primitive order p; the latter has modulus≤1/2 since p≥3. These facts follow simply by subtracting the multiples of p from the sum over all residues modulo p^k. The other independent prime factors have mean modulus at most1. This proves the bad-q bound on the averaged cosine. For a good q use only the universal lower bound −1.

If two consecutive orbit q's are good, \(q'=3q-4p\bmod1\) gives \(784p\) integral modulo1 and both coordinates of that point have denominator dividing784. Since L is an integral invertible matrix, the original twist also has denominator dividing784. Otherwise no two consecutive q's can be good, so at least half of a cyclic d-orbit is bad. The Galois averaged mean of c(q) would then be at least
\(-\frac12-\frac12\cdot\frac12=-3/4\).
The averaged mean of f is at least this, contradiction to \(a_*<-3/4\). Thus the denominator must divide784.

For odd d we reduce the denominator further. Since \(784=16\cdot49\), the 2-primary part of a point of odd period is fixed by L: its action modulo16 has 2-power order because \(L\equiv I\bmod2\) (successively square \(I+2B\)). The fixed group of L has exponent2, as the integer Smith factors of L−I, determinant −4 and entry gcd2, are 2 and 2. The odd-period twist therefore has denominator dividing \(2\cdot49=98\).

### 7.2 Exact finite enumeration in the 98 denominator torus

On that finite torus L has order21: modulo2 it is identity; modulo49 its order is21, since \(L^3-I=7B\) with B invertible modulo7 and the binomial lift gives \(L^{21}=I\bmod49\), while modulo7 its order is3. Thus every orbit length divides21. The following is a self-contained exact integer enumeration of its action means, with no floating-point equality tests. Use \(z=\zeta_{196}\), whose minimal polynomial is \(\Phi_{196}(z)=\sum_{j=0}^6(-1)^j z^{14j}\), degree84 (derive from \(\Phi_{49}\) by \(z\mapsto-z^2\)). For grid q=a/98,p=b/98, put \(c_2=z^{14a}+z^{-14a}\), \(r_4=(2-c_2)(2+z^{2a}+z^{-2a})\), \(\mathrm{sin}_2=z^{2a-49}-z^{-2a-49}\), \(\mathrm{mix}_{10}=(-3-4z^{49})z^{2b}+(-3+4z^{49})z^{-2b}\). The literal f obeys exactly
\(4000 f=2000 c_2+100r_4+5r_4\mathrm{sin}_2+r_4\mathrm{mix}_{10}\).
Negative exponents reduce modulo196. Multiply each orbit sum by \(21/\text{length}\), reduce modulo the minimal polynomial to degree<84. Equal integer coefficient vectors characterize exactly equal means f, since normalization 84000 is common to all.

Here is directly replayable Python (all integer operations):

    D=98; Z=196; DEG=84
    def mul(A,B):
        C={}
        for i,x in A:
            for j,y in B:
                k=(i+j)%Z
                C[k]=C.get(k,0)+x*y
        return list(C.items())
    def fp(a,b):
        c2=[(14*a,1),(-14*a,1)]
        r4=mul([(0,2),(14*a,-1),(-14*a,-1)],
               [(0,2),(2*a,1),(-2*a,1)])
        sin2=[(2*a-49,1),(-2*a-49,-1)]
        mix10=[(2*b,-3),(-2*b,-3),(2*b+49,-4),(-2*b+49,4)]
        P=[0]*Z
        for i,x in ([(i,2000*x) for i,x in c2]
                    +[(i,100*x) for i,x in r4]
                    +[(i,5*x) for i,x in mul(r4,sin2)]
                    +mul(r4,mix10)):
            P[i%Z]+=x
        return P
    def red(P):
        P=P[:]
        for i in range(Z-1,DEG-1,-1):
            q=P[i]
            P[i]=0
            for j in range(6):
                P[i-DEG+14*j]-=q*((-1)**j)
        return tuple(P[:DEG])
    seen=set(); classes={}; target=None
    for a in range(D):
        for b in range(D):
            if (a,b) in seen: continue
            orb=[]; x,y=a,b; P=[0]*Z
            while (x,y) not in seen:
                seen.add((x,y)); orb.append((x,y))
                P=[u+v for u,v in zip(P,fp(x,y))]
                x,y=(3*x-4*y)%D,(-2*x+3*y)%D
            assert (x,y)==(a,b) and 21%len(orb)==0
            key=red([(21//len(orb))*v for v in P])
            classes.setdefault(key,[]).append(orb)
            if (35,84) in orb: target=key
    assert len(seen)==98**2 and len(classes)==287
    assert classes[target]==[[(35,84),(63,84),(49,28)]]

The last checks were replayed by an independent-integer arithmetic ECMAScript implementation of the same explicit formulas; all coefficients are bounded well within exact integer ranges. They certify that the target mean corresponds to exactly the single length-three orbit on the entire denominator98 torus, which contains all possible odd-period members of this actual class by §7.1. No unproved action independence assumption.

### 7.3 Nowhere-zero inverse class vector and full-root rigidity for odd multiples of three

For odd d with 3|d the class \(C_*\) has exactly these three twists. Their \(d\)-return metaplectic scalars are equal: the twists are cyclic shifts of the same length-three orbit and the one-dimensional bare scalar products commute, so their cyclic return products, repeated d/3 times, coincide. Hence its inverse Fourier class vector \(u_*\) is a common nonzero scalar multiple of the sum of three unit group characters. It is **nowhere zero on \(G_d\)**. Indeed the sum of three unit complex numbers can be zero only when their ratios are primitive third roots (elementary triangle equality or \(2+2\cos \alpha=1\) calculation). But \(3\nmid|G_d|\) for odd d: modulo3 \(L=\left(\begin{smallmatrix}0&2\\1&0\end{smallmatrix}\right)\), \(L^2=-I\), so for every odd exponent \(L^d-I\) is invertible mod3. All character ratios have order dividing \(|G_d|\); they cannot be nontrivial cubic roots of unity.

Apply the Galois high-digit support proof in §6.1 to this s=3 class whenever \(2e_d\le n\). If the physical phase had b≥2 distinct values on its support, the support-count inequality (5) would force \(g=|\mathrm{supp}\,u_*|\ge gb^2/3\ge4g/3\), impossible. Thus the physical multiplier is constant on all roots, not merely a coset. Protection of the fixed root X=0 forces the constant1. This means for EVERY odd d divisible by 3 with the stated conductor bound, the entire traced rooted sum at physical N is unchanged: \(p_{N,d}^{\rm comparison}=p_{N,d}\) exactly. Combined with §5 (all odd d with 3∤d), the comparison trace is rigid on all odd canonical clocks except a set of vanishing relative size (high 41-primary conductor only). This conclusion uses only the algebraic rational common-action phase law, exact auxiliary K=1 cap, and physical pointwise fixed-root protection. It is not a sign or magnitude estimate on the actual odd traces.


## 8. The length-three isolated class is actually unique at all periods; full rigidity also for even multiples of three

The Galois averaging denominator bound of §7.1 did not use oddness and proved denomination dividing \(784=16\cdot49\) for **any** periodic twist attaining the target mean \(a_*\). Therefore it suffices to replay the finite integer action-class check on the entire denominator784 torus instead of reducing its 2-primary part. The isolated length-three class still remains the unique orbit of its mean. Moreover the ratio characters from its three twists have order dividing14, since each twist coordinate has denominator14. Consequently its inverse sum of three unit characters cannot vanish at any root for ANY period d containing these twists, even if \(|G_d|\) is divisible by3: the ratio cannot be a nontrivial cube root. This strengthens §7 to all \(3\mid d\), odd or even.

The enlarged exact replay uses \(\zeta_{784}\) with minimal polynomial
\(\Phi_{784}(z)=\sum_{j=0}^6(-1)^jz^{56j}\) of degree336, since \(784=8\cdot98\). The L-order on the denominator784 torus divides168: modulo16 its order divides8 by L≡I mod2 and successive squaring; modulo49 order21 as in §7. Thus common mean normalization \(168\cdot4000\) suffices. For q=a/784,p=b/784, replace the exponents \(14a,2a,2b,49\) in §7.2 by \(7a,a,b,196\) respectively. The target orbit grid points now are \((280,672),(504,672),(392,224)\). The following independent exact replay is optimized only by caching the q-dependent terms; it examines all 614656 points or their complete cycles, with no approximate value filtering.

    D=784; Z=784; DEG=336; STEP=56; PERIOD=168
    def mul(A,B):
        out={}
        for i,x in A:
            for j,y in B:
                k=(i+j)%Z
                out[k]=out.get(k,0)+x*y
        return list(out.items())
    cache={}
    def qparts(a):
        if a in cache: return cache[a]
        c2=[(7*a,1),(-7*a,1)]
        r4=mul([(0,2),(7*a,-1),(-7*a,-1)],
               [(0,2),(a,1),(-a,1)])
        sin2=[(a-196,1),(-a-196,-1)]
        rows=([(i%Z,2000*x) for i,x in c2]
              +[(i,100*x) for i,x in r4]
              +[(i,5*x) for i,x in mul(r4,sin2)])
        cache[a]=(r4,rows)
        return cache[a]
    def addf(P,a,b):
        r4,rows=qparts(a)
        for i,x in rows: P[i]+=x
        for i,x in r4:
            P[(i+b)%Z]-=3*x
            P[(i-b)%Z]-=3*x
            P[(i+b+196)%Z]-=4*x
            P[(i-b+196)%Z]+=4*x
    def key(P,fac):
        P=[v*fac for v in P]
        for i in range(Z-1,DEG-1,-1):
            q=P[i]
            if q:
                P[i]=0
                for j in range(6):
                    P[i-DEG+STEP*j]-=q*((-1)**j)
        return tuple(P[:DEG])
    target_points=[(280,672),(504,672),(392,224)]
    P=[0]*Z
    for a,b in target_points: addf(P,a,b)
    target=key(P,PERIOD//3)
    seen=bytearray(D*D); matches=[]; hist={}
    for a in range(D):
        for b in range(D):
            if seen[a*D+b]: continue
            x,y=a,b; orb=[]; P=[0]*Z
            while not seen[x*D+y]:
                seen[x*D+y]=1
                orb.append((x,y))
                addf(P,x,y)
                x,y=(3*x-4*y)%D,(-2*x+3*y)%D
            h=len(orb)
            if (x,y)!=(a,b) or PERIOD%h: raise ValueError("orbit")
            hist[h]=hist.get(h,0)+1
            if key(P,PERIOD//h)==target: matches.append(orb)
    expected={1:4,2:14,3:64,4:24,6:224,8:16,
              12:384,21:448,24:256,42:1568,84:2688,168:1792}
    if sum(seen)!=D*D or hist!=expected or matches!=[target_points]:
        raise ValueError("exact mean-class certificate")

The exact corresponding integer ECMAScript replay produced that orbit histogram (total 7,482 orbits) and exactly the one expected match. This verifies uniqueness across the ENTIRE denominator bound, without use of parity. For every \(3\mid d\) the isolated class \(C_*\) thus consists of the same length-three twist orbit repeated \(d/3\) times. Its three d-return metaplectic scalars are equal by cyclic scalar product. Ratios of the three twist characters on \(G_d\) have order dividing14, because the differences of these specific rational twist coordinates have denominators dividing14. They are not nontrivial cubic roots; hence the inverse class vector \(u_*\) is nowhere zero on every \(G_d\) containing this orbit. This is stronger than the odd-order-group argument from §7.

For any d with \(3\mid d\) and \(2e_d\le n\), apply §6.1 to this s=3 class. The support inequality (5) forces a single physical phase on ALL roots; protection of X=0 forces phase1, exactly as before. Together with §5 and §7, we obtain **complete root-group phase and trace rigidity on every odd clock or multiple of 3 in the canonical window, except O(N^-1/2) relative conductor exceptions**. The union has density \(1/2+1/3-1/6=2/3\). For the remaining even clocks not divisible by3 the minimum-class partial rigidity of §6 still applies, including arbitrary 2-adic valuations when the conductor condition holds.

This exact algebraic auxiliary constraint fixes a majority of every macroscopic physical clock band for rational common-action rephasings with K=1 all-twist cap and protected fixed-root phases. It does not estimate the value of the actual untouched traces, and does not impose such phase changes on the literal system. Independent audit/replay requested of the enlarged finite enumeration and strengthened nowhere-zero assertion; the general denominator bound was already audited in §7.
**Primary external theorem.** Lindemann–Weierstrass in the linear-independence form for exponentials of distinct algebraic arguments over algebraic coefficients: S. A. Popescu, *A simple and self-contained proof for the Lindemann-Weierstrass theorem*, arXiv:2306.14352v2 (2023), Theorem 3.2, already registered as EXT-POPESCU-2023. Section 2 checks every frequency and coefficient is algebraic at the literal nonzero rational coupling. No quantitative cancellation is inferred from this theorem. The accompanying exact rational and modular verifier checks the four Gauss residues and base lifting arithmetic, not the analytic theorem or its general proof. A second integer verifier checks the unique isolated period-three action class over the entire 784² denominator grid. Both normal and -OO runs succeeded independently.
