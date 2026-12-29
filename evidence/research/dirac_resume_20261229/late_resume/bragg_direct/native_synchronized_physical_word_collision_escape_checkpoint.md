# Actual complete anchored synchronized word collision: soft-overlap escape through collective beam and lifted chronology

This proves a full physical and TRACE765 lifted collective word bound and a signed anchored one-occurrence pair deletion, not the full canonical BGS law. Use the actual finite \(U_N\), actual fixed smooth categorical partition \(1=\sum_{a\in\mathcal A}\chi_a\), with nonnegative Gevrey apertures in small boxes as in the actual moving aperture theorem. Each \(\chi_a\le1\); retain the whole alphabet and do not assume low language entropy. Write \(B_a\) for the exact finite Weyl operator of the prescribed cutoff. For a word of length \(s\) put \(K_{\mathbf a}=B_{a_{s-1}}U_N\cdots B_{a_0}U_N\).

The physical claim is that there exists \(\gamma>0\), depending on the fixed partition and the actual classical map, for every fixed \(C_0<\infty\),
\[
 \left(\sum_{\mathbf a\in\mathcal A^s}\|K_{\mathbf a}\|_{\rm HS}^2\right)^{1/2}
 \le C_{C_0,M}\left(\sqrt N e^{-\gamma s}+N^{-M}\right),
 \quad 0\le s\le C_0\log N,                                      \tag{1}
\]
for each prescribed \(M>0\). Moreover the collective column norm
\[
 f_N(s)=\left\|\sum_{\mathbf a\in\mathcal A^s}K_{\mathbf a}^*K_{\mathbf a}\right\|^{1/2}
 \le C\min(1,\sqrt N e^{-\gamma s})+O(N^{-M})                     \tag{2}
\]
on the same fixed logarithmic window. Here \(\rm HS\) is ordinary unnormalized Hilbert--Schmidt norm. The bound (1) is for the full library, not the supremum over one word multiplied by its entropy.

## 1. Uniform positive escape along initial momentum beams

