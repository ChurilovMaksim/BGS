# Native p-adic porous cross-polarization transfer and quantitative signed deletion

**Registry:** BGS-TRACE-1246.


**Theorem.** On the literal physical unitary \(U_N=K_N M_N\), \(K_N=\exp(iN\tau A_N)\), \(N=41^n\), the finite p-adic fractal uncertainty principle of Badalucco–Franchi gives an exact uniform \(O(N^{-\beta})\) contraction for actual pair-coordinate histories going from an arbitrary uniformly porous displacement aperture to an arbitrary uniformly porous, exactly kick-transported center aperture. This works with the other coordinate entirely unrestricted; in particular the projectors can have ranks of size \(N\,40^n\), much too large for a Hilbert–Schmidt trivial bound to give decay. It yields an exponentially small **signed** subtotal of histories with more than \(C mN^{-\beta}+C\log N\) such cross-aperture occurrences in a cyclic high-clock trace-square expansion, uniformly over arbitrary time-dependent aperture choices, including translations. These histories refer to an explicitly defined moving-basis representation of the literal complete trace, not the original split-offset diffuse complement. There is no assumption that the complement is porous and no inference on the full canonical limit.

## 1. Finite FUP and exact native bare Fourier decomposition

Use the primary result of Valentino Badalucco and Leonardo Franchi, *Fractal uncertainty principle over the p-adic numbers*, arXiv:2607.11534v3 (4 Dec 2026), Theorem 1.4; https://arxiv.org/html/2607.11534v3. Its finite statement with the paper's unitary Fourier normalization is as follows. Write \(G_n=\mathbb Z/41^n\mathbb Z\), call \(X\subset G_n\) L-porous if for every \(0\le j\le n-L\) every residue class modulo \(41^j\) contains a finer residue class modulo \(41^{j+L}\) disjoint from X. For fixed L there are \(C,\beta>0\) independent of n and such X,Y with
\[
 \|\mathbf1_Y\mathcal F_n\mathbf1_X\|_{\ell^2\to\ell^2}
 \le C\,41^{-\beta n}=C N^{-\beta},\quad
 (\mathcal F_n f)(y)=N^{-1/2}\sum_x e(-xy/N)f(x).       \tag{1}
\]
Translation, negation and multiplication by any unit of \(\mathbb Z/N\) preserve the exact residue-tree porosity definition. Thus the estimate applies equally to any unit-scaled Fourier kernel \(F_c(y,x)=N^{-1/2}e(cyx/N)\).

For the actual bare metaplectic \(M_N\), the exact finite kernel has the chirp form \(M_N=D_1 F_c D_2\), up to a common scalar of modulus one, with D_1,D_2 diagonal unitaries and c a unit mod41. This is the already audited bare finite Weyl kernel formula with invertible off-diagonal of the literal L (its off-diagonals are −4,−2, units mod41). It is exact at every N in the tower, not semiclassical. Denote \(J=\operatorname{Ad}K_N\), \(Q=\operatorname{Ad}U_N=J\,\operatorname{Ad}M_N\), regarded on Hilbert–Schmidt matrices, equivalently ordered coordinate pairs \(\ell^2(G_n^2)\) with \(Q=U_N\otimes\overline{U_N}\). All are unitary for the usual Hilbert–Schmidt inner product. The literal nonlinear mixed kick is not replaced by a diagonal or scalar operator.

Because N is odd, use the exact coordinate pair relabeling
\[
 s=(x+y)/2,\quad d=x-y,\qquad (x,y)=(s+d/2,s-d/2)
\]
in \(G_n^2\). Division by2 is modular inverse, and the relabeling is a permutation and isometric. Writing output variables \(s',d'\), the tensor Fourier phase is exactly
\[
                     c(x'x-y'y)=c(s'd+d's)\quad\bmod N.
\]
Both bare tensor chirps are diagonal in these coordinates. Let \(P_X^{d}\) project onto \(d\in X\) with s arbitrary, and \(P_Y^{s}\) onto \(s\in Y\) with d arbitrary. The two chirps commute with their corresponding input/output coordinate projections. The crossed tensor Fourier phase is, after swapping output coordinate order, precisely the product \(F_c\otimes F_c\). Therefore
\[
 \|P_Y^s\,\operatorname{Ad}M_N\,P_X^d\|
       =\|\mathbf1_Y F_c\mathbf1_X\|\le C N^{-\beta}.       \tag{2}
\]
Indeed one factor has input restriction d∈X and output s'∈Y, the other factor is the full unitary between s and d'. The exact same equality with roles center/displacement exchanged also holds. The ranks are N|X| and N|Y|. Conjugating the output by the *actual* nonlinear kick yields the native estimate
\[
 \boxed{\quad
  \|(J P_Y^s J^*)Q P_X^d\|
       =\|P_Y^s\,\operatorname{Ad}M_N\,P_X^d\|
       \le C N^{-\beta}. \ }                              \tag{3}
\]
No estimate of \(P_Y^s Q P_X^d\) without this transported output is inferred.

