# Two complete one-step moments suffice for the actual native score: a cubic carrier parity witness and linear fixed-physical-time inverse

**Registry:** BGS-TRACE-1778. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

**New sharpening of native-three-moment-linear-inverse.md / native-three-moment-full-adjoint-inverse.md.** The third ideal parity tensor was needed for arbitrary finite-support scores. For the specific native score, the missing sign-product bit is already detected by one **scalar entry of the true first adjoint moment at cubic physical time**. The mechanism is a single explicit extreme Fourier carrier, not generic noncollision of atom spectra. This yields exact two-moment inverse for arbitrary nonzero algebraic dimensionless coupling, and linear quantitative two-moment inverse at fixed small physical \(\tau\), including the original \(10^{-80}\). It compares scores with the common actual bare and native support. The nonlinear probe response is never assumed to preserve parity under odd-modulus wraps.

## 1. Statement

Use the exact original native support \(S\) of 32 ordinary raw Weyl carriers \(v=(k,\ell)\) (k position-frequency, \(\ell\) hop), the centered native reference coefficient vector \(g\) from TRACE-826 §1/TRACE-1609, and arbitrary centered Hermitian alternate coefficients \(h\) on this same support (zeros permitted). Common bare \(M_N\), actual \(N=41^n,n\ge1\). Retain \(L=10,M\ge1\) with \(\max(\|g\|_1,\|h\|_1)\le M\le10\) for the numerical metric conditions below, \(s=32,C=7L^2=700\), \(\kappa=\min_{\chi\ne0}\|g_\chi\|_2\ge10^{-3}\) in the three nontrivial half-character parity blocks. The actual one-step h=0 fibre is \(H=(\frac12\mathbb Z/\mathbb Z)^2\); as before \(g^y_v=e(v\cdot y)g_v\) on \(H\), and \(\mathcal M_j(g)=\frac14\sum_y\operatorname{Ad}(B_g(y))^{\otimes j}\) with \(B_g(y)=e^{iN\tau A_g(y)}M_N\).

**Exact Theorem.** For algebraic coefficients and arbitrary common nonzero algebraic dimensionless \(N\tau\), equality of the first **two** complete moments \(\mathcal M_1,\mathcal M_2\) forces \(h=g^y\) for some \(y\in H\). Conversely half-shifts preserve every complete compatible return law. Two specified native nonzero independent-parity coefficient calibrations select the original y=0. The exact theorem is valid on every tower level; the exceptional smallest \(N=41\) arithmetic carrier check below is finite and exact.

**Metric Theorem.** Drop algebraicity. For clarity write
\[
 c_0=10^{-4},\quad C_2=1+6/\kappa,\quad
 e_*=3 C^2 M\sqrt{s}|\tau|,\quad
 \rho_*=\frac{c_0}{64 C^3 M^2\sqrt s}.
\]
Assume the fixed small physical time satisfies \(0<|\tau|\le1,\ CM|\tau|\le1/2,\ e_*\le1\), and
\[
 4(CM)^4|\tau|\le c_0/4,\qquad
 12 C_2 e_*M^2\le\rho_*/2,\qquad
 6 C_2 e_*M\le1/2.
\tag{1}
\]
These all hold by enormous margins at the literal \(\tau=10^{-80}\). Let the first two complete moment op-norm differences be at most ε, with
\[
        \varepsilon\le
        \min\big(c_0|\tau|^3/4,\ \rho_*|\tau|^2/(2 C_2)\big).
\tag{2}
\]
Then the following linear coefficient metric inverse holds uniformly N:
\[
          \boxed{\quad\inf_{y\in H}\|h-g^y\|_2
                         \le 2 C_2 |\tau|^{-2}\varepsilon .\quad}        \tag{3}
\]
After the same exact degree-two parity-basis calibration and sufficiently small ε, y=0. The full-adjoint affine-selector argument of native-three-moment-full-adjoint-inverse.md uses only moments of degrees one and two once coefficient matching is established. With (3), it gives every matched full adjoint atom op error
\[
      \epsilon_{\rm adj}\le
          \left(2+\frac{2\sqrt2}{\kappa|\tau|}
                    +\frac{16 C_2}{\kappa|\tau|^2}\right)\varepsilon .
\tag{4}
\]
Thus at fixed literal \(\tau\), the actual calibrated physical pin is projectively close in op norm with error linear in ε, without any N factor. Sufficient canonical precision is ε=o(N^-3/2) for square-root stability, ε=o(N^-2) for unconditional additive stability, and ε=o(N^-1) for vanishing mean microscopic projective W1 transport (as in that prior full-adjoint companion). These are conditions on complete one-step moments, not established comparisons with a limiting reference law.

