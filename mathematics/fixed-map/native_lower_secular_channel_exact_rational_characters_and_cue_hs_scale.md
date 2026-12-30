# The actual lower secular channel is an exact sum of irreducible mixed-hook characters; its natural CUE Hilbert–Schmidt scale is N^(3/2)

Keep the original literal physical U_N, zero characteristic, tau=10^-80, odd tower N=41^n, and the unchanged canonical weight w. Inherit the exact anti-reciprocal secular Gram reduction `native_global_secular_gram_anti_reflection_deficit.md`: its finite lower diagonal coefficients c_{p,L}=[x^p t^L]P_N(x,t,t), p>=1, 0<=L<=N-2 (where P_N is the pole-removed finite polynomial), and the complete canonical discrepancy

  V_N-N^-1 sum_m w(m/N)
    =N^-2 sum_{p>=1} sum_{L=0}^{N-2} [w(p/N)-w((p+N-1-L)/N)] c_{p,L}.    (1)

This notation c_{p,L} is distinct from characteristic coefficients of D(z). All algebra below applies deterministically to every unitary U of dimension N (with the stated ranges). CUE enters ONLY as an exact diagnostic of the strength of sufficient coefficient budgets, not as the physical map or an inference about it.

For partitions alpha,beta of lengths adding to at most N write chi_[alpha,beta](U) for the actual irreducible rational U(N) character of highest weight

  [alpha,beta]=(alpha_1,...,alpha_len,0,...,0,-beta_len,...,-beta_1).

Define hooks H(p,r)=(p-r,1^r), 0<=r<=p-1. Then the exact complete lower channel is

  c_{p,L}=(-1)^L sum_{r+s=L, 0<=r,s<p} chi_[H(p,r), H(p,s)](U_N),       (2)

with no stable-character discrepancy or additional finite-N correction. The length condition is exactly r+s+2=L+2<=N. Thus the rational-character expression for the literal fixed-map deficit is a deterministic finite weighted signed sum of distinct mixed-hook highest weights on the actual U_N. This is equivalent to the full canonical scalar (1), not a new selected periodic orbit family. No bound on those actual characters is yet claimed.

As a diagnostic take Haar U(N) instead, without identifying it with the native U_N. Define n_{p,L}=#{r+s=L: 0<=r,s<p}. Then

  E c_{p,L}=0,
  E c_{p,L} overline{c_{q,M}} = 1_{p=q,L=M} n_{p,L}.                     (3)

In particular the lower-channel Hilbert–Schmidt budget proposed as a sufficient condition in the anti-reciprocal Gram reduction has exact CUE second moment

  E sum_{N/4<p<7N/4} sum_{L=0}^{N-2}|c_{p,L}|²
      = (119/192+o(1)) N³.                                              (4)

Thus an o(N) HS bound for these coefficients is substantially stronger than their natural CUE root-mean-square N^(3/2) scale; it is not a suitable target if one expects an L² smallness budget even for Haar. **Expectation (4) by itself does not prove that the o(N) budget fails in probability**; heavy tails are not ruled out here. In contrast the actual signed directional functional in (1), evaluated under CUE, has exact variance

  N^-4 sum_{p,L} n_{p,L}[w(p/N)-w((p+N-1-L)/N)]² = O(N^-1),              (5)

and mean zero. The difference between squared coefficient control and signed directional cancellation is therefore already rigorous in the exact reference ensemble. The actual character sum (2),(1) is the corresponding deterministic target; no Haar expectation is substituted for its values.

## 1. Self-contained finite companion/Weyl-alternant derivation (independent of Koike)

We credit the independent companion identity derivation by the parallel spectral-Gram investigator; the following includes the algebra in full so that the stable universal-character specialization of §2 is not an essential external leaf of this theorem. Only the standard Weyl alternant formula for the rational character is needed here, already used in the repository's exact native full-spark and Schur-character theorems.

Write D(u)=sum_{j=0}^N C_j u^j=det(I-uU), C_0=1, C_j=C_N overline{C_{N-j}}, and D(u)^-1=sum_{l>=0}h_l u^l; set h_l=0 for l<0. Use uppercase C_j to distinguish secular coefficients from the lower channel. Put G_{p,r}=sum_{j=0}^r C_j h_{p-j}=[u^p]D_{<=r}(u)/D(u), r=0,...,N-1, and G_{0,r}=1. For p>0 these are exactly the signed hook coefficients of F_p(T)/(1-T) because F_p(T)=sum_{j=0}^N C_j h_{p-j}T^j and its coefficients sum to zero. Therefore [x^p T^r T'^s] G(x,T,T')=G_{p,r} overline{G_{p,s}} for G=(Z-1)/A in the anti-reciprocal Gram reduction.

