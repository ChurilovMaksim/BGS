# Actual guiding insertion comparison on both operator ideals, and rank-one first stationary correction suppression

**Native operator-norm refinement of the actual finite packet band.** Maintain TRACE765's bilateral weighted-radius packet construction and finite coefficient remainder, TRACE1493's pure-guiding polarization identity through transverse degree three, and TRACE766/1496's actual marked graph trace. This proves that the genuine finite-band pure-guiding insertion error is O(N^-2) not only in operator norm (as previously used), but also in trace-class operator norm. It yields the corresponding operator norm for its trace-dual error. Combined with the actual separated guiding-marked stationary expansion, this improves the first physical correction readout to an O(1/N) operator norm. The stationary application is explicitly conditional on the same uniform marked-transfer and complete corrected stationary hypotheses as ec2ec1a9. It is not a bound for the principal exceptional scalar or J2.

## 1. Smoothing analytic band projections on the genuine radius scale

Use the actual H_delta weighted packet Hilbert spaces of TRACE765 section D with the finite guiding tensor factor C^N and auxiliary oscillator/vertical factor. For delta2>delta1, the radius inclusion is the identity on the guiding factor tensored with the auxiliary radius inclusion. TRACE765 proves its squared HS norm O(N) by the actual Gaussian packet kernel and weighted vertical moment sums. Since the spaces and weights factor over the guiding basis, the auxiliary inclusion has HS norm O(1); two fixed positive radius gaps give an auxiliary trace norm O(1). This is a true tensor-product ideal bound, not an estimate of the identity on an infinite auxiliary space.

Choose a sufficiently small fixed positive delta. The genuine actual one-step transfer E=E_N, and its finite coefficient family A(zeta)=Σ_(j=0)^3 zeta^j E_j, map H_-delta to H_+delta uniformly for zeta in a fixed small complex disk. Moreover at epsilon=N^-1/2,

    ||E-A(epsilon)||_(H_-delta→H_+delta) <= C epsilon^4.          (1)

These are the positive-radius versions of the actual uniform transverse remainder in TRACE765 section D: its bare step gains the bilateral radius from -.02 to +.02, and in the explicit hierarchy comparison the successive radii .020,.017,.014,.011,.008,.005,.002 leave a fixed positive final radius even after the residual comparison. The actual tiny real kick loses only the stated 10^-51 radius there. Starting at H_-delta within the bilateral bare gain and ending at a chosen +delta<.002 preserves all the same gap estimates. The finite coefficient E_j have the same gained radius by the fixed Duhamel hierarchy. This is simply keeping part of the positive radius margin already present in the actual proof, not a complex-time extrapolation of the real shifted generator.

On H0 the exact E and A(zeta) resolvents are uniformly bounded on the two annulus contours |w|=1/2 and 2 by TRACE765 section F, with sufficiently small fixed zeta disk. These resolvents extend to the neighboring radius spaces with uniform bounds. To see it concretely for a bounded smoothing operator D=E or A(zeta), use on H_-delta

    R_-(w)=w^-1 I + w^-1 R_0(w) D,

where D maps H_-delta into H0, R_0 is the maintained H0 resolvent, and the result is included back into H_-delta. This is a two-sided inverse of w-D by the resolvent identity, first on the common dense domain then by bounded extension. Similarly on H_+delta use

    R_+(w)=w^-1 I + w^-1 D R_0(w),

with R_0 on H0 and D gaining the output radius. These agree with the original resolvent on the common intersections.

The outer spectral projection Π_D, given by the oriented difference of both contour integrals, has uniform smoothing H_-delta→H_+delta: rewrite R(w)=w^-1 I+w^-1 R(w)D and note the integrals of w^-1 I cancel because both contours enclose zero. The remaining smoothing expression uses D and R_+(w). Moreover the actual projection Π=Π_E and polynomial-family Π_A(epsilon) differ by O(epsilon^4) in that same smoothing norm, by the resolvent identity

    R_E(w)-R_A(w)=R_E^+(w)(E-A)R_A^-(w)

and (1), integrated around the fixed contours. The family Π_A(zeta) is holomorphic with uniform smoothing bound on a fixed disk. All of these statements take place on the actual trace packet spaces, not on a formal oscillator space.

## 2. Genuine trace-class norm insertion comparison

Let J and C be the maintained guiding-to-vacuum embedding and vacuum-to-guiding functional; their norms on the stated radii are uniformly bounded by the actual packet vacuum estimates. Define the unreduced insertion family

    K(zeta;Y)=C Π_A(zeta) (Y tensor I_aux) Π_A(zeta) J.