## 2. A concrete cubic witness, uniformly on the actual tower

Use the convention raw \(T_N(a,b)\psi(x)=e_N(b(x+h a))\psi(x+a)\), \(h=2^{-1}\pmod N\), with v=(b,a). In this convention the actual score coefficients are read directly from the native symbol: 
\[
 r(q)=(1-\cos14\pi q)(1+\cos2\pi q),\quad
 a(q,p)=\cos14\pi q+r(q)/10+r(q)\sin2\pi q/100
                  +r(q)\cos(2\pi p-\alpha)/100-1/10,
 \quad e^{i\alpha}=(-3+4i)/5 .
\]
The real r Fourier list is \(r_0=1,r_{\pm1}=1/2,r_{\pm7}=-1/2,r_{\pm6}=r_{\pm8}=-1/4\). Hence support consists of nonzero diagonal carriers \((k,0)\), \(|k|\le9\), and hopping carriers \((k,\pm1)\) with \(k\in\{0,\pm1,\pm6,\pm7,\pm8\}\). In the three nontrivial parities (1,0),(0,1),(1,1) their greatest first coordinates are respectively 9,8,7. Consider the three specific carriers
\[
 v_1=(9,0),\qquad v_2=(8,1),\qquad v_3=(7,1).
\tag{5}
\]
Their native raw coefficients are \(i/800,\ (3+4i)/4000,\ (3+4i)/2000\), of magnitudes \(1/800,1/800,1/400\). This exact list follows respectively from \(r_8\sin2\pi q/100\), \(r_8 e^{-i\alpha}/200\), \(r_7 e^{-i\alpha}/200\). Any ordinary carrier scalar phase convention modifies only the corresponding unit coefficients; the physical commutator calculation below uses the raw convention consistently.

Write \(w=(0,4)\), \(w_*=(24,6)=w+v_1+v_2+v_3\). Cancel the common bare on the right, and define the scalar first-moment observation
\[
 \Phi_N(a;t)=\left\langle W_{w_*},
       \tfrac14\sum_{y\in H}e^{tD_{a^y}} W_w\right\rangle_{2},
        \qquad D_a=iN[A_a(0),\cdot].
\tag{6}
\]
It is a unit-vector matrix coefficient of the kick-only complete first adjoint moment, using raw carriers if those are the chosen representation. In any actual finite N, exponentials are exact. Every order-r Taylor term in probe evolution consists of words adding r support labels to w, with scalar coefficient phase as in ordinary Weyl calculus. Averaging over y retains precisely words of total parity zero in their **input** support labels; this holds even if their output label wraps, as phases on g_v themselves are signed inputs.

For every score on the native support, all Taylor terms of orders 0,1,2 at this output are zero: the net label target is (24,2). For \(N\ge41^2\), no congruence wraps among sums of at most two labels (first coordinate magnitude ≤18), so impossible. For \(N=41\), the second coordinate must be exactly +2 (within ±2), hence two ℓ=+1 hops and first coordinate within [-16,16]; neither 24 nor -17 modulo41 lies there. Orders 0,1 cannot produce ℓ2. Thus this uniform assertion is valid throughout the actual tower.

Take any independent sign triple \(\sigma_\chi=\pm1\), one for each nontrivial parity, and \(g^\sigma\) defined by signing those three blocks while keeping the even block. If the sign product is −1, compare the cubic coefficient in (6) for \(g^\sigma\) and g. Among zero-total-parity three-slot combinations, all-even and one-even-plus-two-equal-nontrivial words are unchanged; **only** the words with one carrier of each distinct nontrivial parity change sign. For \(N\ge41^2\), the first coordinate in a cross word is at most 9+8+7=24, so equality with output increment (24,2) forces all three extremal first coordinates, and second coordinate +2 forces both hopping carriers with ℓ=+1. No alias is possible since every summed coordinate lies in an interval of length <N and contains the target. Thus exactly the six orderings of (5) remain.