Explicit admissible large masks are residues whose every base-41 digit avoids a single forbidden digit, for example digit0 at every position; these are 1-porous, cardinality \(40^n=N^{\log 40/\log41}\). Every past digit prefix of a nonempty branch then has an immediate forbidden descendant; branches already empty also satisfy the definition. More generally the missing descendant may depend on all lower digits and on time. Arbitrary translates and unit dilations of the masks remain porous. This demonstrates that the contraction handles certain very large rank apertures, not just bounded-degree or small-rank masks.

## 2. Exact cyclic moving-basis marked trace-square and a polynomial-scale deletion threshold

Fix a positive clock m. Independently at each cyclic date j choose one of the two bases of the same ordered pair Hilbert space: the ordinary coordinate basis (\(B_j=I\)), or its exact kick-transport (\(B_j=J\)); take \(B_m=B_0\). Define actual transition matrices
\[
                 A_j=B_{j+1}^{*}Q B_j,\quad 0\le j<m.
\]
Their ordered product telescopes cyclically, and its trace is precisely \(\operatorname{Tr}Q^m=|\operatorname{Tr}U_N^m|^2\), because \(Q=U\otimes\bar U\). Every A_j is unitary. Call an edge j eligible if \(B_j=I,\ B_{j+1}=J\); one may choose any subset E of eligible edges. Such edges are disjoint as consecutive edge pairs; in particular \(\ell=|E|\le m/2\). At each selected edge separately choose L-porous \(X_j,Y_j\) of arbitrary time dependence. In the basis labels of that edge the genuine matrix is \(A_j=J^*Q=\operatorname{Ad}M_N\). Mark the exact event that its input label's displacement belongs to X_j and its output label's center belongs to Y_j. In ordinary matrix notation this entry restriction is exactly
\[
                E_j=P_{Y_j}^s A_jP_{X_j}^d,\qquad
                \|E_j\|\le\varepsilon_N=C N^{-\beta}.
\]
The transported output label's center is an ordinary numeric label in its own specified basis; the basis itself is J applied to the physical coordinate vectors. No hidden projection approximation appears.

Replace eligible selected A_j by \(A_j(t)=A_j+(t-1)E_j\); let all others unchanged. The resulting trace is a finite polynomial \(P(t)=\sum_{k=0}^\ell p_k t^k\). The elementary cyclic matrix path expansion multiplies the original term by t for exactly each marked event, so \(p_k\) is exactly the signed complex subtotal of the true moving-basis histories having k marked edges. No positivity or probabilistic interpretation of these coefficients is asserted. In particular \(P(1)\) is the complete physical trace square, with all terms included once.

For any \(R>1\), all \(|t|=R\) satisfy
\[
 |P(t)|\le N^2 \prod_{j\in E}(1+(R+1)\varepsilon_N)
       \le N^2\exp((R+1)\ell\varepsilon_N),                \tag{4}
\]
because unselected matrices are unitary and \(|\operatorname{Tr}B|\le N^2\|B\|\) on the N²-dimensional pair space. Cauchy's coefficient bound gives the genuinely signed once-counted tail
\[
 \left|\sum_{k\ge h}p_k\right|
       \le \sum_{k\ge h}|p_k|
       \le \frac{N^2e^{(R+1)\ell\varepsilon_N}R^{-h}}
                    {1-R^{-1}}\quad (h\ge1).             \tag{5}
\]
In particular, choose R=2 and
\[
                  h\log 2\ge 6\ell\varepsilon_N+8\log N .
\]
Then the right side is at most \(2e^{-h\log2/2}\), since its log before the prefactor2 is \(2\log N+3\ell\varepsilon_N-h\log2\le-h\log2/2\). If h>\ell the event is empty, also consistent with the bound. Thus at any \(m\asymp N\), only reciprocal-polynomial fraction of eligible marked cross-aperture events is needed to force negligible signed subtotal:
\[
                  h = O_L(mN^{-\beta}+\log N)=o(m)
\]
with fixed constants sufficiently large (the exponent can harmlessly be reduced to ≤1). In the canonical normalized sum over O(N) clocks, this deletion's absolute cost is o(1), even without a bound on the full statistic, by (5) and h≥8logN/log2. The estimate allows separate arbitrary choices of bases, edge set and masks for every m,N, including explicitly moving translations.

A fixed finite union of such aperture events at one eligible edge is also allowed. At the same input/output labels, the union of entry events is represented by ordinary inclusion–exclusion. Each nonempty intersection is another product of subsets of the original porous sets (subsets preserve porosity), hence has operator bound (2). A union of at most K fixed such events has restricted-block norm \(\le(2^K-1)\varepsilon_N\). The same polynomial and Cauchy proof with this larger constant deletes repeated visits to these exact unions. No statement is made for a union of all translations or all labels, which may cover the whole unrestricted space.

## 3. Two related eigenstate nonconcentration estimates

