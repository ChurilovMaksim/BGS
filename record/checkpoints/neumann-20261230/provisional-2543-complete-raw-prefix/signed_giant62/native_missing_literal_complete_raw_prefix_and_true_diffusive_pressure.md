# Closing the missing literal unheated prefix and complete raw tent; source-to-heat pressure on all gaps

For the unmodified untwisted Floquet matrix \(U=e^{isA}M\), \(N=41^n,\ s=N10^{-80},\ T=5N/41\), put \(K=(N-1)/4\), \(p=N^{-1}\sum_{m=1}^K|\operatorname{Tr}U^m|^2/m\), and \(V=\sum_{m\ge1}w(m/N)|\operatorname{Tr}U^m/N|^2,\ w(t)=(4-16|t-3/2|)_+^2\). These count ALL clocks of their respective tests. For EVERY \(25\le n\le29\),
\[
13.338930599089 < p < 13.338930599093,\qquad
21.74014104481369 < V < 21.74014104481374.                         \tag{1}
\]
In particular the literal gap \(26,27,28,29\) excluded by the explicit scope of the TRACE1848 harmonic appendix is filled. Combined with the registered results there, \(12.2<p<14.14\) now holds throughout \(1\le n\le32\). Finite early dimensions are not an asymptotic counterexample to the conjectured unheated \(V\to8/3\).

Write \(G_U(d)\) for ALL unordered distinct labels within \(d/N\) radians. Throughout all 32 levels \(G_U(.02)>1.6N,\ G_U(.1)>3N\). Start the true unrestricted, det-preserving broad Planck commutator Brownian \(V_t\) of d1755369 at this very \(U\), without repinning, cutoff or intermediate measurements. If time is uniform on \([0,1/N]\), then \({\bf E}G_{V_t}(.02)<N/3\); if time is uniform on \([0,200/N]\), then \({\bf E}G_{V_t}(.1)<.036N\). These bounds concern the entire pair counts at a random time or at *some* deterministic time in its range, not necessarily at the upper endpoint. No heat-to-unheated transfer is inferred.

## 1. Two dynamical conjugations, one fixed seam; the actual small input

We use the level-uniform analytic proof of TRACE980 §3 and the one-seam multicut proof in TRACE997, not their previously scoped final numerical conclusions. Take \(J=10^{18}\) for each \(25\le n\le29\). In this range \(4\cdot41^{\lfloor n/2\rfloor}J<T,\ \log T<121\), the small-skew assumption \(150s<10^{-20}\) holds, and the argument of TRACE980 §§1,3 applies. In particular every raw mark is primitive mod 41, the raw Wiener norm is \(<1.151\), every bare mode projection of \(A\) has normalized squared HS norm \(\le\sigma/T,\ \sigma=66037/160000\). In the primitive/inverse-pair orbit proof the progressive collision depth uses floor(n/2), including even n. The coefficient for \(Y_j\) is at most \(1.151^2(\sqrt{2(9/8+128(n-1))}+\sqrt{2(9/8+32(n-1))}(1+6J/T))<180\); exact inverse commuting centers contribute zero. Thus both high skew gauges bound the per-mode first dynamical commutator by \(180s^2/\sqrt J\). There is no assumption of random Weyl phases or simplicity of \(M\).