For finite physical Y with trace norm ||Y||_1, view the middle operator as a map H_+delta→H_-delta. It is precisely Y tensored with the fixed auxiliary radius inclusion, so its trace norm is <=C ||Y||_1 by the two-gap ideal bound of section 1. The two surrounding maps are bounded uniformly from/to the guiding Hilbert space, by the smoothing of Π_A and the bounded vacuum maps. Thus K is a holomorphic family of bounded linear maps on the finite trace class with uniformly bounded norm on the fixed zeta disk.

TRACE1493's exact pure-guiding double resolvent polarization gives, as an identity for every finite Y, the Taylor coefficient statement

    [zeta^0] K(zeta;Y)=Y,
    [zeta^j] K(zeta;Y)=0 for j=1,2,3.

This is the same polarized central-word cancellation through degree three as in the actual operator norm proof; it is an algebraic identity of the coefficient maps themselves, not merely an inequality in one norm. Hence the same coefficients vanish in the trace-ideal analytic family. Cauchy's estimate on the fixed zeta disk yields

    ||K(epsilon;Y)-Y||_1 <= C epsilon^4 ||Y||_1.

Replace both polynomial projections by the actual Π. Their gained-radius error O(epsilon^4) from section 1 multiplies the same middle tensor trace-class factor, so the estimate persists for K_actual(Y)=CΠ(Y tensor I)ΠJ. The conditioned exact band identification gives

    Ecal(Y) = K_actual(Y) (CΠJ)^-1,

with CΠJ=I+O(N^-2) in operator norm by TRACE765/1493. Right multiplication by its uniformly bounded inverse and its O(N^-2) difference from I preserve the stated trace-ideal error. Since epsilon^4=N^-2, we obtain the stronger exact estimate

    ||Ecal(Y)-Y||_1 <= C N^-2 ||Y||_1.                         (2)

The known actual operator inequality ||Ecal(Y)-Y||op<=CN^-2||Y||op is recovered independently from TRACE1493, not assumed to imply (2). The key new argument is the retained actual auxiliary radius gap on both sides of the insertion, which makes the middle identity trace class independent of the physical dimension.

By exact bilinear trace duality, the dual map satisfies both

    ||Ecal^vee(X)-X||op <= C N^-2 ||X||op,
    ||Ecal^vee(X)-X||_1 <= C N^-2 ||X||_1.                    (3)

The first follows from (2) and the second from the known operator bound. Ordinary HS interpolation or the direct Schatten ideal inequality also gives the corresponding O(N^-2) HS->HS map norm. Thus this conclusion is strictly stronger than the previously used crude HS map bound O(N^-3/2).

## 3. Actual trace-class marked target word bound

Consider the separated interior pure-guiding insertion Y and the genuine corrected marked target coefficient with a bounded analytic independent-date scalar marker F. Expand F in its fixed full-date Wiener norm, **not Y in physical operator norm**. Each monomial is an actual scalar Fourier multiplication at its prescribed physical dates, together with the same pure guiding Y. The general Fourier-labeled step M_l E_N retains a positive radius gain from H0 to a small H_+delta, with norm <=C exp(C epsilon |l|) in the actual packet estimate (real transverse displacement bounded on the positive-radius weighted packet space and genuine E smoothing). This is the same radius extraction used for the trace-class word estimate of 5d9/TRACE1521.

Because the singled-out guiding Y lies next to at least one such complete marked physical step on a clean gap, cyclically extract their product as the trace-class factor. On one orientation Y tensor I maps H_+delta to H0 via the auxiliary radius inclusion, giving trace norm <=C||Y||_1 exp(Cepsilon |l|) for that factor. On the other orientation use the corresponding negative-input radius gap; either is available from the bilateral bare gain. The other actual contiguous weighted word factors obey the unchanged fixed-strip operator-norm estimate, with the remaining Fourier labels paid by the fixed Wiener weight. Any additional fixed pure guiding insertions are bounded op factors. Thus the whole signed trace monomial costs C||Y||_1 times its fixed algebra weight, uniformly proportional clocks. Summing its F coefficients yields

    |Lambda_Y(F)| <= C ||Y||_1 ||F||_rho.                      (4)