For the scalar \(U_N\), the same chirped bare Fourier proof gives \(\|P_Y K_N^* U_N P_X\|=\|P_Y M_N P_X\|\le\varepsilon_N\) for porous coordinate X,Y. If \(\psi\) is any normalized eigenvector of U_N, then \(K_N^*\psi\) equals \(M_N\psi\) up to a scalar. Hence
\[
          \|P_X\psi\|^2+\|P_YK_N^*\psi\|^2
                       \le1+\varepsilon_N .              \tag{6}
\]
Indeed the two summands are quadratic forms of P_X and \(M_N^*P_YM_N\); for two orthogonal projections P,S, \(\|P+S\|\le1+\|PS\|\). One proof is to map \(v\mapsto(Pv,Sv)\) into the direct sum of their ranges: its product with its adjoint has diagonal identity blocks and off-diagonal PS and SP, giving the bound. This inequality thus controls simultaneous multiscale concentration of every actual eigenstate in the ordinary and exact kick-transported coordinate bases. Analogously, for any normalized Hilbert–Schmidt eigenoperator v of Q, equations (2)–(3) imply
\[
           \|P_X^d v\|^2+\|P_Y^s J^*v\|^2
                         \le1+\varepsilon_N .
\]
No spectral localization or simple spectrum is assumed. These are additional native physical uncertainty consequences, not eigenphase pair-correlation estimates.

## 4. Scope and precise unresolved transfer

The p-adic FUP is effective here because one restricted variable is exactly Fourier-dual to the other under a bare one-step kernel, and the actual nonlinear kick is incorporated by a unitary transport of one measurement frame. Two displacement apertures alone do not give this bound: the crossed Fourier kernel maps the input displacement to the output center, not the output displacement, and with the remaining coordinates unrestricted the two-displacement projection norm can be one. Likewise the literal physical kick includes momentum-dependent terms and is generally not diagonal in the position basis, so one cannot silently remove the transported basis from (3). The known diffuse-offset complement in the original trace decomposition is not shown to satisfy p-adic porosity in these variables or admit a covering by the above events. Thus (5) is an actual rigorously controlled large-rank digital cross-polarization class of high-clock signed histories, not a proof of diffuse remainder cancellation or of the desired canonical BGS value.



## 5. Unified refinements: directly mark every bare substep, incomplete mirrored digit blocks, and prescribed gates

The exact marked trace-square proof has three useful refinements.

**All m bare substeps may be eligible, without choosing alternating strobes.** Expand the exact \(Q^m=(J\operatorname{Ad}M_N)^m\) as 2m actual unitary substeps, with the ordinary pair coordinate basis at every bare/kick interface. At any selected bare substep j, replace \(A=\operatorname{Ad}M_N\) by \(A+(t-1)E_j\), \(E_j=P_{Y_j}^s A P_{X_j}^d\); leave the following J and all other factors unchanged. In the direct cyclic path expansion of this 2m-step product, the event is exactly the input displacement at the prebare date and the output center at the postbare/pre-kick date. The actual nonlinear kick still contributes its complete exact matrix J. This gives the same polynomial \(P(t)\), and every bare edge can be eligible independently, now \(\ell\le m\) with no alternating-basis restriction. Equations (4)–(5), including fixed union and threshold, hold with this \(\ell\). The selected alternating-strobe interpretation of §2 is an equivalent readout on any of its admissible edges, while the 2m-substep interpretation permits all m bare dates. Thus no cross-edge overlap issue is left.

**Mirrored incomplete digit blocks.** Let \(n=k_1+\cdots+k_b\) be any consecutive block decomposition from the low toward high 41-adic digits of the input coordinate. Pair it with the reverse order of block lengths for the low-to-high digits of the output coordinate. For a set X, an input block of length k beginning after j low digits is called good if for every prefix a modulo \(41^j\) the continuation set
\[
 X_{j,k}(a)=\{u\bmod41^k:\exists v\bmod41^{n-j-k},\
                 a+41^j u+41^{j+k}v\in X\}
\]
is L-porous on \(\mathbb Z/41^k\); empty sets qualify. Define good output blocks in the same way. Write \(R_k\) for the maximum restricted unitary Fourier norm between two L-porous subsets at depth k (R_k=1 if the condition is vacuous). Then the exact finite Fourier factorization in Badalucco–Franchi Lemma 3.1 (v3, equation (3.1)) proves
\[
        \|\mathbf1_Y\mathcal F_n\mathbf1_X\|
          \le \prod_{\substack{i:\ \text{input block }i
                          \text{ and its mirrored output block good}}}R_{k_i}.
                                                                   \tag{7}
\]
For clarity the proof uses no new external theorem beyond (1) and that explicit factorization. Put \(n=k+m\), input \(x=a+41^k b\), output \(\xi=\eta+41^m d\). Then
\[
 (\mathcal F_n f)(\eta+41^m d)
 =41^{-k/2}\sum_a e(-ad/41^k)\,e(-a\eta/41^n)
                      (\mathcal F_m f_a)(\eta),
 \quad f_a(b)=f(a+41^k b).
\]
Let A and B be the nonempty low-prefix sets of X and Y respectively, \(X_a\) the slice in b and \(Y_\eta\) the slice in d. Restrict \(\mathcal F_m f_a\) to B for each a. Every remaining good-block condition is inherited by these X_a and B directly from the prefix/continuation definition, so induction gains exactly the factors for the remaining paired blocks. Then for each \(\eta\in B\) apply the k-digit Fourier transform with the displayed diagonal unitary on a, restricting input to A and output to \(Y_\eta\). If the first input and last output blocks were both good, A and every \(Y_\eta\) are L-porous and the exact bound is \(R_k\); otherwise use 1. Sum the squared norms in \(\eta\) and take square roots. This proves (7), including arbitrary missing blocks and prefix-dependent continuations. Unit affine relabelings preserve good-block conditions too, because they map all residue-level descendants bijectively within each parent; thus (7) also holds for the unit-scaled kernels needed above.

