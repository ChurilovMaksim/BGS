# Detecting true vacuum with a single physical delay probe or time-Krylov noncollapse

**Registry:** BGS-TRACE-1601.


**Status.** Exact equivalent tests for the large-gap (V) input in the **unmodified** finite-circle residual selection theorem. They are weaker than requiring the full time-Krylov Gram approach its identity or rank-one phase transport be nearly a common rotation. Native finite one-step and short-clock applications are in §§3–4. The necessary sub-Heisenberg noncollapse / microscopic port-weight uniform integrability on the infinite literal tower has not been proved. A random physical *probe* in these tests never replaces the closed spectrum by that of a random matrix. No priority claim is made for elementary Clark identities or the frame proof.

## 1. Physical single-port phase delay

Let \(U_N\) be any finite unitary. Let \(X_N=\{N\theta_a/(2\pi)\}_a\) be its unfolded eigenphases, taken cyclically, and write
\[
 H_N(L)=N^{-1}\sum_a(g_a-L)_+
   =\Pr_s\{\operatorname{dist}(s,X_N)>L/2\},\qquad
 (V):\quad\lim_{L\to\infty}\limsup_N H_N(L)=0,
\]
where \(s\) is uniform on the unfolded circle; use strict inequalities up to the null endpoints. For a normalized probe \(v\) with spectral weights \(w_a\) and angle \(\vartheta=2\pi s/N\), put off its atomic support
\[
 y_v(\vartheta)=\sum_a w_a\cot((\vartheta-\theta_a)/2),\qquad
 J_v(\vartheta)=\frac{\sum_a w_a\csc^2((\vartheta-\theta_a)/2)}{1+y_v(\vartheta)^2}.
\]
Repeated angles may be grouped; zero residues may be removed. The finite scalar inner return of the port, \(B_v(z)=1-\langle v,(I-zU_N^*)^{-1}v\rangle^{-1}\), has boundary phase derivative \(J_v\). Indeed its positive-real transform \((1+B_v)/(1-B_v)\) equals \(\sum w_a(1+ze^{-i\theta_a})/(1-ze^{-i\theta_a})\) and its boundary value is \(i y_v\), giving the displayed derivative directly. Its boundary value is Haar distributed for Haar \(\vartheta\): all positive Fourier moments vanish because \(B_v\) is analytic with \(B_v(0)=0\), and negative ones vanish by conjugation. Thus \(y_v\) is *exactly* a standard Cauchy variable, for **every** fixed probe and dimension. On each gap of the active poles, \(B_v\) completes one full turn because \(y_v\) decreases from \(+\infty\) to \(-\infty\). Write
\[
 (J):\quad \lim_{\epsilon\downarrow0}\limsup_N \Pr_{s,v}\{J_v(2\pi s/N)/N\le\epsilon\}=0.
\]

(i) \((J)\Rightarrow(V)\) for **any** sequence/distribution of probes. On \(\{\operatorname{dist}(s,X_N)>L/2\}\), the active-pole spacing is greater than \(L\); there are at most \(N/L\) such active gaps, including the case of only one active pole. Each such whole gap carries one unit of \(J_v\,d\vartheta/(2\pi)\). Hence
\[
 H_N(L)\le\Pr_{s,v}(J_v/N\le\epsilon)+1/(L\epsilon).
\]

(ii) Suppose \(v\) is a Haar-distributed probe, sampled by normalizing independent complex Gaussian position coordinates, independent of \(s\); this needs no eigenbasis information. Then \((J)\Longleftrightarrow(V)\). The same equivalence holds for the formal unit-weight spectral probe \(w_a=1/N\). For proof, at a nearest **closed** labelled pole within unfolded distance \(R\), \(\csc^2((\vartheta-\theta_a)/2)\ge N^2/(\pi^2R^2)\). Conditional on this pole chosen using \(s\) only, Haar invariance gives \(\Pr(Nw_a<\eta)\le\eta\), since \(w_a\sim\mathrm{Beta}(1,N-1)\) (this follows by the exponential-coordinate representation); for deterministic equal residues the lower bound is automatic for \(\eta<1\). Using the exact Cauchy tail conditionally on the probe shows
\[
 \Pr_{s,v}\{J_v/N<\eta/[\pi^2R^2(1+t^2)]\}
       \le H_N(2R)+\eta+2/(\pi t).                               \tag{1}
\]
Choose \(R,t\) large and \(\eta\) small in this order; the strict vs weak threshold is eliminated by halving the resulting lower bound. This proves necessity. Compatible variant: it suffices to have a uniform small-ball bound at the randomly nearest closed pole; uniform pointwise flatness of each physical eigenvector is not necessary.

