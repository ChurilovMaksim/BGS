# Finite-N small-log Husimi word entropy for the literal perturbed cat

**Claim:** `BGS-TRACE-1109`.

This is a finite-N extraction from the primary proof of S. Nonnenmacher, [Entropy of chaotic eigenstates](https://arxiv.org/abs/1004.4964), with [author's CRM PDF, §§3.8–3.9 and 5.2–5.5](https://www.imo.universite-paris-saclay.fr/~stephane.nonnenmacher/publis/Nonnen2010%28CRM%29.pdf). In particular Proposition 5.3 (long Egorov), Proposition 5.4 (torus dispersive estimate), and the finite EUP in §5.5 are used. The result is **not** inferred from the limiting KS entropy theorem.

Keep the actual checkerboard \(S\equiv I\bmod2\), zero-characteristic metaplectic, smooth literal kicked symbol, odd \(N=41^n\), and exact native eigenvector \(\psi_N\). This is precisely §5.2 example (3): compose the checkerboard torus automorphism's metaplectic with the Weyl Hamiltonian exponential at one fixed short time (normalize \(p=-\tau g/(2\pi)\); use the actual Egorov orientation). Let \(\mu_N^\psi\) be the actual positive torus Husimi measure. Let \(f_1,\dots,f_K\) be a fixed nonnegative smooth family with \(\sum_i f_i^2=1\), each support sufficiently small for §5.3–5.4's local chart (can also be below expansivity). Any fixed finite family of such partitions, including fixed finitely many translations of one sufficiently fine smoothed periodic grid, is allowed. Set \(\pi_i=f_i^2\). The soft forward word probabilities are
\[
  p_{N,q}(i_0,\dots,i_{q-1})
       =\int \prod_{l=0}^{q-1}\pi_{i_l}(F^l x)\,d\mu_N^\psi(x).
\]
There are \(b,c>0,N_0\) such that uniformly for all these partitions and all actual eigenstates,
\[
                     H(p_{N,q})\ge b q
           \qquad(1\le q\le c\log N,\ N\ge N_0).             \tag{1}
\]
Here \(c,N_0\) may depend on the prescribed finite smooth family, including boundary scale; \(b\) can be taken from fixed native hyperbolicity constants independently of that smoothing. No claim for a family whose smoothness changes with N, for conditional entropy given arbitrary long histories, or beyond this short logarithmic corridor.

## 1. Genuine finite Ehrenfest entropy input

Use the selfadjoint quantum partition \(\Pi_i=\operatorname{Op}_N(f_i)+O(N^{-1})\) of §5.3 with small supports and \(\sum_i\Pi_i^2=I+O(N^{-\infty})\). For exact probability bookkeeping let \(G=\sum_i\Pi_i^2\), \(P_i=\Pi_i G^{-1/2}\). Then \(P_i-\Pi_i=O(N^{-\infty})\) in op norm, \(\sum_iP_i^*P_i=I\), \(\|P_i\|\le1\). This correction need not be selfadjoint: use the **original** \(\Pi_i\) to apply dispersive estimates; replacing a product of \(O(\log N)\) original factors by corrected forward or backward factors costs \(O(N^{-L})\) for any prescribed fixed L uniformly in the word, since the original norms are \(\le1+O(N^{-\infty})\).

Write \(P_i(t)=U_N^{-t}P_iU_N^t\) and define the forward and backward quantum word laws
\[
  p^\pm_q(\alpha)=
   \big\|P_{\alpha_{q-1}}(\pm(q-1))\cdots
           P_{\alpha_1}(\pm1)P_{\alpha_0}(0)\psi_N\big\|^2 .
\]
They are exact probabilities, consistent under summing the last index. Let \(n_E=\lfloor 2T_{\varepsilon,\hbar}\rfloor\) of the source, with \(2T_{\varepsilon,\hbar}=(1-\varepsilon)\log(1/\hbar)/\lambda_{\max}\), \(\hbar=(2\pi N)^{-1}\), and a fixed sufficiently small \(\varepsilon>0\). Use EUP for the two exact Kraus word partitions, one at times \(0,\ldots,n_E-1\) and the other starting at \(-1\) and stepping backward to \(-n_E\). Because \(\psi_N\) is an exact eigenstate, shifting the whole backwards sequence by one does not change its probabilities \(p^-_{n_E}\). After adjointing the backward word in the EUP overlap, the corresponding original product is a single chronological \(2n_E\)-letter operator up to a common time translation, just as in (3.31). Proposition 5.4 in torus dimension 2 bounds its norm by \(C N^{1/2} J_*^{-n_E}\), \(J_*>1\) a uniform lower bound for each coarse unstable factor. The correction errors are negligible relative to this target. The **unweighted** exact finite-dimensional EUP (Prop. 3.10, or §5.5's weighted EUP with unit weights) therefore gives
\[
 H(p^+_{n_E})+H(p^-_{n_E})
       \ge 2n_E\log J_*-\log N-O(1)\ge c_E n_E.              \tag{2}
\]
For actual F, one may take \(J_*>4\), \(\lambda_{\max}\le\log8\) by the near-cat cone/derivative estimates, also in the fixed smooth metric. Thus choose, for example, \(\varepsilon=.1\), and \(2\log4-(\log8)/(1-\varepsilon)>0\) allows a fixed \(c_E>0\) for all large N. This is the actual finite estimate before passing to any semiclassical measure. Partitions are chosen sufficiently fine for operative dispersive charts, not merely by their entropy interpretation.

## 2. Extend the finite-word approximate subadditivity to \(q\le c\log N\)

By Prop. 5.3 and torus Weyl calculus on \(S_\nu\), for some fixed \(\gamma>0\),
\[
 \big\|[P_i(s),P_j(t)]\big\|\le C N^{-\gamma}
      \qquad(|s-t|\le n_E-1).                              \tag{3}
\]
To see this using only the source's \(|s|\le T_{\varepsilon,\hbar}\) Egorov window, shift the common reference time to an integer midpoint of s,t; both magnitudes are then \(\le T_{\varepsilon,\hbar}\) because the integer difference is at most \(\lfloor 2T_{\varepsilon,\hbar}\rfloor-1\). Each operator is a Weyl \(S^0_\nu\) symbol with uniform seminorms, modulo the stated arbitrarily small remainder; their commutator is \(O(\hbar^{1-2\nu})\), \(\nu<1/2\) fixed. The correction \(P_i-\Pi_i\) changes none of these bounds after unitary conjugation.

For a prescribed q-letter block after n earlier times, \(n+q\le n_E\), write its effect as \(Q_\beta=B_\beta^*B_\beta\), a product of \(2q\) one-letter contractions at those dates. Its commutator with any earlier \(P_i(t)\) is \(O(q N^{-\gamma})\) by a simple product telescoping of (3). For the completely positive unital map \(\mathscr L_t(X)=\sum_iP_i(t)^*X P_i(t)\), therefore \(\|\mathscr L_t(Q_\beta)-Q_\beta\|\le C q N^{-\gamma}\). Summing over the n earlier outcomes is exactly nested composition of these maps, and they are operator-norm contractions. Telescoping
\(\mathscr L_{t_0}\cdots\mathscr L_{t_{n-1}}(Q_\beta)-Q_\beta\)
with Q fixed in each difference thus costs \(C n q N^{-\gamma}\) per late q-cylinder. This is the essential sequential grouping in §3.9/Lemma 3.14; summing crude errors over all earlier **words** would incorrectly cost \(K^n\). The corresponding unconditioned late-block law without earlier measurements has exactly the same probabilities as the first q-word law by the eigenstate property and a common time shift. This works identically for the reversed chronological sign.

Hence the total variation between a q-block marginal of an \(n_E\)-word and its initial q law is at most \(C K^q n_E q N^{-\gamma}\). For \(q\le c\log N\) with \(c\log K<\gamma/4\) this decreases by a fixed power of N; the elementary finite-alphabet entropy continuity bound \(h_2(t)+t\log(K^q)\) proves a uniform \(o(1)\) entropy error. For \(n_E=mq+r,\ 0\le r<q\), ordinary **classical** subadditivity of the exact quantum word probability on disjoint blocks gives
\[
   H(p^\pm_{n_E})\le m H(p^\pm_q)+r\log K+m\,o(1).
\]
Choose c additionally small so \(2q\log K<c_E n_E/4\) eventually. By (2), and \(m\le n_E/q\), this yields \(H(p^+_q)+H(p^-_q)\ge c'_E q\) uniformly in the short corridor. This is a finite-N block result; the fixed-block semiclassical limit used at the end of the source's theorem has not been used.

## 3. Short-window quantum word versus Husimi word

For \(q\le c\log N\) with c reduced if needed, each one-letter \(P_i(t)=\operatorname{Op}_N(f_i\circ F^t)+O(N^{-1}e^{C|t|})\) by fixed-symbol logarithmic Egorov (or by its elementary finite Weyl propagation proof with fixed derivative bounds). The \(C^s\) seminorms of all partial products of the principal letters, and of the squared full product, are bounded by \(C_s(q+1)^{D_s}e^{C_s q}\): differentiate at most s factors, use chain rule through \(|t|\le q\), and use that all undifferentiated factors are bounded by one. The torus Weyl product estimate on Fourier series uses \(|e^{i\pi \sigma(v,w)/N}-1|\le C|v||w|/N\); finite Fourier moments are bounded by the fixed \(C^s\) norms. A product telescoping using exact contraction of the P's (and these bounds for approximate products) thus proves a uniform \(O(N^{-1}(q+1)^D e^{C q})\) operator error for the word and then its effect, compared to the Weyl operator of the product and product square respectively.

For the actual periodized Gaussian coherent states, the AW/Weyl observable error is at most \(C N^{-1/2}\sum_v(1+|v|)|\widehat a(v)|\) on a symbol a (normalized shift/modulation of each Gaussian gives the Fourier multiplier error \(O(\min(1,|v|/\sqrt N))\); sum in operator norm). This sufficient bound is also recorded in the native positive two-hop joining work. It gives the same preceding error with \(N^{-1/2}\) in place of \(N^{-1}\). Therefore each forward word weight differs from \(p_{N,q}(\alpha)\) by \(O(N^{-1/2}(q+1)^D e^{C q})\). For the backwards word, a common shift sends its signed times to \(q-1,\dots,0\) without changing probabilities on \(\psi_N\). The word order remains reversed at operator level, but the Weyl leading symbol is the product over exactly those times; this is the same Husimi forward word with the labels reversed. Total variation in either comparison is bounded by \(K^q\) times the per-word error, \(o(1)\) by a power when c is small enough, and entropy error is \(o(1)\). Combining the forward/backwards lower sum from §2 proves (1), reducing b if needed since q≥1.

## Optional hard-grid consequence

The soft theorem is sufficient for the proposed finite future-word application. One can also choose a hard grid from a fixed finite collection per eigenstate and get the same positive finite-N word entropy rate. Choose many distinct shifts of a fixed fine square grid with pairwise disjoint vertical transition strips among the shifts and likewise for horizontal strips. Smooth each grid to a square partition as above, equal to its hard label off the corresponding strips. Their slightly enlarged smooth indicator majorants have sum bounded by a fixed constant (at most one vertical and one horizontal strip hit per point). A state therefore has one translated grid with enlarged boundary mass \(O(1/\#\mathrm{shifts})\). Fixed-symbol small-log Egorov and AW/Weyl comparison make this bound valid at each forward date through the corridor, with a uniform vanishing error, since the state is an exact eigenstate. Couple the soft word and hard word by the same sampled Husimi point; only a boundary hit can change its letter. The one-letter conditional entropy given the hard letter is at most \(h_2(p)+p\log(K-1)\) at error probability p. Sum over q to bound the soft-minus-hard entropy by q times that small quantity. Taking the fixed collection large enough relative to the hyperbolic lower rate b yields a hard word lower bound \(bq/2\) for this state-selected grid, uniformly through a reduced corridor. This does not claim uniform hard-boundary behavior for an arbitrary prescribed grid.


## Reverse-chain conditional consequence within the short corridor

The same short-symbol estimates imply approximate shift stationarity of Husimi soft words: for every length \(l\) and starting date \(t\ge0\), \(l+t\le c'\log N\), the TV distance between the \(l\)-word starting at \(t\) and the \(l\)-word starting at zero is \(O(N^{-\eta})\), after reducing \(c'\) and for some \(\eta>0\). Indeed their classical word symbols are \(a_\alpha\circ F^t\) and \(a_\alpha\), with fixed-order derivative costs \(O((1+l+t)^D e^{C(l+t)})\). Convert the two Husimi expectations to ordinary Weyl expectations, and compare the operators by small-log Egorov using these derivative bounds. The state expectation of the conjugated Weyl operator is exactly unchanged. Multiply the per-word error by \(K^l\) and choose \(c'\) small. The bound also controls any marginal of such a word.

Let \(J=\lfloor c'\log N\rfloor\) and fix a past length \(L\ge1\). Let \(G\ge L\), \(R\ge1\), and \(G+R\le\beta J\) for any sufficiently small fixed \(\beta>0\). Sample the soft letters \(X_0,\dots,X_{J-1}\) according to the J-word law in (1). Then
\[
  H(X_0^{L-1}\mid X_G^{G+R-1})
       \ge L\left(b-\frac{G+R+L}{J}\log K\right)-o(1)
       \ge \tfrac12 bL
\]
for sufficiently large N and \(\beta< b/(4\log K)\). In fact put \(a=\lfloor(J-G-R)/L\rfloor\). The reverse block entropy chain rules write the total entropy as the entropy of the terminal \(J-aL\le G+R+L\) letters plus the sum of the \(a\) prefix-block conditional entropies given their entire remaining future. Conditioning each prefix block at \(jL\) only on its translated future \(jL+G,\ldots,jL+G+R-1\) increases those conditional entropies. These translated joint subwords differ in TV from the target joint subword by the shift estimate just proved; entropy continuity, applied to the joint and then to the future, incurs \(o(1)\) per block even when \(R\asymp J\). Thus
\(bJ\le(G+R+L)\log K+a\,\big(H(X_0^{L-1}|X_G^{G+R-1})+o(1)\big)\).
Use \(a\le J/L\) and the positivity of the numerator for the displayed lower bound. No exact classical invariance of the finite-N Husimi law is assumed.

If a fixed hard past word of length L is desired while the future word remains soft, use the state-selected good shifted grid from the previous section. The soft-past conditional entropy exceeds the hard-past conditional entropy by at most the ordinary one-direction conditional entropy of the soft past given the hard past, bounded by \(L[h_2(p)+p\log(K-1)]\). Choose the finite shift family so this is \(<bL/4\). This avoids a boundary union bound over the entire growing future word.