For every such ordering, let \(u\) be w plus prior labels, and take skew determinant \(\sigma(v,u)=v_1u_2-v_2u_1\) (the subscript 1 here denotes a coordinate). Each is positive and in [11,54]: initial second coordinate at least 4, prior first coordinate ≤17, current first coordinate at least 7, and all prior second coordinates nonnegative; upper ≤9·6. In the raw modular-half convention each commutator scalar is \(\pm2i(-1)^{\sigma(v,u)}\sin(\pi\sigma(v,u)/N)\) with a fixed global sign orientation. The extra parity product is independent of the order: modulo two
\[
 \sum_a \sigma(v_a,w+\sum_{b<a}v_b)
        =\sum_i\sigma(v_i,w)+\sum_{\{i,j\}}\sigma(v_i,v_j)
\]
because the orientation sign in the unordered pairs is immaterial modulo 2. The other scalar coefficients are the same product \(g_{v_1}g_{v_2}g_{v_3}\), and \(D=iN[\cdot,\cdot]\) contributes the same \(i^3N^3\). For \(N\ge41^2\) all sine arguments are in \((0,\pi/2)\), so the six products have the same phase, with no cancellation. Each scaled commutator magnitude is ≥\(4|\sigma(v,u)|\ge44\) by sine-chord concavity. Dividing by 3! in the Taylor coefficient and multiplying by 2 for the incompatible sign difference gives the absolute cubic difference at least
\[
       2\,44^3/(800^2\cdot400)>10^{-4}=c_0.
\tag{7}
\]
This handles all large tower levels without a numerical spectral calculation.

For the exceptional \(N=41\), direct exact enumeration of the 32 native support carriers (native-two-moment-cubic-replay.py) tests all ordered triples having all three nontrivial parities and summed label congruent to (24,2) mod41. It finds exactly the same six orderings (no extra aliased triples). An independent exact cyclotomic polynomial expansion in \(z=e^{2\pi i/164}\), \(\zeta_{41}=z^4,i=z^{41}\), gives nonzero remainder modulo \(\Phi_{164}\) (32 nonzero coefficients; leading \(z^{77}\) coefficient −210 after scaling by \(4000^3/N^3\) and dropping common \(i^3\)). For the **metric** lower bound, use the same common raw sign parity; sin arguments can exceed \(\pi/2\) and may change sign, so the positive-products large-N argument is not used. The rational interval replay sums the six signed sine-products with certified sine enclosures: obtain a rational bracket for \(\pi\) from Machin's identity \(16\arctan(1/5)-4\arctan(1/239)\) and alternating bounds; evaluate sin at the midpoint by its degree-39 Taylor polynomial, bound the remainder by \(|x|^{40}/40!\) and argument error by Lipschitz constant one; propagate rational product intervals and take the minimum absolute value of their sum if sign-separated. The resulting rigorous lower bound for the complete incompatible-sign cubic coefficient at N=41 is greater than \(10^{-4}\) (approximately \(0.000422720098603254\)). Thus (7) holds all actual tower levels. The finite code verifies support, no lower-order alias, exactly these six triples, the cyclotomic nonzero check and the rational interval. It does not replace the uniform proof for all larger N.

## 3. Exact two-moment inversion at arbitrary algebraic dimensionless strength