(iii) Under rank-one phase twisting at the same port, its active eigenangles solve \(B_v(e^{i\vartheta})=e^{\pm i u}\), and their port weights are \(p_a(u)=1/J_v(\vartheta_a(u))\), with inactive weights zero. The sign of \(u\) depends only on the chosen conjugation/Fourier convention and does not change its Haar law. This follows by the elementary rank-one determinant lemma or by differentiating the displayed cotangent equation; an eigenvalue coinciding with an inactive pole changes only a null finite set of twists. Boundary coarea gives the exact normalized identity
\[
\boxed{\Pr_s\{J_v/N<1/K\}
     =\int_0^{2\pi}\sum_a p_a(u)\mathbf1_{\{Np_a(u)>K\}}\,\frac{du}{2\pi}.}       \tag{2}
\]
Indeed on each branch \(|du|=J_v\, d\vartheta\). Thus uniform integrability of the single-port scaled eigenvector weights \(Np_a(u)\), with an **unweighted** uniform twist and uniform label before multiplying by their weights, suffices for (V). It is also necessary after averaging the Haar probe. A uniform \(1+\delta\) moment would suffice, but is not necessary. There is no requirement that \(Np_a\to1\), which would contradict fluctuations at unit-density Sine. For fixed e.g. native position ports \(e_0,e_1\), exact cyclicity is supplied by TRACE-1115; sufficiency of (2) in fact tolerates inactive angles as above. Only the measurement coordinates/phase twist are auxiliary; (V) concerns the original closed eigenphases.

## 2. Rank noncollapse of unmarked time-Krylov, with no phase extraction