Use normalized Schatten norms. Define \(b=150s,\ h=s\sqrt{\sigma T/(8J)},\ d_2=2bh+bs,\ c=s+d_2,\ h_2=180s^2T/(2.8J),\ Y_s=180s^2T/\sqrt J,\ \gamma=\sqrt{\sigma s^2T}+Y_s.\)
The dual skew conjugations retain the COMPLETE low \(isA+Y\), at the numerator cost
\[
E_{\rm dyn}=T[2b^3+2bh^2+4b^2h+h_2(2c+d_2)+cd_2].
\]
The two applications of skew Duhamel do not require \(\|H\|_{\rm op}\ll1\). Choose ONE seam minimizing the nuclear opening; the midpoint interpolation and removed boundary blocks cost \(E_{\rm br}=42J\gamma\sqrt{2J+1}/T\). The seam is held fixed thereafter. Starting \(S=J\), set \(C=\lceil S/16\rceil\) if \(S>1\), otherwise zero, and record
\[
E(S,C)=\gamma^2[2\sqrt{2C+1}+\sqrt{2(S-C)}]/
             [\pi\sqrt{2C}]\quad(C>0)
\]
with denominator \(\pi\) for \(C=0\). Replace \(S=C\) until zero. Indeed on the opened bands \([D,K_h]=-F_h\); the exact integral for the two commutators gives \(\|K_h\|_2(2\|F_l\|_2+\|F_h\|_2)\). The final zero mode is unchanged by opening. Thus a conjugate of the original \(U\) is within normalized nuclear distance \(E/T\) of \(\mu e^{i(D+F_0)/T}\), where \(E=E_{\rm dyn}+E_{\rm br}+\sum E(S,C)\), \(D=2\pi\) times the integer bare lift, \([D,F_0]=0,\ F_0=sT A_0-iTY_0,\ \|F_0\|_2\le\gamma,\ \|TY_0\|_2\le Y_s\). In particular \(\delta=TW_1(\nu_U,\nu_M)\le E/4+\gamma/(2\pi)\) in turns.

For the complete collection \(n\le24\) only the simple one-gauge bound is needed. Write \(W=isA,\ R=W_{|j|\le1},\ D_h=W-R,\ H_j=(D_h)_j/(1-e(j/T))\); \(H\) is skew. With \(a=1.6s\), bare modal orthogonality and \(|1-e(j/T)|\ge4|j|/T\) give \(\|R\|_2\le a\sqrt{3/T},\ \|H\|_2\le a\sqrt{T/8},\ \|D_h\|_2,\|W\|_2\le a\). These estimates also follow directly by summing the full-length orthogonal bare orbit of each primitive mark. Since \(MHM^*=H-D_h\), bound \(e^{-H}e^We^{H-D_h}-e^R\) in normalized nuclear norm by \(3a\|H\|_2+a^2\): separate \(e^{H-D_h}\) into \(e^H e^{-D_h}\) by the skew Lie-product error \(\|[H,D_h]\|_1/2\); remove the \(e^{-H}e^W e^H\) conjugation by trace Duhamel; merge \(e^W e^{-D_h}\) with cost \(\|[W,D_h]\|_1/2\). Trace geodesic matching and \(\|e^R-I\|_1\le\|R\|_2\) now give
\(\delta\le(T/4)[a\sqrt{3/T}+3a^2\sqrt{T/8}+a^2]\).
It is \(<10^{-20}\) for \(n\le24\). For \(25\le n\le29\) the two-gauge comparison yields \(\delta<6\cdot10^{-12}\); for \(30\le n\le32\) use the already certified \(\delta<9.65\cdot10^{-5}\) from TRACE997. Thus \(\delta<1/10000\) simultaneously throughout \(1\le n\le32\).

## 2. Complete unheated observables

Matching the actual eigenangles first to the commuting block comparison then to the signed bare lifts, write their displacements, multiplied by \(N\) in radians, as \(x_a=u_a+v_a\). Then \({\rm av}|u_a|\le u=13E,\ {\rm av}\,v_a^2\le v_2=(41\gamma/5)^2\); here \(2\pi N/(4T)<13\). Let \(B_m={\rm tr}_N M^m\) up to common scalar rotation. The exact zero-mode cancellation in the TRACE1013 raw-two-sided appendix and TRACE1848 harmonic appendix gives
\[
 |N^{-1}\sum_a x_a e^{im\bar\theta_a}|\le u+(41/5)Y_s+
                   1.151s\,{\bf1}_{5\nmid m}.
\]
Indeed \({\rm tr}_N(W_v M^m)=0\) on \(5\mid m\) by nontrivial translation on a primitive mark; otherwise \(I-S^m\) is invertible and the modulus equals \(1/N\) by Weyl Parseval. This is used only for the primitive component of \(F_0\). The second-mode remainder and arbitrary bad shifts are not canceled.