For algebraic scores and nonzero algebraic dimensionless coupling, equal first two complete moment tensors imply their exact analytic equality in the auxiliary coupling by the same coefficientwise exponential-polynomial Lindemann–Weierstrass argument in native-three-moment-linear-inverse.md §3. Cancel the common bare, form the averaged \((\operatorname{Ad}e^{isA}-I)^{\otimes j}\) for j=1,2 from these moments, and compare the lowest degree j Taylor coefficients in s. Their linear commutator map is injective on the common centered supported score space. Therefore the ideal parity tensors \(J_1,J_2\) agree. As in that paper §2, h must have the same even block and each of the three nontrivial parity blocks equal to \(g_\chi\) up to a sign. (All three are nonzero for the reference.) If their signs have product +1, they are the character tuple of a half-shift, as desired. If the product is −1, the analytic equality of first moments entails that the cubic coefficient of (6) in physical auxiliary time t is identical. Scaling s=Nt at fixed N is harmless. It contradicts (7), already nonzero at every N. Thus incompatible signs are impossible. This exact argument needs no smallness of physical or dimensionless time; the cubic derivative is used only after exact analytic equality, not as approximation of the large-time exponential.

## 4. Quantitative sign selection at the actual fixed small physical coupling

Keep the real low-probe response \(F_N(a)=a+E_N(a)\) from native-three-moment-linear-inverse.md §4, with \(\|E_N(a)-E_N(b)\|_2\le e_*\|a-b\|_2\), \(E_N(0)=0\). Its proof uses the full difference of the exact Weyl commutator series with arbitrary label wraps. Use actual response moments \(I_j(a)=\frac14\sum_y F_N(a^y)^{\otimes j}\) only for j=1,2. Their differences are measured with norm ≤\(|\tau|^{-2}\varepsilon\) as in §5 of that paper: apply complete moment tensors to all real coordinate-probe tuples after expanding (T−I)^{⊗j}, then apply the leading left inverse norm ≤1/4 and divide by \(\tau^j\). There is no nonlinear H-equivariance assumption.

Write \(\eta=\max_{j=1,2}\|J_j(h)-J_j(g)\|\). The ideal J1/J2 comparison gives an independent sign choice \(\sigma\) with
\[
                    \|h-g^\sigma\|_2\le C_2\eta .
\tag{8}
\]
Indeed J1 fixes the even block up to η, projecting J2 onto each nontrivial block gives rank-one tensor distance η, and the general rank-one sign inequality yields each signed block error ≤2η/κ. For the rough sign-selection step, compare the two unshifted lists: the error map \(F_N(a)^{\otimes j}-a^{\otimes j}\) is Lipschitz ≤\(j(2^j-1)e_*M^{j-1}\le6e_*M\) for j≤2 on the bounded coefficient class, by tensor telescope with at least one E, and vanishes at a=0. Thus the absolute deviation of each response moment from the ideal ≤6e_*M², so
\[
                \eta\le |\tau|^{-2}\varepsilon+12 e_*M^2 .
\tag{9}
\]
By (1),(2), \(\|h-g^\sigma\|_2\le C_2\eta\le\rho_*\).

We show the selected signs cannot be incompatible. The same commutator word bounds used for the other probes remain valid for \(W_w\): its initial label length 4≤L, so at slot r the label norm ≤4+(r−1)L≤rL, giving scaled coefficient ≤Cr and factorial word bound \(C^r r!M^r\). Set \(x=CM|\tau|\le1/2\). For any two lists, the difference tail of degree r≥3 on this probe satisfies
\[
 \left\|\sum_{r\ge3}\frac{\tau^r}{r!}
         (D_{h}^{r}-D_{\tilde g}^{r})W_w\right\|_2
 \le M^{-1}\|h-\tilde g\|_1\sum_{r\ge3}r x^r
 \le16 C^3 M^2|\tau|^3\sqrt{s}\|h-\tilde g\|_2 .
\tag{10}
\]
The first inequality is ordered r-slot coefficient telescope, valid with all integer wraps. The sum is \(x^3(3-2x)/(1-x)^2\le16x^3\) for x≤1/2. When testing the high output (6), the degrees below 3 vanish exactly, for every score on this support, as proved in §2. Thus (10) holds for the full high-output response difference, including the average over the four signed inputs (same mass and list difference norm). With \(\tilde g=g^\sigma\) and (8)–(9), it is at most \(c_0|\tau|^3/4\) by the definition of \(\rho_*\).