Let \(q_h=N^{-1}\operatorname{Tr}U_N^h\), \(G_{N,d}=(q_{k-l})_{0\le k,l<d}\). This is the actual Hilbert–Schmidt time-Krylov Gram of \(I,U_N,\ldots,U_N^{d-1}\), positive of trace \(d\). Then \((V)\) is equivalent to
\[
  \boxed{\;\text{for every } d_N=o(N),\quad
  \lim_{\epsilon\downarrow0}\limsup_N d_N^{-1}\#\{\lambda(G_{N,d_N})\le\epsilon\}=0.\;}       \tag{3}
\]
Let \(f_d(s)=d^{-1/2}(e^{2\pi i k s/N})_{0\le k<d}\), and \(G(\nu)=d\int f_df_d^*\,d\nu\) for measure in unfolded units; normalized Lebesgue \(ds/N\) gives \(I\). For fixed \(R\), push the Lebesgue measure on \(C=\{\operatorname{dist}(s,X_N)\le R\}\) to a nearest closed point. Each point receives mass \(\le2R/N\) (tie choice irrelevant); hence the pushforward \(\sigma\) is dominated by \(2R\mu_N\). Write \(A=G(\mathbf1_C ds/N)\), \(S=G(\sigma)\), so \(0\le A\le I,\ \operatorname{tr}(I-A)/d=H_N(2R),\ S\le2R G_{N,d}\). Rank-one projector transport and \(\|f'_d\|\le2\pi d/N\) give \(\|S-A\|_1/d\le4\pi dR/N\). For the spectral projection \(E=\mathbf1_{[0,1/(4R)]}(G_{N,d})\),
\[
 \tfrac12\operatorname{rank}E\le\operatorname{Tr}(I-A)+\|A-S\|_1.
\]
This proves (V) ⇒ (3) after first sending \(N\to\infty\), then \(R\to\infty\). The argument is one-sided; it does not demand upper control of Gram eigenvalues.

Conversely if (V) fails, there are \(R_j\to\infty\), increasing \(N_j\gg R_j\), and \(|C_j^c|/N_j\ge\alpha>0\). Put \(d_j=\lfloor N_j/\sqrt{R_j}\rfloor\), extending arbitrarily e.g. by 1 away from this subsequence. The coherent diagonal \(f_d(s)^*G(\mu_N)f_d(s)\) is the degree-d Fejér convolution of \(\mu_N\); its integral over the bad set \(C_j^c\) is at most \(C N/(dR_j)\). In fact every source point is at least \(R_j\) from this set; the normalized integral tail of \(d^{-1}|\sum_{k<d}e^{2\pi iku/N}|^2\) outside that radius has just this bound by \(|\sin(\pi u/N)|\ge2|u|/N\) up to half-circle distance. For \(E=\mathbf1_{[0,\epsilon]}(G)\), \(I-E\le G/\epsilon\) and \(d\int f_df_d^*ds/N=I\). Thus \(\operatorname{rank}E/d\ge\alpha-C N/(\epsilon dR_j)\). For each fixed \(\epsilon>0\) this tends to at least \(\alpha\) along the constructed subsequence, contradicting (3).

A sufficient (not required) numerical/deterministic surrogate for (3) is \(\inf_N d_N^{-1}\log\det G_{N,d_N}>-\infty\) for each \(d_N=o(N)\): use \(\sum\log^+\lambda\le\operatorname{Tr}G=d\) and Markov on \(\log^-\lambda\). More directly, a **position-basis physical probe**, without diagonalization, can realize the whole normalized spectral test: take a complex Haar (or independent Steinhaus equal-amplitude) vector \(v_N\) and \(G^v_{kl}=\langle v_N,U_N^{k-l}v_N\rangle\). Uniformly over every power \(h\), \(\mathbb E|\langle v_N,U_N^hv_N\rangle-q_h|^2\le1/N\). For a Haar vector this is the elementary complex spherical second moment; for Steinhaus expand the expectation and keep the offdiagonal squared entries of \(U^h\), whose sum is at most \(N\). Thus \(\mathbb E\|G^v-G\|_1/d\le\sqrt{d/N}\) by HS–nuclear Cauchy–Schwarz. This transfers normalized eigenvalue counts at any two separated thresholds in probability by the Hermitian trace-norm perturbation inequality. It is an actual closed-map Krylov test, requiring neither phase-unwrapping, an artificial noise model nor control of all \(d\) individual traces in supremum norm. The samples only measure the unchanged \(U\).

## 3. Native checked regimes and the long-clock bottleneck

At the literal native map TRACE-651 gives \(\max_{0<|h|\le c\log N}|q_h|\le C N^{-\eta}\), hence the *entire* Gram spectrum is \(1+O(dN^{-\eta})\) for \(d\le c\log N\). At \(N=41^{33}\) the independent J100 true matching in `native_n33_cartan_transport_upper_palm_tails.md` and the bound \(G(\mu_{\rm bare})\ge(40/41)I\) for \(d\le T=5N/41\) give the much longer one-level test
\[
 \frac1d\#\{\lambda(G_{N,d})\le40/41-\delta\}
     \le\frac{4\pi\,(.24914)}{\delta}\frac dN,\qquad d\le T.
\]
Indeed bare contains eight copies of every full Cartan root and their frame Gram equals \((8T/N)I\); use the normalized rank-one projector transport already proved. Thus a positive lower Gram separates most temporal directions even at small positive **linear** horizons at this one dimension; no transfer to the asymptotic fixed-coupling tower follows. TRACE-1064's exact one-step 41-adic character spreading expressly rules out treating the usual lower oldform unitary as an approximate diagonal block. Weighted monitored rank pressure in TRACE-1573 integrates the variable kick matrix elements over a coupling corridor, and neither its weights nor the averaging can be removed at the pin merely by cyclicity. These genuine inputs do not supply asymptotic (2) or (3).

## 4. A growing, actually reachable physical aperture without altering (V)

For two finite spectra with a coupling of their cyclic labelled unfolded positions, let \(B_N(t)\) be the matched fraction with displacement \(>t\). For \(L>S>0\),
\[
 H_X(2L)\le H_Y(2S)+2S B_N(L-S).                                 \tag{4}
\]
Indeed except for the \(H_Y\) event there is a \(Y\)-label within \(S\) of the origin; if \(X\) is all farther than \(L\) from it, each such label has matched displacement \(>L-S\). The union of radius-\(S\) neighborhoods of all bad labels occupies at most \(2S\) times their fraction. The symmetric argument proves that tightness of the matched **displacement in label law** (in particular bounded mean unfolded displacement) transfers (V) in either direction. No small Wasserstein distance or second moment needed.

The native ordinary-midpoint Jacobi generator has the eight quadratic weak rails of TRACE-1060. Around any fixed selection take disjoint single coordinate intervals of radius \(R_N\) in mesh units. Delete **only the two boundary bonds** per interval from the kick generator, leaving its complete interior Jacobi matrix intact. The bound on a boundary hopping amplitude is \(C(R_N+1)^2/N^2\), using the explicit quadratic zero; the unnormalized nuclear cost \(\|A_N-A_N^\partial\|_1\) has the same order, rather than the cubic-radius cost for isolating *all* sites separately. Duhamel and the principal-log angular transport then yield
\[
 W_{1,\rm unfolded}\left(U_N, e^{iN\tau A_N^\partial}M_N\right)
       \le C|\tau|(R_N+1)^2/N .                                   \tag{5}
\]
Thus the entire true-infinity problem (V) transfers equivalently to the exact boundary-cut map at \(R_N=O(\sqrt N)\), where a rank proportional to \(\sqrt N\) can participate physically. At \(R_N=o(\sqrt N)\), the mean displacement is \(o(1)\), so fixed-scale neighbor deficits and all bounded local Laplace tests are also unchanged asymptotically (for interval emptiness use the union bound of crossing matched endpoints, at most twice the mean displacement; for smooth tests integrate the translated Lipschitz difference with compact enlarged support). This does **not** make the aperture absorbing: if \(P\) is the interval projection and \(U^\partial=K^\partial M\), then \(P U^\partial P=K^\partial_P(PMP)\), hence its singular values equal the exactly computable truncated quadratic-Fourier operator's, but all paths leaving and returning to \(P\) still contribute. Discarding the complementary resolvent or summing independent path probabilities would change the question.