Here Lambda_Y is exactly the corrected marked target-root readout in ec2ec1a9, with the scalar factors at their genuine chronological side of the pure guiding insertion. For arbitrary finite Y the graph-trace equality follows by its finite Weyl expansion; the exp-small vertical/inner root error is summed with Weyl coefficient l1<=N||Y||_1, harmless on the proportional corridor. The main operator estimate (4) uses the middle genuine trace-class Y directly and does not pay that extra Fourier factor. Fixed mixed local seam masks may be handled by their separate smooth cutoff/Fourier control as in the stationary transfer; the actual formal F_j coefficients considered below have the uniform fixed algebra norm on the independent date array.

This is not a trace-class bound for a contiguous nonanalytic scalar history seam or for arbitrary auxiliary insertions lacking the radius margin.

## 4. Quantitative marked first stationary correction

Under the exact uniform separated-guiding marked stationary hypotheses of 7ad83984/ec2ec1a9, use at one remote interior date an arbitrary finite trace-class guiding Y. The actual projected source band product X_i(Y) retains Ecal(Y); by (2) its trace norm is <=C||Y||_1. All other source products have bounded op norms. Their reconstructed guiding matrices are Ecal^vee(X_i) plus arbitrary inverse-power graph/inner errors. From (3) the unmarked reconstruction differences have op norm O(N^-2), and the singled-out marked one has trace norm O(N^-2)||Y||_1. The superpoly graph/inner errors may again be summed against the finite Weyl l1 of Y without difficulty.

Expand the exact complete q-sewing product. A singleton error at the marked source is paired in trace norm against bounded op factors. A singleton error at another source has op norm O(N^-2), while the remaining product contains the one marked X_i(Y) with trace norm O(||Y||_1). Multiple errors obey the same or smaller bound. Thus

    |Q(Y)-Lambda_Y(1)| <= C N^-2 ||Y||_1,                     (5)

one power better than the prior bounded-operator Y comparison. This improvement genuinely uses both ideal bounds; a mere dual of the original op estimate would not suffice for the unmarked singleton.

The actual uniform marked stationary expansion after complete contact Ward cancellation has the fixed-algebra coefficients F_1,F_2,... on the same actual shifted target date arrays, as in ec2ec1a9. Apply it termwise to the exact finite Weyl expansion of Y, with arbitrary extra stationary accuracy to absorb its finite l1. Since (4) bounds all retained higher h^j Lambda_Y(F_j), j>=2, by O(N^-2)||Y||_1, comparison with (5) gives

    |Lambda_Y(F_1)| <= C N^-1 ||Y||_1.                       (6)

This is the new genuine rank-one (trace-class) suppression of the first physical stationary correction. In particular it combines with the earlier O(1)||Y||op bound of ec2ec1a9 to give stronger operator-ideal bounds, while retaining the actual correction definition and feedback. There is no claim of corresponding higher correction suppression: the finite-band comparison remains only O(N^-2) in the actual insertion map, so after isolating the first physical stationary order this is precisely the available power.

## 5. Ordinary-reference remote weighted matrix

On a small fixed macro label box and remote proportional cut, use the actual one-terminal relative continuation and localized correction comparison of ec2ec1a9: F_1 evaluated on the genuine shifted target differs exponentially little from its ordinary-reference value, with a true analytic relative coefficient. The exact terminal chirp and amplitude are retained in the actual marked coefficient. Its error can now also be summed against arbitrary trace-class Y via (4), or by the negligible Fourier-labeled bound times N||Y||_1. Apply the fixed smooth even macro Fourier cutoff chi in that box.

The cutoff multiplier T_chi is a finite weighted sum of unitary Weyl conjugations with bounded coefficient l1, from the exact discrete characters and the absolutely summable ordinary Fourier series of chi. It is consequently uniformly bounded in both operator norm and trace norm. Thus for the genuine ordinary-reference weighted macro reconstructed matrix S_F^chi of ec2ec1a9, bilinear trace duality and (6) give

    ||S_F^chi||op <= C_chi/N.

Its trace norm is at most N times this bound, hence O(1) (or use the earlier stronger operator-norm Y test), and its ordinary HS norm at most sqrt(N) times the op bound, hence O(N^-1/2). These are genuine ideal estimates on the actual marked first-correction root reconstruction with its exact terminal mark retained. They are stronger than coefficientwise signed O(1), and require the uniform stationary comparison over this actual retained macro box, not merely over finitely many fixed interior labels.

This result is a physical rank-one/trace-class suppression of a particular first correction under complete fixed-q stationary sewing. It does not show that the principal or the independently localized exceptional scalar is represented by that suppressed correction. Adjacent growing scalar histories, higher physical corrections, literal W6 individual marked terms, native J2 and full common-origin Sine2 remain separate.