The window-independent bare multiset is a singleton plus eight copies of every regular clock of length \(5\cdot41^{j-1}\), \(1\le j\le n\). Its multiplicity cap is \(B=8n+1\), every one of the \(T\) teeth has at least eight labels, and its counting bound on any consecutive \(k\) teeth is \((41/5)k+B\). The positive bare modulus equals
\[
 |B_m|=N^{-1}+\sum_{j=0}^{n-1}(41^{-j}-41^{-j-1}){\bf1}_{T/41^j\mid m}.
\]
Thus \(\sum_{1\le m\le K}|B_m|\le 1+3n\) and \(\sum_{5N/4<m<7N/4}(m/N)w(m/N)|B_m|< 130n+100\): use full interval count \(\le N/(2H)+1\) at step \(H=T/41^j\) and the maximum \(t w(t)\le28\). The same unselected row-kernel estimates as in the two appendices apply, since the argument uses only \(N\) sufficiently large, \(B\le257,\ 1+\log[(T-1)/2]<129,\ N/T=41/5\). For clarity, the harmonic remainder per charged endpoint of maximal \(|x|\) is \(\min(40h^2,500h), h=2|x|\): the origin has vanishing derivative, and the two other rays use \(|K'(y)|\le\pi/|y|,\ |K''(y)|\le\pi/(4|y|)\) in scaled radians, with partial sums bounded by \((41/5)k+B\). The real raw test has per-unit-tooth bound \(\min(4h^2,6.4h)\), using two summations by parts and the small-angle chord ratio \(.999\) for \(|y|\le10^4\), valid already for all \(N\ge41^{25}\). The raw kernel's sample heights \(\sum_m (m/N)^r w(m/N)/N\le (2.667,4.001,6.017)_r,\ r=0,1,2,\) on these levels follow by direct quadratic-polynomial summation at the two halves. These are explicit sufficient hypotheses of the row proofs, not extrapolated enclosures. The near-region/harmonic constants decrease with \(n\) in this range. Applying the Lipschitz bound in \(u_a\) and quadratic bound in \(v_a\) separately, with both ordered orientations, gives the following rigorous bounds for all errors:
\[
\begin{split}
 |p-p(M)|&\le 2(1+3n)[u+(41/5)Y_s+1.151s]+8(500u+40v_2),\\
 |V-V(M)|&\le 2(130n+100)[u+(41/5)Y_s+1.151s]+8B(6.4u+4v_2).
\end{split}                                                           \tag{2}
\]
Finite rational square-root guards give \(<2\cdot10^{-15}\) and \(<10^{-14}\), respectively, even at the largest \(n=29\). The bare harmonic computation is the explicit nested harmonic sum in TRACE1848. The difference between its \(n\ge25\) and \(n=30\) values is bounded by the two \(H_K/N\) terms and \((336/41)\sum_{j\ge25}41^{-j}(2+4j)<10^{-35}\) (for \(25\le n\le29\)); use the \(n=30\) directed bare range \((13.338930599090,13.338930599092)\). For raw \(V(M)\) square the nested indicator profile: the first weight is \(N^{-2}\), the other weights \(41^{-2j}-41^{-2j-2}\). On each half of the tent sum the exact quadratic polynomial on multiples of each \(T/41^j\). This gives \(21.7401410448137149<V(M)<21.7401410448137151\) for all five dimensions. Equation (2) now proves (1).

## 3. Exact deterministic Abel pressure and full unpinched evolution

For any unitary of dimension \(N\) and integer \(1\le K<N\) put \(p_K=N^{-1}\sum_{m=1}^K|\operatorname{Tr}U^m|^2/m\) and \(E_d=\sum_{m\ge1}e^{-md/N}|\operatorname{Tr}U^m|^2/m\). For all \(d>0\),
\[
 e^{-dK/N}p_K\le E_d/N
 \le p_K+2(N/K+2p_K)\log(1+N/(Kd)).                              \tag{3}
\]
For a positive block \(kK+1\le m\le(k+1)K,\ k\ge1\), center the degree \(K-1\) Fejér kernel at the integer midpoint. Its weight is at least \(1/2\) throughout the block. The shifted sum of the nonnegative \(|\operatorname{Tr}U^m|^2\) is bounded by the unshifted sum: write the Fourier integral against the positive pair measure, take absolute values, and use pointwise nonnegativity of the ordinary Fejér kernel. This bounds the block's unweighted mass by \(2[N^2+2KNp_K]\). Divide by \(kK\), multiply by \(e^{-kdK/N}\), and sum: \(-\log(1-e^{-x})\le\log(1+1/x)\). The left side follows just by keeping the first \(K\) terms. In particular for fixed \(d\) and \(K=(N-1)/4\), bounded unheated \(E_d/N\) is equivalent to bounded unheated \(p\); weak/strong windows are not exchanged.

For each of the \(T\) bare teeth designate eight labels. Write \(q_i\) for the displacement in grid widths of an angle under a minimizing true matching, so \(\sum_iq_i=N\delta\). A failed within-tooth pair of two designated labels has \(q_i+q_j>dT/(2\pi N)\). Each endpoint has at most seven partners there. Thus for every \(d>0\)
\[
 G_U(d)/N\ge 140/41-[7(82\pi/5)\delta/d].                          \tag{4}
\]
Cross-tooth pairs only increase the left side. With \(\delta<1/10000\), (4) gives the two lower bounds stated above. For the upper at a TRUE noisy time take the full d1755369 pressure inequality \((N\tau_B)^{-1}\int_0^{\tau_B}{\bf E}G_{V_t}(d)\,dt\le(8d^2/7)[1/2+2E_d/(N^2\tau_B)]\), since \(Np_0<1/32\) for the normalized broad heat. Here \(\tau_B\) is Brownian duration, not the physical kick. Use \(N/K\le4.1,\ p<14.14\), hence \(E_{1/50}/N<14.14+64.76\log206<360,\ E_{1/10}/N<14.14+64.76\log42<257\). Taking the respective durations \(1/N,200/N\) gives the strict bounds. All dimensions use the same fixed normalized covariance and all original gap labels; no Sine postulate is substituted.

There is also a genuine all-large-odd-dimension consequence ONLY on a shrinking spatial scale. FM007 (9)–(12) gives \(|\operatorname{Tr}U^m|\le C N^{39/40}\) for \(1\le m\le K_0=\lfloor c\log N\rfloor\) with some \(c>0\). Thus \(p_{K_0}=O(N^{19/20}\log\log N)=o(N/K_0)\), and (3) yields \(E_d/N^2=O(1+\log(1/d)/\log N)\) for \(0<d\le1\). For \(d_N\to0,\ d_N^2[1+\log(1/d_N)/\log N]=o(\tau_{B,N})\), the full normalized mean count averaged over \([0,\tau_{B,N}]\) is \(o(1)\). At natural \(\tau_{B,N}=1/N\) this gives, e.g., \(d_N=N^{-1/2-\epsilon}\); it does NOT give fixed \(d\), neither near a typical time nor at time zero. No global bound on the positive unheated fixed-\(d\) pressure is established.

**Direct sources.** TRACE980 §§1,3; TRACE997 multicut proof; TRACE1013/1017 complete raw row appendix and TRACE1848 complete harmonic row appendix and certified earlier levels; FM007 (9)–(12); d1755369 true full unitary pressure inequality. No new external scientific imports, no time-uniform transport extrapolation.