Use C_act=G-x Z/[(1-xT)(1-xT')]. For the lower channel r+s<=N-2 write H=N-1 and D_gap=H-r-s>0. The coefficient of the subtracted term factors exactly:

 [x^p T^r T'^s] xZ/[(1-xT)(1-xT')]
   = [sum_{a=0}^r C_{r-a} overline{h_{p-s-1-a}}]
     [sum_{b=0}^s overline{C_{s-b}} h_{p-r-1-b}].                       (6a)

Indeed expand the two geometric series in exponents a,b. The F_{p-1-a-b} coefficient at T^{r-a} is C_{r-a}h_{p-r-1-b}, and its opposite coefficient at T'^{s-b} is overline{C_{s-b}h_{p-s-1-a}}; terms of negative F degree are automatically zero by the h convention. Their product separates into the two indicated sums.

The full secular convolution at p+D_gap>0 is zero. Its complementary tail, using reciprocity C_{N-b}=C_N overline C_b, gives

 G_{p+D_gap,r+D_gap}= -C_N sum_{b=0}^s overline{C_{s-b}}h_{p-r-1-b},
 G_{p+D_gap,s+D_gap}= -C_N sum_{a=0}^r overline{C_{r-a}}h_{p-s-1-a}.

Thus (6a) equals G_{p+D_gap,r+D_gap} overline{G_{p+D_gap,s+D_gap}} exactly. The lower coefficient of C_act is consequently

 G_{p,r} overline{G_{p,s}} - G_{p+D_gap,r+D_gap} overline{G_{p+D_gap,s+D_gap}}.        (6b)

Now let C be multiplication by z in the quotient by z^N D(1/z), with basis e_i=z^i, i=0,...,H. Its eigenvalues are the unitary eigenvalues Z_i. The identity

 sum_{n>=0}(C^n e_0)_i u^n = u^i D_{<=H-i}(u)/D(u)                       (6c)

is elementary: modulo the characteristic polynomial, D(u)/(1-u z) is the degree-H polynomial sum_{i=0}^H u^i z^i D_{<=H-i}(u). Multiplying by (1-u z) telescopes to D(u)-u^N z^N D(1/z), proving (6c). Since e_j=C^j e_0 for 0<=j<=H, (C^p)_{i,j}=G_{p+j-i,H-i} for p>=0 (negative coefficient indices are zero). For distinct unitary eigenvalues, coefficient-reversal conjugation R_0 f(z)=z^H overline{f(1/overline z)} is an anti-linear involution on this quotient and intertwines multiplication by z and z^-1: evaluate the two expressions at each unit-circle root, where R_0(z f)=z^-1 R_0 f, then uniqueness of interpolation. In matrix terms C^-p=J overline{C^p} J, J the coordinate reversal. The actual native spectrum is simple by FM008; the final identity for all finite unitaries follows by continuity from simple spectra.

Choose the two distinct base monomial holes i=s and j=H-r (i<j since r+s<=N-2). Then by (6c)

 (C^-p)_{i,i}=overline{G_{p,s}},  (C^p)_{j,j}=G_{p,r},
 (C^p)_{i,j}=G_{p+D_gap,r+D_gap},
 (C^-p)_{j,i}=overline{G_{p+D_gap,s+D_gap}}.

The exact coefficient (6b) is therefore this 2x2 minor of the identity-column replacement matrix: replace base monomials z^i,z^j by remainders of z^(i-p),z^(j+p), respectively, leaving all other basis columns unchanged. At the actual unitary eigenvalues, determinant of the resulting evaluation matrix divided by base Vandermonde determinant is precisely that same 2x2 minor.

If p<=s or p<=r, one of these replacement exponents is an unreplaced base exponent strictly below i or above j, respectively, and the alternant has duplicate columns; the coefficient is zero. Otherwise the two exponents are exterior (i-p<0, j+p>=N). Moving the new low exponent to the first ascending column uses i=s swaps; moving the new high exponent to the last uses H-j=r swaps. The sign of this ordering is (-1)^(r+s). The sorted new exponents are exactly those of the Weyl alternant for signature [H(p,r), H(p,s)]: the positive hook replaces hole H-r by H-r+p and shifts its intervening positive exponents up one; the negative hook replaces hole s by s-p and shifts its intervening negative exponents down one. Equivalently, writing in decreasing order, their differences from base exponents H,H-1,...,0 are (p-r,1^r,0^(N-r-s-2),-1^s,-(p-s)). Thus (6b) is (-1)^(r+s) times precisely the true mixed-hook character from its Weyl alternant. Sum over r+s=L. The pole removal tail in P_N has both angular exponents >=N, so this is also the exact lower P_N diagonal. This proves (2) directly for simple unitary spectra, and for repeated eigenvalues by continuity of the analytic coefficient and symmetric Laurent character. In particular no essential external rational universal-character theorem is required for (2).

## 2. Independently verified alternate derivation via primary mixed-character identity and exact virtual alphabets

Use the classical rational Schur identity of Littlewood, as recorded with its length hypothesis in S. P. Albion, *Universal characters twisted by roots of unity*, arXiv:2212.07343v3 (https://arxiv.org/pdf/2212.07343), §2, equations (2.9),(2.10), printed pp.7–8 (directly checked mathematical statements and cited sources; published Algebraic Combinatorics 6 (2023), 1653–1676, DOI 10.5802/alco.320). For partitions alpha,beta and alphabets Z,Y, the rational universal character is

  rs_{alpha,beta}(Z;Y)=sum_nu (-1)^|nu| s_{alpha/nu}(Z) s_{beta/nu'}(Y).

When len(alpha)+len(beta)<=N, its specialization (Z;Z^-1) at N nonzero variables is exactly the rational highest-weight Schur function s_[alpha,beta](Z), i.e. the irreducible rational GL(N) character and its U(N) restriction. In the cited article this is (2.9) with the length condition in the preceding paragraph, and (2.10) is the universal extension; the author credits its expansion to D. E. Littlewood, *On invariant theory under restricted groups*, Philos. Trans. Roy. Soc. London Ser. A 239 (1944), 387–417 (Albion ref. [28]). Koike's classical general tensor-product framework is K. Koike, *On the decomposition of tensor products of the representations of the classical groups: By means of the universal characters*, Adv. Math. 74 (1989), 57–86, DOI 10.1016/0001-8708(89)90004-2. The alternate derivation uses exactly the stable length specialization, not an informal stable-range tensor-product assertion about |alpha|+|beta| or a supposed infinite-N equality beyond its length boundary. This independently checked primary attribution is not an essential external proof leaf after the explicit finite Weyl-alternant derivation in §1.

For completeness the generating identity needed here follows immediately by multiplying the two ordinary Schur Cauchy expansions and the dual Cauchy product. In formal symmetric-function alphabets X,Y,Z,W, ordinary Cauchy gives

  C(X,Z)=exp(sum_{m>=1} p_m(X)p_m(Z)/m)=sum_lambda s_lambda(X)s_lambda(Z).

The dual factor is E(X,Y)=exp(-sum p_m(X)p_m(Y)/m)=sum_nu (-1)^|nu|s_nu(X)s_nu'(Y). In E(X,Y) C(X,Z) C(Y,W), the coefficient of s_alpha(X)s_beta(Y), by the usual skew Cauchy/Littlewood–Richardson coproduct, is exactly rs_{alpha,beta}(Z;W). Therefore

  E(X,Y) C(X,Z) C(Y,W)=sum_{alpha,beta} s_alpha(X)s_beta(Y) rs_{alpha,beta}(Z;W).     (6)

This uses formal symmetric-function identities degree by degree, so no analytic summability or spectral genericity is assumed in the character expansion.

Take Z to be the actual N unitary eigenvalues and W=Z^-1 (conjugate on the unit circle). Use the virtual alphabets X=u(1-T), Y=v(1-T'), i.e. p_m(X)=u^m(1-T^m), p_m(Y)=v^m(1-T'^m). Then C(X,Z)=D(uT)/D(u) and C(Y,Z^-1)=overline D(vT')/overline D(v), with coefficient conjugation only. The dual factor E(X,Y) is exactly R(uv,T,T')^-1:

 exp[-sum_{m>=1} (uv)^m(1-T^m)(1-T'^m)/m]
       =(1-uv)(1-uvTT')/[(1-uvT)(1-uvT')].

Thus extraction of equal degrees u^p v^p of (6), replacing uv by x, is precisely the actual centered ratio Z(x,T,T')/R(x,T,T'). The diagonal extraction commutes with the formal multiplication by R^-1 since this latter has only equal u,v powers. It is not a rotation of individual eigenvalues or a random matrix approximation.

The exact virtual Schur specialization is

  s_alpha[1-T]=0 unless alpha is empty or a hook H(p,r),
  s_H(p,r)[1-T]=(1-T)(-T)^r.

One direct check: h_0=1,h_n=1-T for n>=1 from the complete homogeneous generating function (1-Tz)/(1-z); e_0=1,e_n=(1-T)(-T)^(n-1) for n>=1 from (1+z)/(1+Tz). If a nonempty partition has second row at least two, its first two Jacobi–Trudi rows consist entirely of the same (1-T) values and determinant zero. For a hook (a,1^r), a>=1, the standard hook Jacobi–Trudi expansion sum_{i=0}^r(-1)^i h_{a+i} e_{r-i} gives (1-T)(-T)^r by the finite geometric sum (r=0 directly). Homogeneity adds u^p. In particular no virtual alphabet signs depend on p except this explicit hook sign.

Now p=0 contributes 1. For every p>=1 both partitions are nonempty hooks and have virtual product u^p v^p (1-T)(1-T')(-T)^r(-T')^s. Divide by the common margin factor A=(1-T)(1-T') to obtain the exact formal expansion

  C_act=(Z/R-1)/A
       =sum_{p>=1} x^p sum_{0<=r,s<p}(-T)^r(-T')^s rs_{H(p,r),H(p,s)}(Z;Z^-1).  (7)

The universal finite-rank tail subtracted in the pole removal formula of the anti-reciprocal reduction has T,T' exponents at least N, hence cannot affect any coefficient on the lower diagonal L<=N-2. On putting T=T'=t, the term r+s=L in (7) has true combined lengths L+2<=N, so by the cited precise Littlewood–Koike specialization the universal character is the irreducible rational U(N) character in (2). This proves (2) at the actual fixed pin and indeed at every unitary; there is no condition on p relative to N beyond the hook bounds, because the required stable condition is on partition LENGTH, not total size. At p=1,L=0 this gives the adjoint character |Tr U|²-1, directly checking the sign and center subtraction.

## 3. Exact orthogonality diagnostic and signed directional scale

Every mixed hook indexed by an admissible (p,r,s) has a distinct nontrivial U(N) highest-weight signature. Its positive and negative parts are uniquely recoverable from that signature even when their lengths sum exactly to N; each is nonempty and their positive/negative masses both p. Hence equality of signatures implies equal p,r,s, and no such signature is the trivial character. Character orthogonality of Haar U(N) irreducibles gives inner product delta for these characters and mean zero. Applying it termwise to the exact finite sums (2) gives (3), with

  n_{p,L}=max(0,min(L,p-1)-max(0,L-p+1)+1).

The coefficients are real (conjugating exchanges r,s); using absolute-square covariance has no extra factor for conjugate pairs because the ordered highest-weight signatures are counted exactly once each. Nothing relies on independence of different characters, only their L² orthogonality.

Set t=p/N, l=L/N. The count divided by N converges with bounded O(1/N) discretization error to b(t,l)=max(0,min(l,t)-max(0,l-t)) on 1/4<=t<=7/4,0<=l<=1. For t>=1 its l integral is 1/2; for 1/2<=t<=1 it is 2t-t²-1/2; for 1/4<=t<=1/2 it is t². Riemann summation gives the constant

   integral_{1/4}^{1/2} t² dt + integral_{1/2}^{1}(2t-t²-1/2)dt
                  + integral_1^{7/4} (1/2)dt =119/192.

This proves (4). It is a statement about expectation of the *squared* HS budget (hence its root-mean-square size), not a claim about a high-probability lower bound. Establishing such a probability statement would require additional moment or concentration information not proved here.

Finally set a_{p,L}=w(p/N)-w((p+N-1-L)/N). The canonical deficit expansion (1) is a finite linear combination of mean-zero mutually L²-orthogonal c_{p,L}. Thus its exact variance is the expression in (5). More precisely

 N Var(CUE canonical deficit) ->
   integral_{1/4}^{7/4} integral_0^1 b(t,l) [w(t)-w(t+1-l)]² dl dt,

because w is fixed continuous compact supported and the finite rounding shift -1/N disappears uniformly. For this exact tent the integral equals 2008/105. To evaluate, split t at 1/4,1/2,3/4,1,5/4,3/2,7/4 and l at the active intersections of 0,1,t,2t,t-1/4,t-1/2,t-3/4 inside [0,1]; on each subcell b is linear (or zero) and each tent is 0, 16(4t-5)^2, or 16(7-4t)^2 with its respective argument. Integrating the resulting 12 nonzero polynomial subcells gives the stated rational constant. An exact polynomial-integration replay accompanies this theorem. Thus N Var -> 2008/105, strictly positive. This is an exact reference-scale contrast: the physical target is a directional signed sum of ~N² shell coefficients, each containing up to O(N) distinct rational characters; squared envelope control ignores their cancellation. Equivalently, proving the deterministic sum

  N^-2 sum_{p,r,s: r+s<=N-2; r,s<p} (-1)^(r+s)
    [w(p/N)-w((p+N-1-r-s)/N)] chi_[H(p,r),H(p,s)](U_N) ->0

would give the canonical CUE value. This supplies a precise actual representation-theoretic objective rather than a condition number surrogate. The irreducible characters are traces of the true U_N in balanced tensor-subquotient representations (positive and negative masses p), not characters of an auxiliary Haar matrix. No native estimate of the weighted sum is proved here; in particular high mixed-hook degree is generally p~N, so fixed-order design/random conjugacy statements do not estimate it at the literal distinguished pin.