On the other hand, if signs incompatible, the response difference \(\Phi_N(g^\sigma;\tau)-\Phi_N(g;\tau)\) has cubic coefficient absolute at least c0 by (7). Its tail from degree ≥4 has absolute at most \(2\sum_{r\ge4}x^r\le4(CM)^4|\tau|^4\), by the two individual absolute probe bounds. Condition (1) makes this at most \(c_0|\tau|^3/4\). Therefore the actual response difference is ≥\(3c_0|\tau|^3/4\), whereas h is within \(c_0|\tau|^3/4\) of the signed candidate in this observable by (10). The high-output scalar difference between h and g is at least \(c_0|\tau|^3/2\). It is also bounded by observed first op moment error ε after canceling the common bare and testing the two unit Weyls. Condition (2) contradicts this. Hence the signs in (8) have product +1 and correspond to a translate y∈H.

Now use **difference** controlled response perturbation rather than the absolute estimate (9). Let \(D=\operatorname{dist}(h,Hg)\). Since the signs just found are compatible, (8) implies \(D\le C_2\eta\). The actual moments \(I_j\) and ideal moments \(J_j\) are both H-invariant tautologically by averaging the four signed input vectors, whether F itself equivariant or not. Replace g by a nearest translate, pair the signed inputs, and apply the tensor error difference Lipschitz estimate ≤6e_*M on j≤2. Then
\[
     \eta\le|\tau|^{-2}\varepsilon+6e_*M D
     \quad\Longrightarrow\quad
     D\le C_2|\tau|^{-2}\varepsilon+6 C_2 e_*M D .
\]
Absorb by (1), proving (3). The rough errors used only to identify the correct sign-product branch have disappeared from the final metric bound. No claim follows that the nonlinear output preserves label parity modulo odd N.

## 5. Numerical margin, matching and boundary

At the literal native constants \(s=32,C=700,M=10,\kappa\ge10^{-3},|\tau|=10^{-80}\), \(C_2\le6001,\ e_*<9\cdot10^{-73}\). We have \(4(CM)^4|\tau|<10^{-63}\ll c_0/4\), \(\rho_*>10^{-18}\), \(12C_2 e_*M^2<7\cdot10^{-66}\ll\rho_*/2\), and \(6C_2 e_*M<4\cdot10^{-67}\ll1/2\). Thus (1) is extremely weak for the actual physical time, while the error threshold (2) is tiny but fixed independent of N, reached by any \(\varepsilon_N\to0\). The full-adjoint affine selector proof uses all three native nontrivial parity amplitudes, exact row inverse of the four true feature points, a linear contraction of the first and second observed tensor moments, and the coefficient distance upper bound (3). These operations involve no degree-three tensor once signs are selected. Its constants applied to \(D\le2C_2|\tau|^{-2}\varepsilon\) give precisely (4). Calibration and physical projective norm, canonical and transport precision follow as in that proof.

**Native specificity:** the two-moment sign witness uses the actual three coefficients at (5) and the absence of other parity-cross triples at the extreme target. Do not claim two-moment inverse for arbitrary references in the fixed-support class; the three-moment theorem is general there. Candidate support is preassigned the native 32 carriers to ensure no low-order aliases at the smallest level; for N≥41² the low-degree nonalias argument allows larger preassigned support bounded by L=10 if reference same and the sign witness still derived on the reference. The theorem supplies sharper inverse information only from actual complete calibrated one-step moments. Neither conditional Heisenberg-time Haar proximity, nor uniformity over decks, supplies these one-step comparisons. It remains separate from the open fixed-physical-strength pinned BGS limit.

**Verification:** native-two-moment-cubic-replay.py exactly regenerates all 32 raw score Fourier coefficients, extremal carrier coefficients, all parity-cross cubic orders both modulo 41 and at true integer target, absence of lower-order aliased target at 41, rational/cyclotomic nonzero and interval at N=41, determinant interval [11,54] in all larger tower sizes. The elementary general rank-one sign bound and exact response tensor extraction are already separately audited for the three-moment proof. The new quantum difference estimate (10) has the same exact r-slot coefficient proof and does not assume Egorov accuracy. Lean finite arithmetic/phase-parity guards can validate determinant, margin and sign selection constants; no full symbolic operator proof is asserted.