Choose fixed K large enough that \(R_K\le\theta<1\) by (1). For full K-digit blocks, q good mirrored pairs suffice for \(\varepsilon_N=\theta^q\) in (2)–(6); leftover short or bad blocks require no porosity. Positive density q≥δn gives a fixed power saving. Even fewer simultaneous good pairs can be used explicitly; merely q→∞ gives \(\varepsilon_N\to0\), so the Cauchy deletion threshold remains \(o(m)\) for \(m\asymp N\), provided \(h\ge C m\theta^q+C\log N\). If q is time-dependent, use \(\varepsilon_{N,j}\) separately and replace \(\ell\varepsilon_N\) in (4)–(5) by \(\sum_{j\in E}\varepsilon_{N,j}\). These statements require no simultaneous porosity in the unspecified blocks.

**Both crossed Fourier legs and fixed prescriptions.** Both cross directions can be marked at the same bare substep: input s in X', input d in X, output s' in Y, output d' in Y', where each mirrored pair of sets obtains a Fourier bound \(\varepsilon_N,\varepsilon'_N\). The tensor decomposition in §1 gives operator bound \(\varepsilon_N\varepsilon'_N\) for that rectangular block. Further jointly correlated input/output diagonal restrictions supported inside that rectangle only reduce the block norm (left and right projections). This does not include an arbitrary correlated condition between input and output labels that is not a pair of projections.

If a fixed prescribed family of r bare dates is required to meet their corresponding gates, replace each exact bare factor by its restricted block \(E_j\) at those dates and retain the full actual J and other bare factors. Its signed trace-square subtotal \(T_{m,\mathrm{gate}}\) has the immediate bound
\[
                  |T_{m,\mathrm{gate}}|
                         \le N^2\prod_{j=1}^r\varepsilon_{N,j}.
\]
Hence for any predetermined such family for each of O(N) canonical clocks, r fixed full-porous gates of uniform exponent \(\beta\) give normalized total \(O(N(CN^{-\beta})^r)=o(1)\) when rβ>1. For the intermittent-block version it suffices that the sum of simultaneous good-block counts over the prescribed gates exceed \((1+\delta)\log N/|\log\theta|\) for a fixed δ>0. The scalar U version has trace bound \(N\prod \varepsilon_{N,j}\), and its own squared high-band contribution is o(1) if rβ>1/2, but this alone does not bound cross terms with an unbounded remainder. Equation (5), as opposed to this fixed prescribed product, already handles the exact once-counted tail over arbitrary positions of gate occurrences as specified by its marker polynomial.

All these are actual native **substep** apertures and complex signed path sums. The known displacement-only diffuse recurrence complement does not force these apertures; in fact the bare tensor decomposition shows the block between any two nonempty displacement-only masks can have norm exactly one. No assumption of complete coverage is made.


**Why averaging translated porous apertures does not automatically cover the residual.** For nonempty X,Y let \(x=|X|/N,\ y=|Y|/N\), and \(\epsilon=\|\mathbf1_Y F_c\mathbf1_X\|\). A coordinate vector at any point of X has output norm \(\sqrt y\), and applying the same argument to the adjoint gives \(\epsilon\ge\sqrt x\). Thus \(xy\le\epsilon^4\). For independent uniformly translated X and Y at each date, any fixed path has marked-event probability exactly xy, and its expected number of events on m dates is \(mxy\le m\epsilon^4\). This is parametrically smaller than the \(O(m\epsilon+\log N)\) threshold furnished by the Cauchy norm method; indeed by Markov's inequality the probability of reaching a fixed positive multiple of \(m\epsilon\) is at most a constant times \(\epsilon^3\). Translation averaging alone therefore cannot force typical fixed histories into this deletion regime. This is only an obstruction to that covering tactic, not a signed lower bound on the remaining histories.


## 6. Adaptivity on one side and general primitive linear polarizations with p-adic degeneracy depth

These exact extensions come from the independently audited companion argument. In the two-coordinate crossed bare kernel write \(x=(s,d)^T,y=(s',d')^T,\ J_0=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)\); after removing diagonal chirps the Fourier phase is \(c y^T J_0 x\), c a unit (J_0 is the coordinate swap, distinct from the kick J).