Set \(S(x)=\sum_a\chi_a(x)^2\). Then \(0<S\le1\), and \(S\le1-\delta\) on some fixed nonempty open set \(W\) for some \(\delta>0\). Indeed if \(S=1\) everywhere, the nonnegative partition would be disjoint at every point, hence consist of continuous idempotents on connected torus, impossible for a partition by small supported nontrivial marks. Fix a smaller open ball \(W'\Subset W\).

We claim for each fixed integer \(D\ge0\), uniformly in the initial physical momentum \(\eta\) and sets of omitted dates \(I\subset\{0,\ldots,s-1\}\), \(|I|\le D\),
\[
 \int_0^1\prod_{\substack{0\le j<s\\j\notin I}}
               S(F^j(q,\eta))\,dq\le C_D e^{-c s} .               \tag{3}
\]
This is a classical bound along each horizontal line, not merely a two-dimensional Lebesgue integral. Use the actual expanding horizontal graph cone and its uniform bounded slope/derivative estimates of the moving beam proof. After a fixed number of initial steps horizontal arcs lie in the unstable cone, with expansion at least a fixed \(\lambda_*>1\) in horizontal length; their compact local graph family has uniformly bounded slope and curvature. The bounded distortion needed below is uniform in the total history: if a small graph interval has horizontal length at most \(2\ell\) at the terminal date, its lifted inverse intervals have lengths \(O(\ell\lambda_*^{-k})\) at \(k\) previous dates. The log of each horizontal expansion multiplier has a uniform Lipschitz bound along these curves (bounded graph derivative and map derivative, strictly positive multiplier). Summing those variations proves that the ratio of full initial-to-terminal horizontal derivatives at any two points in the small terminal interval is bounded by a fixed constant independent of duration.

For completeness the fixed-block hitting property can be obtained from the native structural conjugacy and local product charts. Fix a sufficiently small \(\ell>0\). Every graph arc in this uniformly transverse compact cone-arc family with horizontal length in \([\ell,2\ell]\) has a continuous stable projection onto a local unstable plaque, after choosing its local product chart. It is an interval of uniformly positive plaque length by transversality and compactness (an arc cannot contain two points of one local stable leaf since the cone is transverse). The actual unstable foliation is minimal by the conjugacy to the irrational expanding bare cat direction. More specifically forward images of every nontrivial unstable interval grow into long unstable segments whose conjugate preimages on the bare line have uniformly growing length, by uniform continuity of the conjugacy and inverse on fixed-length plaque pieces. Long segments of the irrational bare line meet the inverse image of \(W'\), uniformly in their initial point. Stable displacement from the projected arc decays uniformly to zero under forward iteration. Hence every such actual graph arc has an interior subarc whose points hit \(W\) at a bounded forward date: for large enough fixed date the projected unstable arc hits \(W'\), and the original graph arc hits \(W\). The compactness of the local arcs and continuous dependence of each finite-time graph on its initial arc give fixed \(b\) and \(d_0>0\) such that an interior subarc of horizontal length at least \(d_0\) hits \(W\) at some date \(<b\). One may arrange hits of \(W'\) followed by the stable shadow into \(W\) and use strict interior margins to take this common subarc length. This requires only one-body minimality, not a product joining assumption.

Increase the fixed block length \(b\) by a fixed extra expansion time until the image at the block end of this subarc has length \(>4\ell\). Every expanded arc may be subdivided into intervals of horizontal length in \([\ell,2\ell]\), and at least one entire child interval then lies in that hit subarc image. Recursively subdivide all initial graph arcs in this way at block boundaries, keeping the inverse images as a nested partition of the initial parameter \(q\). Initial fixed-length pieces and a fixed initial transient only change the constant. At a block with no omitted date, the product of the \(S\) factors over that block is at most \(1-\delta\) on each whole child known to hit \(W\), and at most one on all others. Such a child has uniformly positive inverse horizontal measure compared with its parent: its terminal length is at least \(\ell\), the parent's total block image length is bounded by a fixed multiple of \(2\ell\), and the full accumulated inverse derivative distortion on the *parent* is bounded by the previous estimate. Distortion during the fixed block is bounded as well. Thus the original one-dimensional measure of the selected children is at least a fixed fraction \(\epsilon>0\) of each parent. Assign upper weights \(1-\delta\) to those children and one to others. The total weighted original measure contracts by \(1-\epsilon\delta\) on each whole good block by summing child measures within each parent, because all earlier assigned upper weights are constant on that parent. At most \(D\) blocks contain any omitted date and these may simply be assigned upper weight one; incomplete initial/final blocks are also ignored. This proves (3) with \(c=-b^{-1}\log(1-\epsilon\delta)>0\). The constants are independent of \(\eta,s,I\).

## 2. Summation of all physical WKB words without an entropy cost on the retained amplitudes

The common rightmost unitary in \(K_{\mathbf a}\) can be removed in both (1) and (2). Begin with the actual momentum beam of momentum \(\eta\), initially horizontal, normalized in the exact finite Hilbert space. The actual arbitrary fixed-order Weyl chronology of the half-expansion weighted-defect proof applies to each word, including its initial Weyl mark, local recenterings and all impossible paths. Because each aperture has a sufficiently small box there is at most one deck choice in each consecutive transition; the exact finite comb is unchanged except for unit phases. Each WKB coefficient is supported on the actual word's support closures, so impossible words give only the high-order sampled error.

A retained coefficient of order zero on its local output graph, with final horizontal coordinate \(Q=q_{s-1}\), has absolute value
\[
 \big(\partial_Q q_0\big)^{1/2}\prod_{j=0}^{s-1}\chi_{a_j}(F^j(q_0,\eta)).
\]
This is the actual unitary principal half-density from the mixed-boundary moving itinerary proof, multiplied by all marks. In particular its squared amplitude integrated in \(Q\), after change of variables to \(q_0\), is exactly the classical integral of the squared mark product on that word's physical initial horizontal line. Sum over the whole library and use \(\sum_a\chi_a^2=S\); each physical initial point contributes its actual mark weights with the uniquely consistent recenterings. There is no topological entropy factor in this sum. The integral equals the left side of (3) with \(I=\varnothing\).

For every fixed order \(J\), the same argument applies to the positive-order WKB coefficients with a polynomial loss and at most \(D_J\) omitted mark dates, as follows. In the actual triangular transport recurrence, a term at order \(j\le J\) has at most \(j\) insertions of positive-order differential transport instead of the leading operator and uses at most a fixed total number of derivatives (bounded in terms of \(J\)). The number of insertion/derivative date assignments is bounded by a fixed polynomial in \(1+s\). At each step factor out the exact positive principal horizontal half-density of the *unmarked* evolving graph. Its log derivatives of each fixed order, as functions of the terminal horizontal coordinate, are uniformly bounded: write its logarithm as the sum of the logarithms of the single-step positive horizontal multipliers composed with the inverse-position maps. Each fixed positive-order derivative of a long inverse composition is exponentially small in its number of steps, by the uniformly contracting inverse derivative, the uniform higher derivatives and the chain rule inductively; hence the sum of these derivatives is a convergent geometric majorant. Equivalently use the uniform holomorphic inverse-derivative comparison in the actual mixed-boundary proof. Thus differentiation of half-density factors costs only a bounded factor relative to the full telescoped half-density, not a separate exponential loss per date. Positive-order differential insertions in the ordinary Weyl expansion may differentiate at their own mark and at finitely many earlier marks; the latter arise by Leibniz on the transported amplitude. Their total number is bounded by the fixed total derivative count and the fixed number of insertions. All symbol derivatives and inverse-position derivatives used at those dates are uniformly bounded. All other date factors are the exact undifferentiated \(\chi_{a_j}(F^j(q_0,\eta))\).

Consequently, after squaring and Cauchy over the polynomially many terms, the squared coefficient is bounded by a polynomial in \(1+s\) times \(\partial_Q q_0\) times a sum over sets \(I\) of at most \(D_J\) dates of the products of undifferentiated squared marks outside \(I\). The terms at the omitted dates are bounded by fixed constants. Their support still requires the corresponding aperture support closures by the exact local differential recurrence. Change variables to initial \(q_0\), then sum over the library. Each such omitted-date product is bounded in that sum by \(|\mathcal A|^{|I|}\prod_{j\notin I}S(F^j(q_0,\eta))\); dropping support restrictions can only enlarge this nonnegative majorant. Using (3) gives a bound \(C_J(1+s)^{C_J}e^{-cs}\) per momentum beam for each fixed squared coefficient integral.

The quadrature from the local output graph coordinate integral to the exact normalized finite position sample has arbitrary-order residual, uniformly per word and momentum beam. Indeed after removing unit phases the squared coefficients are smooth supported on the local output interval, with uniform fixed derivative bounds up to a polynomial in \(1+s\) by the actual arbitrary-order WKB recurrence; periodize their compact support using the local recentering (not a seam cut). Standard periodic Fourier integration by parts of sufficiently high order controls the normalized sampled Riemann sum. The true per-beam WKB truncation error from the same recurrence is \(O((1+s)N^{-J})\) in normalized finite vector norm. Both errors may be summed **after** multiplying by the crude number of words \(|\mathcal A|^s\le N^{C_0\log|\mathcal A|}\) and by the \(N\) beams, by choosing the fixed expansion order \(J\) and the quadrature derivative order sufficiently large in terms of the fixed \(C_0,M\). No growth with \(N\) of either order is needed. The fixed positive-order correction terms have powers \(N^{-j}\); since their coefficient growth in \(s\) is polynomial, they are bounded by the same \(Ce^{-cs}\) after decreasing \(c\) by a fixed factor if desired. Summing all beams yields (1).

Finally \(B_a\) is self-adjoint and \(\sum_a B_a^2=\mathrm{Op}_N^{\rm Weyl}(S)+O(N^{-1})\) in norm, by fixed-symbol finite Weyl composition, with cutoff tails superpolynomial. The AW comparison gives \(\|\sum_a B_a^2\|\le1+C/N\). Positivity and induction on word length therefore give \(f_N(s)\le(1+C/N)^{s/2}\). The squared column norm is also at most \(\sum_{\mathbf a}\|K_{\mathbf a}\|_{\rm HS}^2\). Combine these bounds to obtain (2) on every fixed logarithmic window. The collective column norm is submultiplicative by summing the positive products first over the later block. It follows already on the physical space, with the same weighted-block argument as the half-expansion weighted-defect theorem, that for every fixed \(0<\sigma<\gamma\),
\[
 \sum_{s\ge0}e^{\sigma s}f_N(s)\le C_\sigma N^{\sigma/(2\gamma)}.
\]

## 3. What remains for the native lifted signed orbit expression

For a fixed trace-class operator \(D\) and any word operators \(W_{\mathbf a}\) on a common Hilbert space, the exact column inequality
\[
 \left(\sum_{\mathbf a}|\operatorname{Tr}(D W_{\mathbf a})|^2\right)^{1/2}
 \le\|D\|_1\left\|\sum_{\mathbf a}W_{\mathbf a}^*W_{\mathbf a}\right\|^{1/2}
\]
follows by nuclear rank-one expansion, Minkowski and the column norm. At the physical level this grants full anchored same-word collision suppression by (2) at sufficiently large logarithmic \(s\), regardless of language entropy. To pass to the actual TRACE765 corrected weight, a corresponding collective column bound for the full coefficient-zero lifted word is essential. Individual inner-block bounds \(\|QT_a^0Q\|<.4\) alone cannot be summed over a large alphabet; the common multiplier structure must be used. If the lifted coefficient-zero column majorant satisfies the same weighted sum with exponent strictly below \(1/2\), the exact full lifted one-step defects, whose column norm is at most \(C\sqrt{|\mathcal A|}N^{-1/2}\), are absorbed by the identical weighted convolution proof. Section 4 below supplies this collective lift and its signed anchored consequence. The result does not itself control the all-cyclic union event, repeated pair intervals or full unmatched scalar.

## 4. Actual collective column lift and complete anchored pair cancellation

The transfer step in §3 can be closed using the tensor structure at coefficient zero. Let \(E_0\) be the constant-coefficient lift of the maintained TRACE765 expansion, \(T_a^0=(B_a\otimes I)E_0\), \(P\) its exact rank-\(N\) outer Riesz band projector, \(Q=I-P\), and \(P_0,Q_0\) the reference bare band projectors in the adapted Hilbert norm of the actual lift proof. The adapted norm is tensor guiding space times transverse space. Hence for any vector \(v\),
\[
 \sum_a\|(B_a\otimes I)v\|_*^2
   \le (1+C/N)\|v\|_*^2 .
\]
This statement is about the entire fixed categorical alphabet, not an estimate obtained by multiplying an individual bound by the number of labels. It implies a uniformly bounded column norm for every family of the one-step sector blocks. In the inner compression it gives the stricter estimate \(d<.4\) for the common family \((Q T_a^0 Q)_a\): at the bare split \(Q_0\) commutes with every \(B_a\otimes I\), and the bare inner contraction is at most \(.3+\varepsilon_0\) in the established adapted norm. Replacing \(Q_0\) by the true \(Q\), with the established uniformly tiny \(\|Q-Q_0\|_*=O(\varepsilon_0)\), costs \(O(\varepsilon_0)\) in the collective column norm, by expanding the two projection differences and applying the displayed common-family inequality and the uniformly bounded \(E_0\). There is no alphabet-size loss in the projection errors. Use the same fixed small perturbation margin as the single-word coefficient-zero adapted inner-sector proof.

Write \(F_N(s)\) for the collective column norm of all length-\(s\) coefficient-zero lifted words. The exact ordered-vacuum identity of TRACE766 for arbitrary finite central matrices says that the middle \(P\)-to-\(P\) compression of each complete coefficient-zero word, under the fixed-conditioned vacuum identification, is exactly the corresponding physical word \(K_{\mathbf a}\). The same identity handles a length-zero middle segment. Thus the collective column norm of that compressed word family is at most a fixed constant times the physical \(f_N(s)\). Partition each sector expansion by the first and last visit to \(P\); the purely inner words decay by \(d^s\), and each other contribution has an initial inner string, at most two single crossing factors, a complete \(P\)-to-\(P\) middle compression, and a final inner string. Taking collective column norms uses Minkowski on the common word-library direct sum and the product inequality for independent serial concatenated alphabets; it does not sum individual word operator norms. The latter inequality follows by evaluating \(\sum_{\mathbf a,\mathbf b}\|X_{\mathbf b}Y_{\mathbf a}v\|^2\) by the column bound on the later family and then the earlier family. Therefore the same first/last crossing argument as in the actual single-word lift majorant gives
\[
  F_N(s)\le C\sum_{b+c\le s}d^{b+c} f_N(s-b-c)+O(d^s)
\]
up to fixed length shifts for the crossing factors and their fixed bounded constants. Take \(\gamma\) in (1) smaller if needed so that \(d<e^{-\gamma}\). Convolution with these geometric tails preserves the min majorant on each fixed logarithmic window, including its polynomially small error after choosing an arbitrary prescribed physical accuracy. In particular
\[
 F_N(s)\le C_{C_0}\min(1,\sqrt N e^{-\gamma s})+O(N^{-M})
 \quad(s\le C_0\log N).
\]
Since \(F_N\) itself is the collective column norm of the full library it is submultiplicative. The weighted block argument of the half-expansion theorem now applies verbatim with this \(\gamma>0\). For any fixed \(0<\sigma<\gamma\), choose the fixed block multiple \(C_0\) sufficiently large and the fixed approximation order sufficiently high. This gives
\[
 \sum_{s\ge0}e^{\sigma s}F_N(s)\le C_\sigma N^{\sigma/(2\gamma)} .   \tag{4}
\]

Now use the actual full lifted operators \(T_a=T_a^0+D_a\), where the established one-step lift defect is \(O(N^{-1/2})\) in adapted norm uniformly in the fixed alphabet. Its collective column norm is \(O(\sqrt{|\mathcal A|}N^{-1/2})=O(N^{-1/2})\). Expand every word into its defect dates without commuting factors; view the resulting families indexed by the same full word library and use collective Minkowski and the serial product inequality for each fixed defect calendar. Exactly the weighted defect convolution of the half-expansion theorem therefore bounds the weighted sum of the actual collective word norms by
\[
  \frac{\sum_s e^{\sigma s}F_N(s)}
       {1-CN^{-1/2}e^\sigma\sum_s e^{\sigma s}F_N(s)}
  \le C_\sigma N^{\sigma/(2\gamma)}
\]
for all large \(N\); the denominator tends to one since \(\sigma/(2\gamma)<1/2\). In particular
\[
 \left\|\sum_{\mathbf a\in\mathcal A^r}
       (T_{a_{r-1}}\cdots T_{a_0})^*(T_{a_{r-1}}\cdots T_{a_0})
                              \right\|_*^{1/2}
 \le C_\sigma N^{\sigma/(2\gamma)}e^{-\sigma r},                 \tag{5}
\]
where the adjoint is that of the adapted Hilbert scalar product. This is the actual full lifted collective collision estimate. No independent phase ensemble and no replacement of the actual Weyl marks was made.

For any rooted clock \(m\) in a fixed Heisenberg band, and a prescribed cyclic anchor of a length-\(r\) interval, \(r\le m\), let
\[
 b_{m,\mathbf a}=
  \sum_{F^m x=x}\beta_{m,x}(N)\prod_{j=0}^{r-1}\chi_{a_j}(F^j x)
\]
with the actual simplified TRACE765 weight and with the anchor rotated to zero. Then
\[
      \left(\sum_{\mathbf a}|b_{m,\mathbf a}|^2\right)^{1/2}
          \le C_\sigma N^{1+\sigma/(2\gamma)}e^{-\sigma r}
                   +O(e^{-c m}).                               \tag{6}
\]
Indeed if \(m>r\) the actual graph trace is \(\operatorname{Tr}(E_N^{m-r}T_{a_{r-1}}\cdots T_{a_0})\); \(E_N^{m-r}\) has nuclear norm \(O(N)\) by the original unmarked power and one-step nuclear bounds, so apply §3 and (5). If \(m=r\), apply the same bound to the first \(r-1\) marks and the final marked nuclear step separately for each last letter, and sum over that fixed finite alphabet; this costs only a fixed factor \(e^\sigma\sqrt{|\mathcal A|}\). The actual graph trace weights differ from the simplified \(\beta\) by an absolute-summed one-side error \(O(.54^m)\). Importantly this error is \(\ell^1\)-small over the whole word library, not merely pointwise small: before taking absolute values sum the nonnegative products of true categorical mark probabilities over all words, which equals one at each root. With the Fourier cutoff, the analogous sum of absolute products is at most \((1+\epsilon_N)^r\), \(\epsilon_N=O(e^{-cN^{9/5}})\), since the aperture family is fixed; this is bounded. The cutoff removal also has \(\ell^1\) error at most \(C r\epsilon_N(1+\epsilon_N)^r\) at each root by categorical product telescoping, so even multiplied by the full exponential unsigned periodic amplitude sum it remains superpolynomially small. Thus no exponentially growing entropy factor is introduced when comparing each full vector of word traces to the actual corrected rooted coefficients; (6) holds also for \(r\) comparable to the complete clock.

In particular, for two independently rooted Heisenberg clocks \(m,n\) and any prescribed pair of cyclic interval anchors, the complete synchronized soft categorical collision selector is
\[
 R_r(x,y)=\prod_{j=0}^{r-1}\sum_{a\in\mathcal A}
               \chi_a(F^j x)\chi_a(F^j y).
\]
Its full signed pair sum factors exactly as \(\sum_{\mathbf a} b_{m,\mathbf a}\overline{b_{n,\mathbf a}}\). By Cauchy and (6) it is \(O_A(N^{-A})\) for every fixed \(A>0\) if \(r\ge C_A\log N\), uniformly \(r\le\min(m,n)\). This is a **single occurrence on each orbit, full alphabet, no distinguished anchor marker and no entropy condition**, for the actual explicit simplified representation. It is not a union over all anchor pairs. Arbitrary polynomially bounded weighted linear sums over anchor pairs are allowed by choosing the fixed duration multiple larger.

To remove the same-geometric pairs, Cauchy in the categorical alphabet gives \(R_r(x,y)\le\prod_{j<r}S(F^jx)^{1/2}\), and likewise in \(y\). The actual pressure-zero Gibbs cylinder domination gives a uniform exponential positive periodic expectation of this soft product at each fixed cyclic interval (choose a fixed interior cylinder in \(W\) and use the same fixed extension argument as the marker-avoidance theorem; conditional probability of hitting \(W\) in a bounded block is uniformly positive and \(S^{1/2}\le\sqrt{1-\delta}<1\) there; bound each cylinder product by its hit-block upper majorant). Thus \(\sum_{F^m x=x}|\beta_{m,x}|^2R_r(x,y)\) is bounded by \(Ce^{-cr}+Ce^{-c'm}\) upon replacing \(R_r\) by its one-side majorant, independently of the partner. Each root has at most \(2N\) same-geometric partners in the Heisenberg band; apply \(|ab|\le(|a|^2+|b|^2)/2\) with the two one-side majorants. The same-geometric correction is \(O(N e^{-cr}+N e^{-c'N})\), hence arbitrary-power small at sufficiently large fixed logarithmic duration. This proves the claimed anchored synchronized cancellation also in the actual distinct-geometric orbit pair representation.

There is still no evaluation of the union over all cyclic anchor pairs, arbitrary shared sharp symbolic trajectories, or the full canonical unmatched scalar. In particular exact synchronized words in a plateau-only discontinuous labeling cannot be substituted for the soft categorical selector: the strict open overlap responsible for the one-body soft escape is essential. The full anchored smooth tensor sector and the lifted column suppression (5), however, do not pay the language entropy and require only one occurrence per side, unlike the preceding repeated marker theorem.
