# A fixed-grid native quantum expander from just two dates and one adjacent branch

## 1. Uniform constant, including the fixed alphabet 41

Use the literal odd-dimensional native map \(U_N=e^{iN\tau A_N}M_N\), \(\tau=10^{-80}\), and primitive \(Z=T_N(0,1)\). For every odd divisor \(K\mid N\) with \(K\ge9\), \(h=N/K\), and any integer low offset \(b\), use **three** common-frame tests
\[
 D=Z^h,\qquad E=(U_NZ^b)^*D(U_NZ^b),\qquad E'=Z^{-1}EZ.
\]
Only the first two chronological dates appear. The extra observation is precisely a one-coordinate branch at the first low offset, not a third chronological date or any adjustment of the underlying propagator. For each of \(R(V)=V,\bar V,V\otimes\bar V\) and for arbitrary residues \(c_0,c_1,c_2\bmod K\), let \(P_j\) be the affine grid-order projector for \(R(D),R(E),R(E')\) respectively, at the indicated character. There exist \(c>0,N_0\) independent of \(K,b,c_j\) such that at \(N\ge N_0\)
\[
 \left\|\frac{P_0+P_1+P_2}{3}\right\|\le1-c.
\]
In the adjoint representation the norm is restricted to the orthogonal complement of the normalized identity \(E_0=N^{-1/2}\operatorname{vec}(I)\) if all residues vanish. When at least one is nonzero the whole-space assertion holds: on the identity line the norm is precisely the fraction of zero residues. This is an all-frequency **one-body/first balanced moment** gap. Previously TRACE2043/2056 needed four channels and an unspecified large alphabet cutoff; their statements cover higher degrees, which the present direct probe does not assert. The original, unaugmented pair of tests is not proved a quantum expander.

Consequently any trace-one density nearly invariant under conjugation by the three cyclic groups in trace norm is close in trace norm to \(I/N\), uniformly in dimension, not just close in smooth tests. The conclusion applies to individual marginals of arbitrary entangled near-survivors, hence forces nearly maximal one-body entropy normalized by \(\log N\). Genuine two-date independent marked products have constant first-moment contraction for this exact small alphabet; see §5, including the diamond-norm preparation and closed-pulse boundary.

## 2. Bounded symbols from *actual* affine-cancelling words

Conjugating all three one-body groups by \(Z^b\) removes \(b\) exactly since \(D,Z\) commute. It is therefore sufficient to use \(b=0\) below; there is no rate assumption on \(b/N\). In the ordinary unimodular coordinates \((p,q)=((3,-2)\cdot z,(-4,3)\cdot z)\), the two true classical group actions are \(A_t(z)=z+t a,\ B_s(z)=H(H^{-1}z+s b_*)\), \(a=(-3,4), b_*=(-1,0)\), \(H=\exp(\tau X_h), X_h=\pm J\nabla h/(2\pi)\); reserve \(h_N=N/K\) for the quantum step when confusion is possible. The primitive observable is \(Z=\operatorname{Op} e(d\cdot z)\) in these coordinates, \(d=(4,3)\), \(e(u)=\exp(2\pi i u)\). Indeed the inverse unimodular change gives the original second coordinate \(4p+3q\). A consistent reversal of the group parameters or Hamiltonian-flow sign does not change any norm or the mode support below.

Use the actual words from TRACE2043 §2,
\[
 Q_m=E'^m E^{-m}=Z^{-1}E^m Z E^{-m},\qquad C_{m,n}=D^nQ_mD^{-n}Q_m^{-1}.
\]
The exponents of every generator in \(C\) sum to zero. Consequently all projected affine phases cancel on \(C\) and all its conjugates, even for independently prescribed characters of \(E,E'\). Uniformly in the true grid parameters \(s=m/K,\ t=n/K\),
\[
 C_{m,n}=\operatorname{Op}_N e(f_{s,t})+O(N^{-1}),\quad
 \Delta_s(z)=d\cdot(B_s z-z),\quad f_{s,t}(z)=\Delta_s(A_tz)-\Delta_s(z).
\]
Here one uses the lift at fixed \(s\); its constant is immaterial. This is the fixed-symbol sine/Duhamel Egorov and product estimate of TRACE2043 §2 applied *before* any parameter limit. Its uniform constants depend on finitely many smooth seminorms on compact time families. The same estimate for a conjugate of \(C\) gives \(e(f_{s,t}\circ G_{uv})\), \(G_{uv}=A_{u/K}B_{v/K}\). A quantum word of two allowed subgroup powers implements this pullback by composing the pullbacks in their required order; the inverse words allow either convention. All such conjugated commutators have bounded length independently of \(K\). The smooth symbols and their derivatives of each fixed order are uniformly bounded. This argument does not take semiclassical limits of the primitive \(K\)-periodic generator itself as a smooth symbol.

## 3. Three or fewer exact observables separate the physical torus

Write \(h=\sum c_\ell e_\ell\) and \(d_{uv}=(ua+vb_*)/K\). The smallness of \(\tau\) is used quantitatively once, without ever replacing the true data by their first variations. With a fixed harmless choice of sign of the Hamiltonian field,
\[
  Y_{s,t}(z)=d\cdot[X_h(z+s b_*+t a)-X_h(z+t a)-X_h(z+s b_*)+X_h(z)].
\]
The Fourier coefficient of \(Y_{s,t}\) at \(\ell=(j,k)\) is
\[
 y_\ell=\pm i(3j-4k)c_\ell\,[e(-js)-1]\,[e((-3j+4k)t)-1].
\]
The following uniform real-phase estimate is useful:
\[
 \left\|\tau^{-1} f_{s,t}\circ G_{uv}-Y_{s,t}(\cdot+d_{uv})\right\|_{C^1}
 \le 10^{13}\tau .                                                  \tag{1}
\]
Indeed the explicit native \(h=A(q)+D(q)\cos(2\pi p-\alpha)\) has coefficient mass \(<4\) and \(|\ell|\le9\), as in the two-grid steering theorem. Use \(\|X_h\|_\infty\le100,\ \|DX_h\|\le10^4,\ \|D^2X_h\|\le10^6\). Moving the single translation to the right in \(B_s\) makes the net translated perturbation two signed tiny flows. The piecewise ODE estimate §3 of that theorem with total absolute time \(2\tau\) gives the error at most \(4\cdot10^9\tau^2\) in \(C^1\) in
\[
 B_s z=z+s b_*+\tau[X_h(z+s b_*)-X_h(z)]+\text{error}.
\]
Dot with \(d\) of length five and take the translation difference: its normalized \(C^1\) error is at most \(4\cdot10^{10}\tau\). Relative to its bare translation the conjugator has position error \(\le 201\tau\) and derivative error \(\le 20001\tau\). The first two derivative norms of \(Y\) are at most \(2\cdot10^7\). The chain rule and the mean value estimate (also composing the preceding remainder) give (1) with room to spare. In particular \(\|f_{s,t}\|_\infty<3000\tau\). These estimates on the *true* functions are needed for exact separation, not a conclusion holding only up to \(O(\tau)\) macroscopic distance.

The zero momentum row of \(Y\) vanishes. The only other rows have \(j=\pm1\), with vertical support \(S=\{0,\pm1,\pm6,\pm7,\pm8\}\). For \(K\ge11\) take the target list \(\ell=(1,0),(1,1)\); for \(K=9\) take \((1,0),(1,6),(1,7)\). In each case every target is alone in its residue class among the surviving frequencies (\(6,7,0\) are singleton classes at nine). Moreover \(-3+4k\not\equiv0\bmod K\). For each target separately choose a grid pair \(s_\ell,t_\ell\) making each difference factor of modulus at least \(\sqrt3\), possible since the indicated character images have odd order at least three. In the actual symbol, \(|c_{1,0}|=1/200,\ |c_{1,1}|=|c_{1,7}|=1/400,\ |c_{1,6}|=1/800\); at \(k=6\) the extra linear multiplier has absolute value 21. Hence \(|y_\ell|\ge3/400\). The full grid \(\{d_{uv}\}\) resolves residues since \(|\det(a,b_*)|=4\) is invertible modulo these odd \(K\).

Define the **exact** complex-valued functions
\[
 F_\ell(z)=\frac{1}{K^2\,\tau y_\ell}\sum_{u,v\bmod K}
          e(-\ell\cdot d_{uv})\,f_{s_\ell,t_\ell}(G_{uv}z).
\]
Finite Fourier orthogonality and (1) give
\[
                   \|F_\ell-e_\ell\|_{C^1}<10^{-62}.                \tag{2}
\]
They are a device for combining real constraints from genuine words. They are **not** substitutions of finite Fourier linear combinations for unitaries or generators. Let \(u_\ell=F_\ell/|F_\ell|\); there are no zeros. Use the first and second components respectively of
\[
 \mathcal B(z)=
 \begin{cases}
 (u_{(1,0)},\,u_{(1,1)}\overline{u_{(1,0)}}),&K\ge11,\\
 (u_{(1,0)},\,u_{(1,7)}\overline{u_{(1,6)}}),&K=9 .
 \end{cases}
\]
This torus-valued map is uniformly bi-Lipschitz. Indeed each unit quotient relative to its ideal character lies within \(10^{-57}\) of one in \(C^1\), using (2) and \(\|\nabla e_\ell\|<60\). Its single-valued principal argument gives a periodic lift error of \(C^1\) norm \(<10^{-55}\). The product map then lifts as \(z+\xi(z)\) with \(\operatorname{Lip}\xi<1/2\). For torus distances compare any pair of lifts differing by any lattice translate: periodicity gives the same lower co-Lipschitz inequality for each translate before taking the minimum. Thus its pointwise common level sets are actual singletons even when arbitrary endpoints approach each other. In particular, with an absolute constant uniform in the grid and dimension,
\[
     \operatorname{dist}(x,y)^2
            \le C\sum_{\ell\ {\rm selected}}|F_\ell(x)-F_\ell(y)|^2. \tag{3}
\]

## 4. Defect measures, exact diagonal mass, and general density rigidity

If the asserted gap fails, take a unit countersequence with mean loss going to zero; in the zero-residue adjoint case take the identity complement, and this complement suffices for all residues. Every genuine group power acts up to its appropriate phase with uniform \(o(1)\) displacement. Hence every conjugated \(C\) acts without phase with \(o(1)\) error, uniformly over the entire grid. Let \(\nu_N\) denote the positive physical coherent-frame Husimi probabilities of the states (incoming transposed physical probes as required). Fixed smooth tensor symbols can be replaced by their ordinary quantizations uniformly on a compact family in smooth topology, by the ordinary fixed-symbol comparison (or finite Fourier cutoff and uniform summable tails). With the uniform quantization of §2, unitarity and the norm defect yield in the adjoint case
\[
  \sup_{s,t,u,v}\int\left|e(f_{s,t}(G_{uv}x))-e(f_{s,t}(G_{uv}y))\right|^2
  \,d\nu_N(x,y)=o(1);
\]
the supremum here ranges over the actual grid. In fact the integrand is \(2-2\operatorname{Re} e(f_{s,t}(G_{uv}x)-f_{s,t}(G_{uv}y))\). In the fundamental case omit \(y\) and replace the second exponential by one (in the conjugate case complex conjugate the phases). Since every real phase is \(<3000\tau\) in magnitude, the small-arc lower bound for \(|e(u)-1|\) gives the same statements for their real differences \(f(x)-f(y)\), or \(f(x)\) alone. The normalization \(1/(\tau |y_\ell|)\) is a fixed-dimensional-parameter-independent finite bound because the coupling is literal and fixed. Triangle inequality in \(L^2(\nu_N)\) hence gives
\[
 \int |F_\ell(x)-F_\ell(y)|^2\,d\nu_N=o(1)
\]
for each member of the finite list, uniformly in the chosen grids. In the single-shore case this would give \(\int |F_{(1,0)}|^2\,d\nu_N=o(1)\), contradicted by (2). In the balanced pair, (3) gives \(\int\operatorname{dist}(x,y)^2\,d\nu_N=o(1)\). This direct separation replaces the continuous-group pairwise-Haar assertion of TRACE2043 §3, unavailable at a fixed alphabet.

Any pair limit is therefore entirely on the physical diagonal. Apply §2 of the two-grid density self-copy theorem (the mixed sublinear-chord lemma, independent of its final use of Chung's stationary classification): invariance under the actual \(D,E\) powers up to vanishing phase errors implies trace-norm invariance of the rank-one density under both pair groups. The coincidence atom of each limit is exactly the subsequential weight of \(E_0\), since all bounded nonzero and escaping sublinear Weyl labels are excluded. This would force the identity weight to tend to one, although the countersequence is identity-orthogonal. This proves §1. In particular no hypothetical \(K=41\) high-Weyl caustic survives this one adjacent branch in first balanced degree. There is no assumption of independence of the two physical endpoints.

For the density corollary let \(\rho\) be any positive trace-one on the one-body Hilbert space, and let \(\epsilon=\max_{j,m}\|V_j^m\rho V_j^{-m}-\rho\|_1\). Take \(w=\operatorname{vec}\sqrt\rho\) of HS norm one. The standard Powers--Størmer inequality \(\|\sqrt A-\sqrt B\|_2^2\le\|A-B\|_1\) for positive matrices bounds every squared displacement of \(w\) by \(\epsilon\). For completeness it follows by writing \(X=\sqrt A-\sqrt B\), testing \(A-B=X\sqrt A+\sqrt B X\) against \(\operatorname{sign}X\), using cyclicity and \(\operatorname{Tr}|X|(\sqrt A+\sqrt B)\ge\operatorname{Tr}X^2\): in each \(X\)-eigenvector the nonnegative expectations of \(\sqrt A,\sqrt B\) sum to at least the absolute value of their difference. Thus twice the mean projection defect is at most \(\epsilon\). The zero-residue gap gives \(1-|\langle w,E_0\rangle|^2\le\epsilon/(2c)\). Writing \(\gamma=\operatorname{Tr}\sqrt\rho/\sqrt N\in[0,1]\), one has \(\|\sqrt\rho-I/\sqrt N\|_2^2=2(1-\gamma)\le2(1-\gamma^2)\); factor the difference of the squares and use Schatten Cauchy. It follows that
\[
                 \|\rho-I/N\|_1\le 2\sqrt{\epsilon/c}.
\]
Partial trace removes arbitrary tensor spectators and all phases from a nearly projectively invariant full vector. If the single-body trace distance to \(I/N\) tends to zero, its spectral probability vector has total variation \(t=o(1)\) from uniform. An elementary maximal coupling of these vectors gives entropy deficit \(\log N-S(\rho)\le t\log N+H_2(t)\) (condition on the disagreement bit and then the available \(N\) possibilities). Consequently \(S(\rho)/\log N\to1\); no absolute entropy deficit tending to zero is inferred. A pure bipartite near-survivor must have Schmidt rank at least \((1-o(1))N\), by testing its reduced state on its support projection. No such maximally mixed conclusion is asserted from just \(D,E\).

## 5. Genuine two-date marked and closed consequences

Use the actual chronology of TRACE2046 §2 with independent high marks \(u_j\bmod K\) and a binary adjacent mark \(\epsilon_j\) at least at the **first** date of each two-date block, independently of other marks. The second may have no bit. Any prescribed low offsets and any separate unit-modulus bit weights and high Fourier characters are allowed. Removing the last unitary, a fixed first-bit branch gives the two projections for \(D,E\) (bit zero) or \(D,E'\) (bit one) in the common comparison frame. If squared branch losses are \(L_0,L_1\), Jensen after averaging bits gives block squared loss at least \((L_0+L_1)/2\); a second independent bit does not affect the branch norms. For each branch the first test has distance at most \(\sqrt{L_i}\) and the pulled-back second at most \(\sqrt{2L_i}\) by orthogonal loss telescoping. Thus the sum of the three necessary squared defects is at most \(3(L_0+L_1)\). The constant gap forces a constant block contraction on the appropriate invariant complement, for every character schedule. Disjoint blocks give \(C e^{-c' d}\) after \(d\) actual dates, constants depending on the literal map but independent of all permitted alphabets and offsets. These low-order bounds do not prove an all-order design at a specified fixed alphabet.

In particular for \(R_{1,1}\) and unbiased independent bits there is no charge: the actual mean conjugation channel on the traceless HS space contracts by \(C e^{-c'd}\). The invariant span is exact. Its diamond norm distance from the completely depolarizing channel is at most \(CN e^{-c'd}\): the HS operator norm is unchanged on tensoring with the identity superoperator, and for ancillary dimension \(N\) the output trace norm is at most \(N\) times its HS norm while the input HS norm is at most its trace norm. For arbitrary ancilla one may restrict the diamond test to \(N\) by Schmidt compression of pure input states for the difference of these channels, or rank-one input/output Schmidt isometries on the two sides. Thus the open-pulse first-moment channel randomizes arbitrary inputs, including a reference, at genuine logarithmic time (choosing the constant for any fixed desired inverse power). This is an ensemble of native physical marks, not the unmarked map.

For exact full modular closing \(a_d=y\) retain the original independent binary marks at **every** date, so the exact closure probability theorem of TRACE2046 §3, \(|N^2\Pr(a_d=y)-1|\le C N^2e^{-c_1d/\log(2N)}\), applies with no change. Its Fourier expansion uses just the high characters and unit bit weights already allowed. Once the relative closure error is at most \(1/2\), the balanced/complement and fundamental conditional errors in operator norm are \(O(N^2e^{-c'd})\); on the identity line the conditional balanced channel is exactly the identity. Multiplying by \(N\) gives the corresponding conditional diamond bound. At \(d=C_*(\log(2N))^2\) with sufficiently large fixed \(C_*\) the **conditional moment** errors are superpolynomial; the relative closure probability error itself is not asserted superpolynomial at this clock for every fixed \(C_*\). At exact zero closure the ordinary scalar gauge cancels in balanced degree. No claim follows for one designated path, arbitrary joint correlations of high marks, higher fixed tensor moments, or the literal spectral zero-twist statistic.

**Dependencies and verification boundary.** TRACE2043 §2 (true bounded-symbol commutator), TRACE1932 and TRACE2049 (fixed-symbol and incoming physical comparison), two-grid steering §§2–5, mixed sublinear-chord rigidity at explicit grid, TRACE2046 §§2–4 (genuine binary chronology and full closure). New: direct primitive embedding by the *true* Fourier-character probe functions at every specified odd \(K\ge9\), an all-frequency three-channel first-adjoint gap and its operational consequences. The finite controls below check the separating probe calculations, torus winding, and finite branching/ancilla inequalities only; neither the limiting microlocal step nor the BGS law is machine-certified by them.
