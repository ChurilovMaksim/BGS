# The whole signed sector outside every modular occupation lock: direct simultaneous deletion and sharp row-phase obstruction

**Model and scope.** Use actual length-\(m\) rooted state words \(x\) of the physical matrix in the generator eigenbasis, \(U(t)=D_tM,\ (D_t)_{vv}=\exp(iNt\lambda_v)\), including the bare \(t=0\) and fixed literal \(t=\tau=10^{-80}\). Put \(A_t(x)=\prod_j U(t)_{x_{j+1},x_j}\), \(\Psi_t(x,y)=A_t(x)\overline{A_t(y)}\), \(N=41^n\), \(m\asymp N\). For each \(q\mid m\), form the complete histogram \(C^x_{a,v}=\#\{j:j\bmod q=a,\ x_j=v\}\) and record the **set of all successful offsets**
\[
 L_q(x,y)=\{b\in\mathbb Z/q:C^x_{a,v}=C^y_{a+b,v}\ \text{for all }a,v\}.
\]
Write \(\mathcal L=(L_q)_{q\mid m}\). The following statements hold also when any subset of divisors, in particular only the proper nontrivial factorizations, is retained. The all-empty record is the actual signed complement of every such exact modular occupation lock, with no witness overcount. Including \(q=1\) makes that complement exactly *unequal global occupation*, since every other matching modular histogram implies global equality. If \(q=1\) is excluded the other record cells continue to be distinguished: this is not just that tautology. Staggered tests with unrecorded singleton gaps or a positive proportion of mismatches need not imply equal occupations and are **not** included.

**Simultaneous physical deletion, even after this signed postselection.** At each date prescribe any partition of state transitions into \(N\) permutation graphs, as in the full-propagator predictor theorem. Use one fixed name across dates per predictor, and let \(r_x\) be its complete vector of hit counts censored below the common threshold \(h\) there. With \(a_N=\max |M_{uv}|=\max |U(t)_{uv}|\le C N^{-\gamma}\), use \(h=\lceil(2+e)ma_N+\log(4N)\rceil\). For both physical shores one may use different deterministic dictionaries, with the same bound. The common path masks have
\[
 \sum_\ell\ \sum_{(u,v)\ne(0,0)}
 \left|\sum_{\mathcal L=\ell,\ r_x=u,\ r_y=v}\Psi_t(x,y)\right|
           \le e^{-c\sqrt N} .                                             \tag{1}
\]
Uniformly on a compact positive clock band and all common real \(t\), the entire joint \(\mathcal L\)-profile therefore changes by at most this much in signed total variation when both paths must have **no** frequent transition predictor. Every surviving path has innovation min-entropy at least \(\gamma\log N-O(1)\). In particular (1) is a direct estimate in the all-empty cell itself. One is not allowed simply to take an arbitrary subset of a small unconditioned signed sum to get (1).

*Exact register cost.* Say a path-pair mask has cost \(C\) if it is an integral, against complex measures of total absolute mass at most \(C\), of products of two shore factors \(\prod_j z_j(x_j)\overline{z'_j(y_j)}\) with all factors unimodular. Such costs add under sums and multiply under products. Every vector equality of integer linear functions of the individual state-at-date indicators costs at most one: Fourier-integrate the corresponding characters against Haar on the product torus. This covers any collection of simultaneous integer equalities in both paths and also equalities in the source alone. The extra phases change the individual steps only by diagonal unitaries, leaving the predictor theorem's bounds valid for both shores, even with unrelated phases there. Its estimate \(\sum_{u\ne0}|\mathrm{Tr}W_u|\le N\Delta,\ |\mathrm{Tr}W_0|\le N(1+\Delta)\), \(\Delta\le2e^{-ma_N}\), now implies an upper bound \(CN^2(\Delta+\Delta^2)\) for the absolute sum over all nonsilent joint predictor records for any such single product. For an integrated mask multiply by its cost, by the triangle inequality. Here \(a_N\ge1/\sqrt N\) by unitarity, so the error is stretched exponential before assigning the modular records.

At a fixed \(q\), abbreviate the source and target histogram arrays by \(F,G\). If the set of translating offsets is nonempty it is one coset of the stabilizer \(H=\operatorname{Stab}(F)\) in \(\mathbb Z/q\); otherwise it is the empty set. This holds for repeated and fully periodic arrays. For a subgroup \(H\) of order \(h\mid q\),
\[
 1_{\operatorname{Stab}(F)=H}
 =\sum_{H\subseteq H'\subseteq\mathbb Z/q}
     \mu(|H'|/h)\,1_{H'\subseteq\operatorname{Stab}(F)}.
\]
It is the elementary divisor Möbius inversion; the latter subgroup-invariance tests are source-only vector equalities. Thus specifying \(L_q=b+H\) costs at most \(2^{\omega(q/h)}\): multiply the exact stabilizer test by \(F=\operatorname{shift}_b G\). This notation fixes the sign convention in the definition of \(L_q\); changing a representative within its coset changes no event. There are \(q/h\) possible cosets. Subtract their disjoint indicators from one for the empty state. The sum of costs of **all** exact \(q\)-records is therefore bounded by
\[
 C_q=1+2\sum_{j\mid q}j\,2^{\omega(j)}\le 1+2q\,d(q)^2 ,
\]
where \(d(q)\) counts divisors. Consequently the sum of costs of the joint register is \(\le\prod_{q\mid m} C_q=\exp(m^{o(1)})\). For clarity \(d(m)=m^{o(1)}\) follows elementarily: for fixed \(\epsilon>0\) and primes \(p\ge2^{1/\epsilon}\), \(v+1\le 2^v\le p^{\epsilon v}\); absorb the finitely many smaller primes by their finite suprema of \((v+1)p^{-\epsilon v}\). Then \(d(m)\log(1+2m d(m)^2)=m^{o(1)}\). Multiplying costs, summing over disjoint exact records, and absorbing this logarithmic loss into \(ma_N\ge c\sqrt N\) proves (1). For a single global selector this construction reduces to the familiar difference of Dirac and Haar tests; for all offsets the stabilizer calculation avoids paying \(2^m\) for the rotations at \(q=m\).

The same proof in the ordinary raw position basis holds along *all odd* dimensions at literal \(\tau\), using the FM-021 cap \(a_N\le C/\sqrt N\). For the generator basis, the generic polynomial cap follows from TRACE1370–1371. No independence of word pairs or conversion of the true squared-source probability into a coherent probability has been made. The earlier entropy result for \(Z^{-1}|A_t(x)|^2\) by itself would not imply (1).

**Exact physical kick identity on the complement.** At every finite \(m,N\), for all real \(t,t'\),
\[
 \Psi_t(x,y)=e^{iN(t-t')\sum_v\lambda_v(d_v(x)-d_v(y))}\,\Psi_{t'}(x,y),
 \qquad d_v(x)=\#\{j:x_j=v\}.
\]
Thus every single pair in every nonempty modular lock has *exactly the same complex weight* for **all** couplings, not just comparable positive probability. If \(S_t(\emptyset;m)\) is the once-counted subtotal of the simultaneous all-empty record for any chosen nonempty menu of divisors, then
\[
 S_t(\emptyset;m)-S_{t'}(\emptyset;m)
     =|\mathrm{Tr}U(t)^m|^2-|\mathrm{Tr}U(t')^m|^2.                       \tag{2}
\]
After also requiring both predictor records silent, (2) holds up to (1). Its canonical summation at \(t=\tau,t'=0\) localizes **all** \(V_N(U_\tau)-V_N(M)\), with \(O_D(N^{-D})\) high-entropy deletion error, directly outside every tested lock. The bare scalar's limit is known to exceed \(8/3\) (bare native revival/control; also TRACE1973). Nothing here establishes a sign, nonzero value, or limit for the actual difference. In particular a quenched entropy statement or signed estimates inside the locks cannot determine it.

**Exact ambiguity with a fully evaluated signed center law.** To see how much knowledge is missing rather than merely restating (2), there is an exactly flat unitary comparison pair for which **all** sources, all locked pair amplitudes, and hence all once-counted locked subtotals agree termwise, while the unlocked sector can differ by the largest possible one-clock order. This can even be chosen in arbitrarily large odd square dimensions of the \(41\)-tower. Take \(d=n^2\), \(n\ge3\) odd, labels in \(G=(\mathbb Z/n)^2\), let \(\omega(a,b)=a_1b_2-a_2b_1\) and \(\chi_v(x)=e^{2\pi i\omega(v,x)/n}\). Put
\[
 H_{xy}=n^{-1}\chi_x(y),\quad D_v=\operatorname{diag}(\chi_v(x)),\qquad H_v=D_vH .
\]
Then \(H=H^*=H^{-1}\), all \(|(H_v)_{xy}|^2=1/d\), and every generator-coordinate row-phase-invariant lock is identical across the whole family. Character orthogonality gives \(H D_v H\psi(x)=\psi(x+v)\); this translation commutes with \(D_v\) since \(\omega(v,v)=0\). Hence for even \(m=2r\) one has \(\mathrm{Tr}H_v^m=d\,1_{rv=0}\), and for odd \(m\) one has \(\mathrm{Tr}H_v^m=n\,1_{mv=0}\). For the latter, multiply the translated diagonal step by the remaining \(D_vH\) and sum its diagonal \(n^{-1}\chi_{mv}(x)\).

Write \(Q(x,y)=\sum_j(x_j-y_j)\in G\); every nonempty \(L_q\) implies \(Q=0\), but the zero center also contains some unequal-occupation pairs. Let \(B_m(Q)\) denote the complete signed subtotal in center \(Q\) for \(H=H_0\). Varying \(v\) gives the finite Fourier transform \(\sum_Q\chi_v(Q)B_m(Q)=|\mathrm{Tr}H_v^m|^2\). Thus at even clocks,
\[
 B_{2r}(Q)=d\,|G[r]|\,1_{Q\in G[r]^\perp},\qquad G[r]=\{v:rv=0\};
\]
at odd clocks \(B_m(Q)=|G[m]|\,1_{Q\in G[m]^\perp}\). Perpendicularity uses \(\chi\). In the \(H_v\) model the same subtotal is exactly \(\chi_v(Q)B_m(Q)\). In particular if \((r,n)=1\), every even-clock center has exactly \(d\) at \(v=0\) and \(d\,\chi_v(Q)\) after twisting. Over \(Q\ne0\) the signed sums are \(d(d-1)\) and \(-d\) for any nonzero \(v\), a difference of exactly \(d^2\) in a sector containing **no** locked pairs at all. All \(Q=0\) terms, individually, have equal amplitudes across these two models. These formulas are finite identities for actual complex words, not diagonal approximations. The center indicator itself is another cost-one Fourier selector; summing its \(d\) possible values in (1) costs only a polynomial. Consequently the complete canonical effect remains in the high-entropy, both-silent part on the two shores.

For any fixed primitive \(v\) of order \(n\), the canonical sum of the **difference** between the models, using the original \(w(s)=16(1-4|s-3/2|)_+^2\) and denominator \(d^2\), is
\[
 V_d(H)-V_d(H_v)=\tfrac43(d-\sqrt d)+O(1).
\]
Indeed all even \(m\) contribute \(w(m/d)\) in the first model and only multiples of \(2n\) do in the second. Their mesh sums differ by \((d/2-d/(2n))\int w+O(1)\) by bounded variation, with \(\int w=8/3\). All odd clocks together contribute \(O(1)\). This can be much larger than the native target. It is not a disproof of that target: \(H_v\) is not the fixed nonlinear kick. The obstruction is precise: even full positive source laws, *all* complex locked pair weights and removal of every frequently predicted transition cannot identify the genuinely unlocked interference. It is not an impossibility theorem for methods that use the actual generator eigenvalues and phase geometry on unequal occupations.

**Historical boundary.** Global occupation Fourier projection, row-phase invariance and the existence of uncontrolled cross-occupation phases are established project mechanisms (TRACE447, the 21 October *Exact occupation resummation and the remaining cross-sector phases*, and TRACE1391–1393); no novelty is claimed for them. The dictionary estimate is inherited from the all-predictor propagator theorem. The new conclusions concern total variation over the *full simultaneous all-divisors offset-set record* with highly unpredictable surviving paths, the kick-sensitive difference restricted there, and an exact all-clock Fourier-center law and canonical separation for two comparators with identical locked data. This does not evaluate the true unmarked \(J_2\), nor change any W6 corrected orbit weight.