**One-sided adaptive fibres.** The input mask may be \(d\in X(s)\) with an arbitrary L-porous fibre for each s, if the output \(s'\in Y\) is a fixed L-porous set independent of d'. Perform the Fourier d→s' at each s with the fixed output Y, apply FUP in each fibre and sum the squared norms. Then Fourier-transform s→d' separately at each s'; it is unitary and preserves the s' restriction. Input/output chirps commute with these diagonal masks. Dually a fixed input X and arbitrary L-porous output fibres \(Y(d')\) are handled in the reverse leg order. Uniform incomplete mirrored-block assumptions can replace full porosity in each such fibre, using (7). Unrestricted two-sided adaptivity is not valid: both masks \(d=s\) and \(s'=-d'\) have singleton (therefore porous) fibres, but the normalized vector constant on the input line after cancelling input chirp transforms exactly to the normalized constant vector on the output line, by the finite sum \(\sum_s e(c(s'+d')s/N)\). Thus the block norm can be one.

**Arbitrary primitive linear forms.** Let the input mask be \(l x\in X\), output \(k y\in Y\) with fixed L-porous X,Y and primitive row covectors l,k over \(G_n\) (each has a unit entry). Define
\[
                   v=\min(n,v_{41}(kJ_0l^T)),
\]
with v=n if this pairing vanishes modulo \(41^n\). Then uniformly over all such covectors and masks,
\[
                \|P_{k,Y}\operatorname{Ad}M_N P_{l,X}\|
                     \le \min(1,C\,41^{-\beta(n-v)}).      \tag{8}
\]
For proof choose an invertible \(A_0\in GL_2(G_n)\) with second row l, using its unit entry. Set \(\widetilde x=A_0x,\ \widetilde y=J_0 A_0^{-T}J_0 y\). They are exact coordinate permutations preserving the phase \(\widetilde y^T J_0\widetilde x=y^T J_0 x\). Input mask is now \(\widetilde d\in X\); output mask becomes \(a\widetilde s'+b\widetilde d'\in Y\) with \(a=kJ_0l^T\). The case v=n is trivial by unitary norm. Otherwise write \(a=41^v u\) with u unit at depth n-v. First Fourier-transform \(\widetilde s\to\widetilde d'\) freely; the fixed mask X commutes with this leg. Freeze \(\widetilde d'\). The output restriction in \(\widetilde s'\) depends only on its low \(n-v\) digits \(\eta\), and is
\[
       \widetilde s'=\eta+41^{n-v}z,\quad z\in G_v,\qquad
       \eta\in Y_{\widetilde d'}=
          \{\eta\bmod41^{n-v}:b\widetilde d'+41^v u\eta\in Y\}.
\]
This latter set is empty or L-porous at depth n-v: it is a quotient fibre over the corresponding low v digits of Y, followed by a unit affine relabeling, both preserving the relevant descendants. Likewise decompose \(\widetilde d=r+41^v b'\) with \(r\in G_v,\ b'\in G_{n-v}\); the input fibres \(f_r(b')\) have L-porous support \(X_r\) at depth n-v. The exact Fourier factorization in the restricted leg is
\[
 (F_{c,n}f)(\eta+41^{n-v}z)
   =41^{-v/2}\sum_{r\in G_v}
     e(c r z/41^v)e(c r\eta/41^n)(F_{c,n-v}f_r)(\eta).
\]
(The sign depends on Fourier convention and is immaterial.) For each allowed \(\eta\) the high digits z are completely unrestricted. Parseval in z removes their sum and gives exactly \(\sum_r\|\mathbf1_{Y_{\widetilde d'}}F_{c,n-v}f_r\|^2\) for the restricted squared norm. Apply finite FUP at depth n-v to each term, sum r and then the frozen output \(\widetilde d'\), proving (8). This also works when n-v<L (the stated porosity condition there is vacuous), and at v=0 the high group is trivial.

The angle depth v can depend arbitrarily on N and the date. In particular if \(v\le(1-\delta)n\), contraction has fixed power \(N^{-\beta\delta}\); if \(n-v\to\infty\) it still tends to zero. Use \(\varepsilon_{N,j}=\min(1,C41^{-\beta(n-v_j)})\) in the actual bare-substep marked Cauchy bound with \(\sum_j\varepsilon_{N,j}\), or multiply these factors for fixed prescribed gates. Kick transport remains exactly as before. This extension concerns fixed masks of two specified linear forms, not unrestricted two-sided adaptive fibres, and does not assert that the full diffuse residual obeys any such conditions.


## 7. Arbitrary actual interaction-picture return lags: Pell-depth FUP and averaged high-clock porous correlations

**New lag extension, beyond a single bare interface.** For every positive integer r, write the exact literal evolution as
\[
 U_N^r=K_{N,r}M_N^r,\qquad
 K_{N,r}=U_N^r M_N^{-r}
       =K_N\,(M_N K_N M_N^{-1})\cdots
              (M_N^{r-1}K_NM_N^{-(r-1)}).
\]
Thus \(K_{N,r}\) is the actual interaction-picture sequence of all r literal nonlinear kicks. No small-coupling expansion or long-time semiclassical approximation is made. Put \(J_r=\operatorname{Ad}K_{N,r}\), \(Q^r=J_r\operatorname{Ad}M_N^r\). The relevant bare arithmetic depth is
\[
 v_r=\min\{n,v_{41}((L^r)_{12})\}
     =\begin{cases}0,&5\nmid r,\\ \min(n,1+v_{41}(r)),&5\mid r.\end{cases}  \tag{9}
\]
Here L is the fixed literal bare map (sign change to its inverse does not affect these valuations). The mod41 eigenvalues \(-4,10\) have exact order5 and the off-diagonal of L^r modulo41 vanishes exactly when their r-th powers agree, i.e. iff5|r; this follows by diagonalization over the split field with nonzero off-diagonal. For \(r=5\cdot41^t u\), \(41\nmid u\), use the explicit \(L^5-I=41B_0\), \(B_0=(82,-116;-58,82)\): binomial lifting gives \(L^r-I=41^{1+t}B_r\) with \(B_r\equiv uB_0\bmod41\). In particular the normalized off-diagonal is a unit, proving (9).

We claim for any fixed L-porous sets X,Y of the physical coordinate residues,
\[
 \|P_Y M_N^rP_X\|\le\epsilon_r:=\min(1,C41^{-\beta(n-v_r)}),\qquad
 \|P_Y^s\,\operatorname{Ad}M_N^rP_X^d\|\le\epsilon_r,          \tag{10}
\]
as well as the reversed cross direction. Therefore the two native transported forms \((K_{N,r}P_YK_{N,r}^*)U_N^rP_X\), \((J_rP_Y^sJ_r^*)Q^rP_X^d\) obey exactly the same norm bound. The constants are fixed p,L FUP constants and independent of r,n. This includes r comparable to N or much larger.

To prove (10), if \(v_r=0\) the exact metaplectic kernel of \(L^r\) is the unit chirped Fourier form, as for r=1, and §1 applies. If \(v_r=n\), use the trivial norm bound1. In the intermediate case write \(L^r=(a,b;c,d_0)\) in position-momentum coordinates. Since b is nonunit, a is a unit by \(ad_0-bc=1\). Its exact factorization is
\[
 L^r=\begin{pmatrix}1&0\\c/a&1\end{pmatrix}
       \begin{pmatrix}a&0\\0&a^{-1}\end{pmatrix}
       \begin{pmatrix}1&b/a\\0&1\end{pmatrix}.
\]
The corresponding finite metaplectic factors are, up to irrelevant common unit scalar, a diagonal position chirp, a unit coordinate dilation, and a Fourier-conjugated diagonal quadratic phase. This follows directly from finite Weyl covariance for those three elementary matrices and uniqueness up to scalar of an intertwiner on the irreducible finite Heisenberg representation. In particular the last upper shear, with \(\rho=b/a=41^v u\) (\(v=v_r\), u unit modulo \(41^{n-v}\)), has exact position kernel, up to consistent sign convention,
\[
 T_\rho(x,y)=N^{-1}\sum_{\xi\in G_n}
                 e\big((\rho \xi^2/2+\xi(x-y))/N\big).
\]
Split \(\xi=\xi_0+41^{n-v}t\), with \(\xi_0\in G_{n-v},t\in G_v\). Every t-dependent quadratic term is integral since \(\rho=41^v u\); the linear t sum vanishes unless \(x\equiv y\bmod41^v\). Within one fixed residue coset write \(x=r_0+41^v x',y=r_0+41^v y'\). Completing the square in the remaining unit quadratic Gauss sum gives exactly
\[
 T_\rho(x,y)=\gamma_u\,41^{-(n-v)/2}
                 e\big(-(x'-y')^2/(2u\,41^{n-v})\big),
       \qquad |\gamma_u|=1,
\]
with the inverse of \(2u\) understood modulo \(41^{n-v}\). Thus, up to diagonal chirps, each coset block is an exact unit-scaled Fourier transform at depth n-v; its cross coefficient is the unit \(u^{-1}\). The cosets are carried by scalar unit dilation bijectively to output cosets, and any X/Y restriction becomes an L-porous quotient fibre (or empty), up to unit-affine relabeling. This establishes the scalar bound by taking the supremum over the coset blocks. There is no loss from the number of blocks.

For the pair operator the same coset blocks appear separately for each of the two coordinate labels, and the pair propagator is the tensor product of the scalar block and its conjugate. Fix low coset representatives \(r_+,r_-\). The quotient coordinate center and difference agree with the original ones up to fixed affine representatives:
\[
 s=(r_++r_-)/2+41^v (x'_++x'_-)/2,\qquad
 d=r_+-r_-+41^v(x'_+-x'_-).
\]
The divisions by2 are exact modular operations in the appropriate odd torus; choosing any low representatives only adds a fixed quotient translation. Dilation acts by a unit on both s and d, again preserving corresponding fibres. The tensor quotient Fourier phase is the same crossed phase as in §1, now at depth n-v with unit coefficient \(u^{-1}\). Its input difference and output center restrictions give precisely the one-dimensional restricted Fourier norm on the two quotient porous fibres; the other quotient coordinate is unrestricted. Each pair block is orthogonal to the others, except for their exact bijective dilation permutation, so taking their supremum proves the second bound in (10).

**Averaged actual high-clock bound.** The exponent in (1) may be decreased, so fix \(0<\beta<1/2\). For any fixed compact band \([aN,bN]\subset(0,\infty)\), there are at most \(C_b N\,41^{-(k-1)}+1\) integers r in it with \(v_r\ge k\) (k≥1), by (9) and divisibility by \(5\cdot41^{k-1}\). Consequently for j=1,2,
\[
 \frac1N \sum_{aN\le r\le bN}\epsilon_r^j
 \le C_b N^{-j\beta}
       \left(1+\sum_{k=1}^n 41^{j\beta k}
              (41^{-k}+N^{-1})\right)
 \le C'_b N^{-j\beta}.                                   \tag{11}
\]
The first estimate simply groups by depth and upper-bounds the count of depth exactly k by that of depth≥k. The geometric series converges since \(j\beta<1\), including the \(N^{-1}\) finite-sum part bounded by \(C N^{j\beta-1}\). This gives quantitative averaged high-clock suppression of the **actual cross-polarization interaction-picture correlation operators** in (10), even if the porous masks are chosen arbitrarily and separately at each r. In particular normalized matrix-element correlations against arbitrary unit vectors average in absolute value at most \(C N^{-\beta}\). It is not a bound on unmarked native traces or on fixed untransported apertures at those lags.

For any normalized eigenvector \(\psi\) of the actual \(U_N\), and any normalized Hilbert–Schmidt eigenoperator \(v\) of Q, the same exact projection argument as (6) proves at each r:
\[
 \|P_X\psi\|^2+\|P_Y K_{N,r}^*\psi\|^2\le1+\epsilon_r,\qquad
 \|P_X^d v\|^2+\|P_Y^s J_r^* v\|^2\le1+\epsilon_r .
\]
Thus the averaged excess over 1 of the two readout concentrations on any high band is at most \(C N^{-\beta}\), even for time-dependent masks. This is a dynamic multiscale eigenstate/eigenoperator uncertainty statement at literal long return lags, using the full interaction-picture transport.

**Sparse observation products.** For any decomposition \(m=r_1+\cdots+r_\ell\) into positive integer lags, expand the true trace \( \operatorname{Tr}Q^m=\operatorname{Tr}\prod_j(J_{r_j}\operatorname{Ad}M_N^{r_j})\) using these exact two-factor blocks. As before mark the bare part of each specified block by adding \((t-1)P_Y^s\operatorname{Ad}M_N^{r_j}P_X^d\), keeping \(J_{r_j}\) intact. The signed coefficient and Cauchy assertions are identical, with the upper bound \(\epsilon_{r_j}\) in (10) and threshold \(h\log2\ge6\sum_j \epsilon_{r_j}+8\log N\). Predetermined gate families instead multiply their contraction factors. This handles arbitrary sparse observation intervals, including macroscopic lags, but the exact interaction-picture interface for r>1 must not be confused with the interior physical bare/kick dates of the individual r-step block. No relation between these introduced exact crossed apertures and the unknown unrestricted diffuse signed sector has been proved.



## 8. Many-time transported eigenstate and arbitrary-state delocalization

The Pell-depth overlap bound has a stronger consequence than the two-projector uncertainty of §7: every state has a reciprocal-power **average** porous concentration across arbitrarily many specified successive return dates, for arbitrary distinct porous masks. This is an operator-norm frame estimate, not an average over quantum states or over independent random masks.

Fix any contiguous interval \(I\subset\mathbb Z_{\ge0}\) of H positive or zero return integers, and choose arbitrary L-porous scalar coordinate masks \(X_r\subset G_n\) for each \(r\in I\). Let
\[
        S_r=M_N^{-r}P_{X_r}M_N^r .
\]
These are genuine orthogonal projections of the same scalar quantum Hilbert space. For \(r\ne s\),
\[
 \|S_rS_s\|=\|P_{X_r} M_N^{r-s}P_{X_s}\|
       \le\epsilon_{|r-s|},
\]
where using the adjoint handles negative r−s. Here (9)–(10) apply to every lag, including the actual finite period exceptions. Define \(W:\mathcal H_N\to\bigoplus_{r\in I}\operatorname{Ran}S_r\) by \(Wf=(S_rf)_r\). Then \(W^*W=\sum_r S_r\), and \(WW^*\) has identity diagonal blocks and off-diagonal block norms bounded by the above overlaps. The ordinary block-Schur bound (apply each block norm to the vector of component norms, then scalar symmetric row-sum estimate) gives
\[
  \left\|\sum_{r\in I} S_r\right\|
      \le1+\sup_{r\in I}\sum_{s\in I,s\ne r}\epsilon_{|r-s|}
      \le1+2\sum_{h=1}^{H-1}\epsilon_h.                       \tag{12}
\]
For arbitrary H≥1, the number of h∈[1,H] with \(v_h\ge k\) is at most \(H/(5\cdot41^{k-1})\) for k≥1, by the exact Pell divisibility formula (9). There is no +1 error here since the interval begins at 1. Thus for \(0<\beta<1\),
\[
 \sum_{h=1}^{H}\epsilon_h
 \le C H N^{-\beta}\left(1+\sum_{k=1}^n
                              41^{\beta k}41^{-(k-1)}/5\right)
 \le C' H N^{-\beta}.
\]
This holds uniformly for every H, no matter where I starts, since the arithmetic count is on the differences h. In particular
\[
 \boxed{\quad
 \frac1H\sum_{r\in I}\|P_{X_r}M_N^r f\|^2
                    \le (H^{-1}+C N^{-\beta})\|f\|^2
                     \quad\text{for every }f. \quad}         \tag{13}
\]
For an arbitrary sparse set of r, the row-sum form (12) without replacing by a consecutive interval remains valid, and gives explicit control in terms of the valuation distribution of the differences. If H=o(\(N^\beta\)), the upper frame bound is \(1+o(1)\), i.e. the different porous-time subspaces are almost orthogonal in this summed norm.

Now interpret (13) in the **actual** physical unitary. The previous exact factorization gives \(K_{N,r}^*U_N^r=M_N^r\) (define \(K_{N,0}=I\)). Therefore for every initial quantum state f of unit norm,
\[
 \frac1H\sum_{r\in I}
   \left\langle U_N^rf,\,
           K_{N,r} P_{X_r}K_{N,r}^* U_N^rf\right\rangle
                \le H^{-1}+C N^{-\beta}.                    \tag{14}
\]
In particular if f is an actual eigenvector, all \(U_N^r\) factors can be removed from these expectations (scalar eigenphases cancel), giving simultaneous average concentration in the entire family of transported porous coordinate apertures. On any band of H comparable to N (e.g. the canonical band), the right side is \(O(N^{-\beta})\). This is a genuine uniform nonconcentration result for every physical eigenstate in *many* \(r\)-transported frames, much stronger than the previous two-readout bound \(1+\epsilon_r\). The transport is exactly the full interaction-picture kick sequence, not an unaltered position readout after the kick. Also, as a bare consequence, if f is an eigenstate of \(M_N\) itself and all \(X_r=X\) are fixed, (13) implies \(\|P_X f\|^2\le C N^{-\beta}\), by choosing H≥N (or letting H increase). Uniformity includes all bare spectral degeneracies, and is consistent with arithmetic scars on p-adic cosets because those are not uniformly porous.

**Pair version.** The same bound applies to an arbitrary Hilbert–Schmidt pair state and hence every eigenoperator of the actual \(Q=\operatorname{Ad}U_N\). One simple family of masks selects one of the two physical branch coordinates in an arbitrary porous set (use the same branch for every r), leaving the other branch completely unrestricted. Then for \(B_r=(\operatorname{Ad} M_N)^r=M_N^r\otimes\overline {M_N^r}\) the overlap of its time-conjugated projections is exactly the scalar restricted Fourier overlap in (10) tensored with the other full unitary, so the same row-Schur proof works.

More generally allow any fixed L-porous masks of primitive linear forms \(l_r(s,d)\), provided \(l_rJ_0l_s^T\) is a 41-adic unit for every distinct pair r,s. A single fixed oblique covector with both components units satisfies this condition, since \(lJ_0l^T=2l_1l_2\) is a unit; pure center or pure difference does not. To see the resulting overlap bound, apply §7's orthogonal low-coset blocks of \(\operatorname{Ad}M_N^{r-s}\): in the quotient pair coordinate of depth \(n-v_{|r-s|}\), the two masks are fixed porous quotient fibres of the same primitive linear forms. The output coordinate dilation only multiplies its covector by a unit, so the angle pairing remains a unit. The arbitrary-linear estimate §6 at that depth gives exactly \(\epsilon_{|r-s|}\). This establishes the same frame overlaps and hence (12)–(14) on the pair space, now with \(J_r=\operatorname{Ad}K_{N,r}\) and the selected linear-form masks. At nonunit angle depth w, the same argument gives the factor \(C41^{-\beta\max(0,n-v_{|r-s|}-w)}\); no small average is claimed if many such depths are large.

This many-time argument controls native transported state/readout concentration, not the absolute value of the literal quantum trace. It does not force the remaining displacement-only signed trajectory complement to meet these gates, and its strong operator frame bound is not a probability on signed cyclic path terms. Any transfer to the full BGS statistic requires a separate mechanism relating the remaining observable to these transported projections.
