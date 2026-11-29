# Finite second-return certificate at the literal Pell dimension \(u_{207}\)

2026-11-29 UTC. The geometric [spherical transfer](pell_two_return_spherical_transfer_20261129.md) takes two numerical inputs. This certificate closes those two finite inputs at the literal coupling tau=10^-80, r=207 and R=414. It uses the exact signed ordered-product replay and an a priori error budget for the binary64 Weyl replay. The resulting finite inequality is |tr_N U_N^414| < 0.689061. Here tr_N is normalized by N, and this is a statement only at N=u_207. The proof gives no bound over the fixed-coupling Pell tower.

## Exact correspondence and order error

The pinned quantization uses T_N(l,k)=e_N(k(j+2^{-1}l)) times the periodic shift, W_N(l,k)=(-1)^(lk)T_N(l,k), and U=exp(i tau N A) M. The product law of T is e_N(2^{-1}det(w,w')) times T of the sum. The literal kick coefficients in the raw T basis are Gaussian integers over 4000. For k from -9 to 9 put R_0=4, R_±1=2, R_±6=R_±8=-1, R_±7=-2, otherwise zero. At l=0 the numerators are 2000*1_(|k|=7)+100R_k-400*1_(k=0) and -5(R_(k-1)-R_(k+1)). At l=±1 they are -3R_k and -4lR_k. The translation of r(q+1/2) and the correction W to T each contribute (-1)^k at l=±1, so they cancel. These are the coefficients in both replay inputs.

With P=[[1,2],[1,1]], S=P², the Pell relation S^r-I=2N P^r gives exact scalar M^r=rho I by the bare Weyl covariance and irreducibility. Put B=sum_(j<r) M^j A M^(-j) and t=N tau. Writing \(A_j=M^jAM^{-j}\), one has \(\rho^{-1}U^r=e^{itA_0}\cdots e^{itA_{r-1}}\). For self-adjoint \(X,Y\), differentiate \(e^{i(t-u)(X+Y)}e^{iuX}e^{iuY}\) and integrate twice to obtain \(\|e^{itX}e^{itY}-e^{it(X+Y)}\|_{2,N}\le t^2\|[X,Y]\|_{2,N}/2\). Apply this at each node splitting a consecutive interval of times into two halves; the norm is unchanged by unitary factors. Each unordered time pair is counted at exactly one node. For the centered lag determinant D the signed multiplier in a node is 2i(-1)^D sin(pi D/N). This sign agrees with the raw T law above. Retain circular lags \(94\le |j-i|\le103\), with differences centered
modulo 207. They occur only at the root interval and its two children.
The replay groups retained terms by output Weyl residue and adds signed
Gaussian integers on the grid \(1/(4000^2\,10^{12})\). It verifies the
period and assigns the shift in each output orbit before computing its
squared coefficient norm. This is orthogonal summation over Weyl labels,
not a triangle bound on the retained signed sum.

For the multiplier at a retained pair, write \(Q=10^{12}\), take
\(p=3141592653589793/10^{15}\), and evaluate the sine polynomial through
degree 17 at \(\lfloor Qp|D|/N\rfloor/Q\), rounding each positive term
magnitude down to its \(1/Q\) grid before applying its sign. The exact
Machin bracket in the replay gives \(|p-\pi|<10^{-15}\); the argument is
less than \(8/5\), so the sine remainder is at most
\((8/5)^{19}/19!<1/Q\). Including quantization of the argument, the
alternating terms and the factor two, the multiplier error is
less than \(24/Q\). Summed over the tree the normalized norm error is at
most \((24/Q)\binom{r}{2}(1.151)^2\), using the replay's upward rational
bound on the sum of the input coefficient moduli. For each omitted
positive circular distance \(d=1,\ldots,93\) there are \(r\) unordered
pairs with that distance. Conjugation and swapping children preserve
the commutator norm, and each omitted Weyl multiplier is bounded by
\(44|D|/(7N)\). The replay sums that bound over input pairs and omitted
lags, with exact upward coefficient moduli. The signed-order transcript
was independently rerun. Its sum of per-node retained squares is verified node by node, with 1,779,622, 41,584 and 50,648 nonzero outputs. The exact upward rational bound on the first product error is 0.053658198031. This is floor-plus-one integer rounding at denominator 10^12 in the transcript. The two-factor unitary telescope gives ||rho^-2 U^(2r)-exp(2itB)||_2 < 0.107316396062. [Exact signed order replay](../../computations/verification/pell_u207_signed_order_replay.cjs) [Pinned specification](fixed_map_path_model.md)

## Exact moment identities behind the floating replay

For each W^j=T_N(0,j 2^200) put D_x=1-e_N(det((0,j 2^200),x)). The vector of first commutator coefficients is b_x D_x up to a harmless unitary factor. With p=e_N(2^{-1}det(x,y)), the two ordered distinct pairs giving x+y together contribute
  b_x b_y [2 Re(p) D_x D_y + 2i Im(p)(D_y-D_x)].
It follows by expanding [B,[B,W^j]] and using conjugation by W^j. The diagonal pair has p=1 and contributes only b_x²D_x². The code's cr and ci are exactly these two real components. The script groups the 32 literal modes into 30 length-207 input orbits. Within one orbit, lags 0 to 103 enumerate each unordered pair exactly once since r is odd. For distinct orbits all lags 0 to 206 are used. Output orbit labels and offsets use BigInt throughout. Each row contributes r/L times to every output slot of its orbit of period L, so the printed maxTerms is an exact count for the worst slot. Weyl orthogonality gives the second and fourth moments as the corresponding squared norms times s² and s⁴, s=2t. The normalized Fejer average has weights 2(33-j)/(33*32) summing to one.

The Fejer test annihilates the position diagonal and has operator norm at most one on the normalized Hilbert–Schmidt space. For the self-adjoint commutator generator s ad_B it gives a lower bound (32/33)(0.379 m2-(113/6250)m4) for the squared off-diagonal norm of E=exp(2itB). This is the scalar inequality 1-cos x >= 0.379 x²-(113/6250)x⁴. Outside x²<=21 the lower bound is negative. Inside, subtract the right side from the lower Taylor polynomial for 1-cos x ending at degree 20. Divide by x² and use degree-nine Bernstein coefficients on the 336 rational subintervals of length 1/16. The exact BigInt comparison was rerun separately. Its minimum numerator is 584313608559346472731835105280000, normalized by 4213131374386929815317905408000000000. [Moment and Bernstein program](../../computations/verification/pell_u207_weyl_replay.cjs)

## Binary64 error budget

Take u=2^-53. The code uses binary64 basic arithmetic and 17 Taylor recurrences, without implementation-dependent library sin or cos. Let gamma_j=ju/(1-ju). All small integral coefficient products and denominators in the program's input are exact binary64 integers. The centered ratio n/N has absolute value at most 1/2. The two BigInt conversions, division and multiplication by the displayed 2*pi approximation perturb the argument by less than 10^-14. The estimate of pi follows from the exact Machin bracket in the signed-order replay. Its argument has absolute value below 3.15. Taylor series truncation costs less than 10^-22 in each component, as seen from 3.15^36/36! and 3.15^37/37!. The roundoff from the recurrences is below gamma_80*exp(3.15). Each term uses at most 51 accumulated factors from the squared argument, multiplications and divisions, and the final sum contributes at most 17 more. Subnormals can be bounded by adding 2^-1074 per operation in this estimate, with amplification at most 20^100 in the phase recurrences. Together each trigonometric component is accurate within 10^-12.

For a distinct pair, |D_x| and |D_y| are at most 2, and |D_y-D_x| is at most 2. The vector errors in D_x,D_y are below 2*10^-12, including the subtraction. The errors in the factors 2 Re(p), 2 Im(p) are each at most 2*10^-12. Expanding the two products gives below 4*10^-11 error before multiplication by b_x b_y. The exact pair term is bounded by 16|b_x b_y|. The basic products and sums shown as cr, ci and the subsequent complex multiplication have at most 12 elementary operations each with absolute input bounded above by 4 after factoring out the scalar coefficients. Their rounding, together with the final coefficient divisions, fits within the conservative total 10^-10 |b_x b_y| per term. The diagonal case, where p is exactly one, is smaller. Any subnormal term external to the phase recurrence is negligible on this budget, even allowing all fewer than 10^10 component operations.

Each output slot has at most 3,105 contributions. The total three effects per probe are coefficient evaluation, sample accumulation, and square summation. Before squaring, the coefficient vector error has counting l2 norm below 7*10^-6, by bounding with its l1 norm
  (10^-10+17 gamma_3105) (sum_x |b_x|)^2 < 7*10^-6.
The sum of |b_x| is bounded by 207*1.151<239 by the exact upward coefficient mass bound in the signed-order replay. The vector form of the componentwise accumulation bound follows by applying the triangle inequality to the two-vector of total absolute components.

After squaring, each probe has 19,108,999 nonnegative addition terms. Relative error, including squares, the 32 probe weights, t=N/10^80 and final scaling, is below 3*10^-9. The computed fourth weighted moment is below 46. Thus the norm of the stored vector after exact weighting and scaling by exact s² is below 7. Its perturbation norm is below 0.172² * 7*10^-6. Squaring this difference gives a fourth-moment error below
  46*3*10^-9/(1-3*10^-9) + 14*0.172²*7*10^-6 + (0.172²*7*10^-6)^2 < 3.1*10^-6.
This uses the actual bounded replay norm, avoiding the much larger worst-case sum of all signed coefficients. For the second moment, the computed squared entries use the squared norms of b_x and D_x, with b's numerator squares exact. The D_x vector perturbation costs at most 2*10^-12*239*0.172 before squaring. The rounded sums have only 6,210 terms per probe and negligible relative rounding under 10^-11. This yields second moment error below 10^-8. [ECMAScript binary64 model](https://262.ecma-international.org/13.0/index.html#sec-ecmascript-language-types-number-type)

## Outward rational conclusion

The published replay midpoints are 3.9078439282676176 and 45.9251526059419. The proved budgets give m2>3.90784390 and m4<45.925156. Use L=(32/33)(0.379*3.90784390-(113/6250)*45.925156) and d=0.107316396062. Exact cross multiplication verifies the outward square root bounds 0.79437172 < sqrt(L), sqrt(1-L) < 0.60743195, and sqrt(1-d²/4) < 0.99855937. The spherical lemma's lower bound on ||PV|| is therefore greater than the rational
  (1-d²/2)*0.79437172 - d*0.99855937*0.60743195.
Its square is greater than 1-0.689061² by exact integer cross multiplication. This gives the announced trace bound. A second rational check with pi<22/7 shows that more than 15.546 percent of the original phases are outside radius-16/N arcs in turns of every rotated 414-point grid. A folded fraction f would otherwise force |tr_N U_N^414| >= f(1+cos(2*pi*414*16/N))-1. [Spherical transfer lemma](pell_two_return_spherical_transfer_20261129.md)

The exact ordering transcript and the complete Weyl and Bernstein program were independently rerun in this audit. The Weyl run confirmed 93,165 templates, 92,315 output orbits, 19,108,999 output labels, and at most 3,105 terms per slot. Both reported midpoints and the exact Bernstein minimum were reproduced. The ordering run separately reproduced all three integers and the upper bound 0.053658198031. The [execution receipt](../../evidence/research/20261129_u207_certificate/README.md) states what each check covers.

## Explicit normalization of the Fejér inequality

For a normalized Hilbert–Schmidt unitary E and a diagonal unitary W,
write M_j = Re tr_N(W^{-j} E W^j E^*). In the position basis M_j is
the sum of E's squared entry masses times cos(j times the difference of
the corresponding W eigenangles). Let K=33. The multiplier
(2/K^2) sum_{1<=j<K}(K-j)(1-cos(jx))
is 1-|sum_{j=0}^{K-1}exp(ijx)/K|^2. It lies in [0,1] and vanishes at
zero, so averaging 1-M_j with these weights lower bounds the
off-diagonal norm squared. The weights sum to (K-1)/K, explaining the
prefactor 32/33 when the quadratic and quartic moments are normalized
to weights summing to one. Moreover Re tr_N(W^{-j} E W^j E^*)
is the cosine quadratic form of s ad_B at W^j (the sign is irrelevant).
Thus the scalar Bernstein inequality applies directly, without any
matrix logarithm, interpolation or assumption about spectral gaps.

The tighter exact arithmetic in the [exact outer checker](../../computations/verification/pell_u207_spherical_rounding.py) gives the
off-grid fraction greater than 0.15546949 for the same trace bound.
