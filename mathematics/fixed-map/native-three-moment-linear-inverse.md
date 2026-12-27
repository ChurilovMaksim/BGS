# Three-moment calibrated score inversion: exact algebraic rigidity and linear metric stability at fixed physical coupling

**Registry:** BGS-TRACE-1777. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

**New one-step inverse theorem.** This strengthens the four-atom Hausdorff and fixed-physical-time two-Weyl-probe inverse. The group of four actual half-character boundary shifts acts through exactly three nontrivial parity signs; its score invariants of degrees one, two and three already determine the translation orbit. Crucially, a controlled difference of exact quantum probe series transports this ideal algebraic invariant inverse to the true one-step moment law at small **physical** time, even when \(N\tau\to\infty\). The metric error becomes linear in the complete one-step moment error, not its fourth root. This is not a reconstruction from Heisenberg-time moments.

## 1. Setting and conclusions

Let \(S\subset\mathbb Z^2\setminus\{0\}\) be a common fixed finite score support of size s and \(\|v\|_1\le L\), with \(N\ge2L\) odd and distinct carriers in S nonzero modulo N. Let
\[
 A_g(x)=\sum_{v\in S}g_v e(v\cdot x)W_v,\qquad
 B_g(x)=e^{iN\tau A_g(x)}M_N ,
\]
using the actual common bare metaplectic and fixed ordinary Weyl gauge. The scores are centered Hermitian, and \(\|g\|_1,\|g'\|_1\le M,\ M\ge1\). The actual h=0,m=1 fibre is \(H=(\tfrac12\mathbb Z/\mathbb Z)^2\). Write \(g^y_v=e(v\cdot y)g_v\) for its four coefficient transforms. Define the complete one-step moments
\[
             \mathcal M_j(g)=\tfrac14\sum_{y\in H}
                       \operatorname{Ad}(B_g(y))^{\otimes j}.
\]
Let \(V_\chi\), \(\chi\in\mathbb F_2^2\), denote the real Hermitian coefficient blocks for the four character parities on H, and \(g_\chi\) their orthogonal components in the Euclidean coefficient norm. There is no ambiguity in the Hermitian pairing and these blocks: since N odd and \(N\ge2L\), congruence \(v+w=0\bmod N\) within this support implies the integer equality \(w=-v\), and opposite integer carriers have the same parity. Coefficients of unpaired carriers are zero whenever necessary. The real coefficient space is a closed real subspace of the complex coefficients, with its Euclidean metric; Weyl orthogonality identifies it isometrically with centered supported Hermitian scores.

**Theorem A (exact three-moment inverse for arbitrary algebraic strength).** If g,g′ are algebraic, the common dimensionless \(N\tau\) is nonzero real algebraic, and
\[
                 \mathcal M_j(g')=\mathcal M_j(g),\qquad j=1,2,3,
\tag{1}
\]
then \(g'=g^{y_0}\) for some \(y_0\in H\), even if some parity blocks vanish. Conversely such translations give exact equality of all complete conditional laws at every compatible m,h. Two nonzero specified coefficients with independent parity characters select \(y_0=0\).

**Theorem B (uniform linear three-moment metric inverse at fixed physical time).** Drop algebraicity. Assume that the reference g has all three nontrivial parity amplitudes bounded below by
\(\kappa=\min_{\chi\ne0}\|g_\chi\|_2>0\). Put \(C=7L^2\),
\[
 \begin{split}
 C_{\rm inv}&=1+6/\kappa+M(1+6M^2/\kappa)/\kappa^3,\\
 e_*&=3 C^2M\sqrt{s}\,|\tau|.
 \end{split}
\tag{2}
\]
Suppose \(0<|\tau|\le1,\ CM|\tau|\le1/2,\ e_*\le1\), and \(21 C_{\rm inv}M^2e_*\le1/2\). If the maximum op-norm difference of the three complete moments is at most \(\varepsilon\), then
\[
 \boxed{
   \operatorname{dist}_2(g',Hg)
     :=\min_{y\in H}\|g'-g^y\|_2
        \le 2 C_{\rm inv}|\tau|^{-3}\varepsilon .}
\tag{3}
\]
For the actual native reference, \(s=32,L=10,M\le10\) for the stated bounded class, and one may use \(\kappa\ge1/1000\): the three nontrivial parity blocks contain carriers \((1,0),(0,1),(1,1)\) with respective magnitudes at least \(1/20,3/1000,1/400\). The last follows from \(r_1=1/2\) in the hopping coefficient \((-3-4i)/1000\); fixed ordinary Weyl phases do not affect magnitudes. Thus at the literal \(\tau=10^{-80}\), \(C_{\rm inv}<7\cdot10^{15}\), \(e_*<9\cdot10^{-73}\), and all smallness conditions hold by an enormous margin uniformly every tower N.

With two nonzero exactly specified independent-parity calibration coefficients, if the bound (3) is below twice their minimum magnitude, the selected translate is zero. At fixed physical \(\tau\) this occurs eventually for every \(\varepsilon_N\to0\). A calibrated comparison then has the following improved canonical energy stability for the same nonnegative bounded compactly supported weight \(w(m/N)\):
\[
 \left|\sqrt{\mathcal V_N(B_{g'})}-\sqrt{\mathcal V_N(B_g)}\right|
       \le 2 C_{\rm inv} C_w |\tau|^{-2} N^{5/2}\varepsilon,
 \qquad
 \mathcal V_N(B)=N^{-2}\sum_m w(m/N)|\operatorname{Tr}B(0)^m|^2 .
\tag{4}
\]
Consequently \(\varepsilon=o(N^{-5/2})\) suffices for square-root stability and transfer of any bounded canonical limit, and \(\varepsilon=o(N^{-3})\) for unconditional additive \(o(1)\). These improve the previous sufficient \(o(N^{-10})\) and \(o(N^{-12})\) precisions (four-atom inverse), in this reference nonzero-parity bounded class. No actual moment comparison with a known limiting spectral law is assumed or proved.

## 2. Ideal H-invariant tensor maps

For any real Hermitian coefficient vector a define the three ideal tensor averages
\[
           J_j(a)=\tfrac14\sum_{y\in H}(a^y)^{\otimes j},\qquad j=1,2,3,
\]
with Hilbert tensor norms. Projecting each tensor slot onto its parity subspace uses orthogonal projections of norm one. A component with slot parities \(\chi_1,\ldots,\chi_j\) is precisely \(a_{\chi_1}\otimes\cdots\otimes a_{\chi_j}\) if their sum is zero in \(\mathbb F_2^2\), and zero otherwise. This follows by the four-character average. In particular J1 determines the even block; the tensor component \((\chi,\chi)\) of J2 determines \(a_\chi\otimes a_\chi\) for every nontrivial \(\chi\). Equality of real rank-one tensors forces equality up to sign (a zero block must remain zero). The J3 component of the three distinct nontrivial parities is their cross tensor, so if all three nonzero, their three signs have product +1. If at most two nontrivial blocks are nonzero, arbitrary signs on them extend to a character tuple of H because any two distinct nontrivial characters are a basis. Thus
\[
              J_1(a)=J_1(g),\,J_2(a)=J_2(g),\,J_3(a)=J_3(g)
                       \ \Longrightarrow\ a=g^y .
\tag{5}
\]
This handles repetitions and absent parity blocks, unlike requiring generic four distinct atoms.

Here is a precise global quantitative version for nonzero reference amplitudes. Fix \(g\) with all three \(\ge\kappa\), any candidate \(h\) in the bounded class (no lower bound on its amplitudes required), and set \(\eta=\max_{j\le3}\|J_j(h)-J_j(g)\|\). For real Hilbert vectors a,b and \(A=\|a\|>0\), one has
\[
    \min_{\sigma=\pm1}\|b-\sigma a\|
                 \le 2 A^{-1}\|b^{\otimes2}-a^{\otimes2}\|.
\tag{6}
\]
Proof: put B=\|b\| and \(u=|\langle a,b\rangle|\), choose sign so the inner product is nonnegative. The squared tensor difference is \((A^2-B^2)^2+2(AB-u)(AB+u)\), while the squared selected distance is \((A-B)^2+2(AB-u)\). If \(B\ge A/2\), first square dominates \(A^2(A-B)^2\), second term at least \(A^2(AB-u)\), giving ≥\(A^2/2\) times squared distance. If \(B<A/2\), first square at least \(9A^4/16\), distance² at most \((A+B)^2\le9A^2/4\), giving ≥\(A^2/4\) times squared distance. This establishes (6), including b=0.

Apply to each nontrivial block with the J2 projection: signs \(\sigma_i\) satisfy \(\|h_i-\sigma_i g_i\|\le2\eta/\kappa\); J1 yields \(\|h_0-g_0\|\le\eta\). If \(\sigma_1\sigma_2\sigma_3=-1\), the J3 cross tensor and triangle imply
\[
  2\kappa^3 \le \eta +6M^2\eta/\kappa .
\tag{7}
\]
Indeed compare \(h_1\otimes h_2\otimes h_3\) with \(\sigma_1g_1\otimes\sigma_2g_2\otimes\sigma_3g_3\) by telescoping the three factors, each other factor norm ≤M; J3 compares the first product with the unsigned reference. Thus for \(\eta<2\kappa^3/(1+6M^2/\kappa)\) the signs are compatible with one y∈H, and summing block distances yields \(\operatorname{dist}(h,Hg)\le(1+6/\kappa)\eta\). If \(\eta\) is at least that threshold, the trivial bound \(\operatorname{dist}(h,Hg)\le2M\) gives \(\operatorname{dist}(h,Hg)\le M(1+6M^2/\kappa)\eta/\kappa^3\). In both cases
\[
                   \operatorname{dist}(h,Hg)\le C_{\rm inv}\eta .
\tag{8}
\]
The bound does not require local selection of a branch, or that candidate parity amplitudes themselves stay nonzero before comparing.

## 3. Exact algebraic identity from only three actual moments

For a fixed algebraic score at y∈H, its Hermitian eigenvalues and spectral projectors are algebraic. Temporarily replace physical dimensionless coupling by arbitrary complex s and use the analytic adjoint extension \(T_{a^y}(s)X=e^{is A_{a^y}(0)}X e^{-is A_{a^y}(0)}\). Its matrix entries are finite exponential sums with algebraic frequencies and coefficients. The same holds for all three tensor powers, averages and their differences. Cancel common Ad(M_N)^{⊗j} on the right in (1). At a nonzero algebraic s, equality of all entries forces an entire analytic identity of these three moment families: collect equal algebraic exponents and use Lindemann–Weierstrass. For each j≤3 the analytic function \(\tfrac14\sum_y (T_{a^y}(s)-I)^{\otimes j}\) is a sum of the known lower-degree moment tensors tensored with identity (with slots permuted), so its equality also holds identically. Its coefficient of \(s^j\) is exactly \(\tfrac14\sum_y(i[A_{a^y}(0),\cdot])^{\otimes j}\), by the first Taylor term in each factor. The complex linear map from supported score coefficients to this commutator is injective on centered matrices, since a commutant of the full matrix algebra is scalar and trace zero removes it. On its real Hermitian subspace the derivative also admits a real left inverse. Applying a left inverse in the j tensor slots gives equality of the three ideal J_j. Formula (5) finishes exact inverse. Converse and calibration follow from R fixing H and the two independent characters separating H, as established for the common four-atom family. This reasoning never assumes injectivity of approximate matrix logarithms, nor a uniform noncollision gap of numerical exponentials.

## 4. True scaled low-probe response and difference remainder

For a score at zero write \(D_a=iN[A_a(0),\cdot]\), \(T_a=e^{\tau D_a}=\operatorname{Ad}(e^{iN\tau A_a(0)})\). Work over real Hermitian Hilbert space \(\mathcal K_\mathbb R\) with normalized HS norm. Use the four real probe vectors
\[
 P_{j,\mathrm R}=(W_{e_j}+W_{e_j}^\ast)/2,\qquad
 P_{j,\mathrm I}=(W_{e_j}-W_{e_j}^\ast)/(2i),\quad j=1,2,
\]
and their direct-sum vector P. Since Hermitian and imaginary-Hermitian parts give squared norm sum equal to the complex norm, \(\|P\|^2=2\). Operators \(D_a,T_a\) preserve the real Hermitian space. The real linear leading map into the four-probe direct sum is
\(L_N(a)=(D_aP_{j,\mathrm R},D_aP_{j,\mathrm I})_{j=1,2}\).
Exactly the sine-chord/Weyl orthogonality argument of the physical-time inverse gives
\[
 \|L_N(a)\|^2=\sum_j\|D_aW_{e_j}\|_2^2
       \ge16\sum_{v\in S}|a_v|^2(v_1^2+v_2^2)
       \ge16\|a\|_2^2 .
\tag{9}
\]
It holds for every Hermitian coefficient vector, independent of boundedness. Thus the real Hilbert left inverse \(L_N^\dagger=(L_N^\ast L_N)^{-1}L_N^\ast\) has norm at most 1/4. This inverse is just used as a known test operation on the four-probe output; no complexity constraint or recovery of eigenbases assumed.

Define the actual response in the coefficient real Hilbert space by
\[
 F_N(a)=L_N^\dagger\left(\frac{((T_a-I)P_{j,\mathrm R},
                                    (T_a-I)P_{j,\mathrm I})_{j=1,2}}{\tau}\right)
              =a+E_N(a).
\tag{10}
\]
The exact difference-of-series remainder of native-fixed-physical-coupling-calibrated-inverse.md (equations (4)–(7)) gives, for any two bounded score lists a,b, the norm difference of the higher terms on each complex coordinate probe at most \(8 C^2 M\tau^2\|a-b\|_1\). Its proof uses integer intermediate labels of length ≤1+(r−1)L, ordinary exact commutator and r-slot telescope, so every high-order modular wrap is included without approximation or parity assertion. Taking the two-probe direct sum, passing to its real/imaginary split (same norm), dividing by \(|\tau|\) and applying \(L_N^\dagger\), we have
\[
             \|E_N(a)-E_N(b)\|_2\le 2\sqrt{2s} C^2M|\tau|\,\|a-b\|_2
                        \le e_* \|a-b\|_2 .
\tag{11}
\]
In particular \(E_N(0)=0\), \(\|E_N(a)\|\le e_*M\) for the bounded class. **Important:** we make no assertion that \(F_N\) or \(E_N\) commutes with the half-character action. Very high-order Weyl terms can wrap around odd N and change their label parity. All such effects are included in the exact difference estimate (11), and will be absorbed, not discarded.

## 5. Obtain true response moments and absorb uniform perturbation

Define actual response moments
\[
      I_j(a)=\tfrac14\sum_{y\in H}F_N(a^y)^{\otimes j}.
\tag{12}
\]
These are exactly H-invariant even without equivariance of \(F_N\), since replacing a by \(a^{y_0}\) merely permutes the four signed input coefficient vectors a^y. Both \(\mathcal I=(I_j)\) and \(\mathcal J=(J_j)\) have this invariance.

From observed tensor moments cancel the common Ad(M_N)^{⊗j} right unitary. If their differences in op norm are ≤ε, then the four-atom moments of \((T_{a^y}-I)^{\otimes j}\) differ by at most \((2^j-1)\varepsilon\), by expansion over all nonempty subsets of slots and the available lower-order moments (empty subset cancels). For any operator Q on the jth real tensor representation, the norm of the direct-sum tensor data obtained by applying Q to every probe tuple is at most
\[
       \|Q\|\Big(\sum_{\ell=1}^{4}\|P_\ell\|^2\Big)^{j/2}
         =2^{j/2}\|Q\|.
\]
This is simply the sum of the squared norm bounds over tensor input tuples. Apply \((L_N^\dagger)^{\otimes j}\) to the direct-sum tensor data and divide by \(\tau^j\), exactly as (10),(12). We obtain
\[
 \eta_{\rm act}:=\max_{1\le j\le3}\|I_j(h)-I_j(g)\|
       \le\max_j (2^j-1)2^{j/2}4^{-j}|\tau|^{-j}\varepsilon
       \le |\tau|^{-3}\varepsilon .
\tag{13}
\]
No ambient dimension factor; the real operator norm is the same as the given complexified normalized-HS norm.

For \(j\le3\), expand \(F_N(a)^{\otimes j}-a^{\otimes j}\) as the sum of the \(2^j-1\) tensor products of a and \(E_N(a)\) having at least one E. Comparing a,b in each product by a j-slot telescope, every changed slot term includes a factor e_*: either it is the changed E controlled by (11), or the changed ordinary slot has a different remaining E-slot of norm at most \(e_* M\). All other slots have norm ≤M since e_*≤1. Thus the difference of the two error tensors is bounded by
\[
      j(2^j-1)e_* M^{j-1}\|a-b\|
                  \le21e_*M^2\|a-b\|.
\tag{14}
\]
Choose a minimizer \(y_0\) for \(\operatorname{dist}(h,Hg)\), replace g in the moment comparison by \(g^{y_0}\) using the exact H-invariance from (12), and then compare every pair \(h^y,(g^{y_0})^y\). Their coefficient distances all equal the same minimum, since the *input* character action is orthogonal. Apply (14) and average to obtain
\[
 \max_{j\le3}\|J_j(h)-J_j(g)\|
   \le \eta_{\rm act}+21e_* M^2\operatorname{dist}(h,Hg).
\]
Use (8) and the stipulated \(21 C_{\rm inv} e_* M^2\le1/2\) to absorb the latter term. Formula (13) gives (3). This proves the claimed **linear metric** inverse. In particular it excludes hypothetical exact nonalgebraic ambiguity beyond dyadic translation in this small physical-time reference class as a consequence, without the algebraic specialization of §3.

For the literal constants, \((1+6/\kappa)+M(1+6M^2/\kappa)/\kappa^3\le6001+10\cdot600001\cdot10^9<7\cdot10^{15}\) for \(\kappa\ge10^{-3},M\le10\); \(e_*\le3\cdot700^2\cdot10\sqrt{32}\cdot10^{-80}<9\cdot10^{-73}\). Therefore \(21 C_{\rm inv}e_*M^2<2\cdot10^{-53}\). The reference amplitudes and bounded class do not require a decreasing physical \(\tau\).

## 6. Calibration and canonical energy stability

As in the exact inverse, a nonzero translate changes sign of at least one independently calibrated specified nonzero coefficient. If the bound (3) is below twice their minimum magnitude this is impossible, so the chosen translate is literal. With centered supported Hermitian matrices, orthogonality yields \(\|A_{g'}(0)-A_g(0)\|_{2,\mathrm{norm}}=\|g'-g\|_2\). Unitary Duhamel in the normalized HS norm yields
\[
 \|B_{g'}(0)-B_g(0)\|_{2,\mathrm{norm}}
       \le N|\tau|\,\|g'-g\|_2
       \le 2C_{\rm inv} N|\tau|^{-2}\varepsilon .
\]
Telescope the powers in that same norm using real unitary factors, and use \(|\operatorname{Tr}X|/N\le\|X\|_{2,\mathrm{norm}}\). The weighted vector norm triangle gives
\[
 |\sqrt{\mathcal V_N(B_{g'})}-\sqrt{\mathcal V_N(B_g)}|
     \le \|B_{g'}(0)-B_g(0)\|_{2,\mathrm{norm}}
                   \left(\sum_m m^2 w(m/N)\right)^{1/2}.
\]
Since the last factor is \(\le C_w N^{3/2}\) for the fixed weight, this is (4). The trivial bound \(\mathcal V_N\le O_w(N)\) gives the additive \(O_{w,g,\tau}(N^3\varepsilon)\) bound without assuming energies bounded. The constants may be enormous as \(\tau\) is tiny but are independent of N.

## 7. Scope and verification

This uses the actual finite one-step cover and common bare of TRACE-522, the exact scaled commutator probe bounds of the separately reviewed physical-time calibrated inverse, and elementary real Hilbert-space tensor invariant geometry of the four parity characters. The exact theorem's sole external ingredient is the already registered qualitative Lindemann–Weierstrass specialization. The metric theorem is fully difference-based finite-N quantum algebra, with no external transcendence or semiclassical remainder. The finite-support and common bare assumptions are essential, and the linear inverse constant depends on nonvanishing reference parity amplitudes. Approximate calibrated data are additional metric information; they do not follow from long-time conditional averages or imply universal eigenangle statistics unless an appropriate comparison law in the same class and precision is independently supplied. The actual pin at fixed physical \(\tau\) remains an open BGS problem.

Finite verification targets: exact orbit invariant parity sign relations, general rank-one tensor sign estimate and absorption arithmetic, independent numerical direct Weyl-probe response at a small physical nonzero time for finite N including a deliberately wrapped high-order path. Lean may formalize the scalar positivity and sign arithmetic; it does not claim to encode the full finite quantum operator series or LW external leaf.
