# Relative L² flatness of the actual complete split displacement marginal at every fixed nonzero clock

**Stable claim:** BGS-TRACE-1198

Literal native U_N, N=41^n, zero characteristic, τ=10^−80, exact split arithmetic position basis U'_N. For each fixed integer h≠0, there exist c_h>0,C_h<∞ such that
   N Σ_s (D_{N,s}(U_N'^h)−1/N)² ≤ C_h N^−c_h,             (1)
where D_{N,s}(B)=N^−1Σ_x |B_{x,x−s}|². Equivalently the Σ over all N−1 nonzero split modulations of squared normalized trace of the commutator χ_{a,h}=tr_N((Z^a)^* U_N'^h Z^a U_N'^−h) tends to zero at a positive inverse power. This strengthens the audited one-step relative L² theorem to every fixed clock. No uniform rate for growing h, no full high-clock S₂ bound or canonical sign. New route avoids needing a global *doubled* center generating graph by instead using ordinary position generating functions of the single literal U^h and a diagonal directional Hessian sign from uniform hyperbolic cones.

## 1. Exact cone bounds for all classical iterates and ordinary generating branches

The actual native map F=Φ_τ L in the physical (q,p) coordinates of four_branch_parametrix, L=[[3,−4], [−2,3]], λ=3+√8. (If using the reciprocal Egorov convention, use forward native kernel map as in that source; no need inverse h.) One-step derivative in fixed bare eigenbasis T with columns (−√2,1),(√2,1) satisfies
    T^−1 DF(z) T = diag(λ,λ^−1)+E(z), ||E||<10^−50
uniformly, from actual short-stage derivative bounds (four_branch_parametrix §4, B=10^12 and τ=10^−80; even Q→coordinate changes bounded constants leave ample margin). Same statement for transposes. Hence these matrices and their transposes preserve the real narrow horizontal cone |y|≤.01|x|, preserve x sign, and expand |x| by at least 5 each step (direct first/second coordinate estimate from λ≈5.828, λ^-1≈.172). For product M=T^−1 DF^h(z)T=(a b;c d) with any h≥1, apply cone to first column of M and first column of M^t (reverse-order product of transposes). Then
   a≥5^h, |b|,|c|≤.01a, |d|≤a^−1+.0001a,
the last from ad−bc=1. In physical coordinates
  B_h(z)=∂F^h_q/∂p=(√2/2)(−a−b+c+d).
Since 2*.01+.0001+5^−2<.061, B_h<0 and |B_h| is between positive fixed multiples of a. Also tr DF^h−2=a+d−2≥(1−.0001−.04−.4)a>.55a. All physical derivative entries O(a). Consequently
   (tr DF^h−2)/B_h ≤−c_* with c_*>0,
and magnitude ≤C_* uniformly all h,z. This elementary fact is independent of any WKB constants growing in h.

Let F_lift^h(q,p)=(Q,P) be a fixed real lift, equivariant by L^h on integer translations. For each q, p↦Q(q,p) strictly decreasing with derivative B_h bounded away zero, onto R. Thus for every (Q,q)∈R² and every fixed integer output lift, the solution p(Q,q) is unique real analytic, and corresponding P real analytic. The 1-form P dQ−p dq is closed by symplecticity, so admits a real analytic primitive S_h(Q,q) on simply connected R² (generating action in the e(N S) convention). A branch obtained by integer initial/output momentum or position lifts changes this primitive by endpoint coordinate translations and affine linear terms only. Its Hessian, with physical derivative DF^h evaluated on that branch, is
      S_{QQ}=D/B,  S_{Qq}=−1/B,  S_{qq}=A/B
where A,B,C,D the entries of DF^h. This follows by solving dQ=A dq+B dp and dP=C dq+D dp; use AD−BC=1. In particular for d=(1,1),
     d^t D² S_h d = (A+D−2)/B ≤−c_*<0,                (2)
and all Hessian entries uniformly bounded in absolute value. The sign (2) holds on every real branch at every endpoint, independent of h. Higher derivatives may depend on fixed h; no uniform growing time phase calculus asserted.

## 2. Fixed ordinary position kernel WKB with global branch extensions

Use audited four_branch_parametrix.md §§1–2: exact initial Gauss four-branch identity for every odd N including literal tower,
  M_{xy}=e(3N/8)/(2√N) Σ_{r=0}^3 e(N S_r^0(x/N,y/N)),
  S_r^0(X,Y)=−(3X²−2X(Y+r)+3(Y+r)²)/8.
Its exact finite shift A_N action and real HJ/transport were established there. The same finite Taylor/transport induction to any fixed order J (not merely the first two coefficients) gives one-step kernel U_N(X,Y)=N^−1/2 Σ_r a_{r,N}(X,Y)e(N S_r(X,Y))+O_J(N^−J) uniformly on any fixed compact real endpoint box at sampled integer X,Y. To justify arbitrary order: the factored exact generator Taylor in finite shifts has smooth remainder through any fixed derivative order; solve sequential scalar transport (∂t−D_1)a_j=Σ_{k=2}^{j+1} D_k a_{j+1−k}, with initial zero j>0 (D_k=i P_k of source). At fixed finite J the ODE transports have fixed smooth derivative bounds. Branch gluing identities of source §2 persist by uniqueness at each order, so the sampled four-branch sum respects periodicity (including shifts across wraparound). Residual entrywise bound gains prefactor sqrt(hbar), and ||R||op≤N max entries; use two extra fixed transport orders to obtain arbitrary inverse power after exact unitary Duhamel. All a smooth finite expansions with fixed derivative bounds. HJ orientation is exactly physical F, not guessed from conventional sign.

For any fixed h, compose h such exact approximants, using sufficiently accurate arbitrary order so replacing actual factors costs O_J(N^−J) op norm by telescoping, since actual factors unitary and approximants differ by that error. Write the intermediate q variables over real compact charts via a smooth partition with periodized sum one (choose θ∈C_c∞(R), Σ_k θ(q+k)=1; each cyclic grid sum becomes whole integer grid sum weighted by θ, exactly by the sampled periodic branch identity). Expand finite branch products. Poisson summation in h−1 intermediate real variables converts each sum to N^{h−1} times integrals with phase
    S_{r_h}(q_h,q_{h−1})+…+S_{r_1}(q_1,q_0)−Σ_{j=1}^{h−1} ℓ_j q_j
and smooth compact support in intermediate variables, ℓ∈Z^{h−1}. Large Poisson indices discarded by integration by parts (bounded phase derivatives on fixed boxes; for a large index use corresponding variable and arbitrary orders, tails summable with the finite N prefactor). The remaining finite set of aliases parametrizes exact stationary canonical momentum matches modulo integers; integer choices are constant on each branch. At a stationary point the internal Hessian is nonsingular: a null perturbation of internal q_j with endpoints δq_0=δq_h=0 gives matching linearized momenta, hence a genuine linearized F^h orbit (integer shifts have derivative zero) starting δq_0=0, δp_0 arbitrary; δq_h=B_h δp_0=0 implies δp_0=0 by §1, thus all perturbations zero. Compactness of fixed parameter/lift box and finite alias list supplies uniform nonsingularity at critical points. Moreover stationary solutions are finite and locally smooth, because each has an isolated nonsingular Hessian and all are inside fixed compact boxes. Uniform stationary expansion: cover compact stationary graph by finitely many smaller charts whose enlargements have a nonsingular critical graph, partition amplitudes; away from these charts gradient bounded below by compactness, integrate by parts. Local phase Taylor/Gaussian stationary expansion to any fixed order, uniformly smooth in endpoints, gives N^{−(h−1)/2}; combined with incoming N^{−h/2} and Poisson N^{h−1}, the result is N^−1/2. Critical point may leave a local amplitude support; smooth zero extension of amplitude evaluation and local stationary expansion remain valid. Choose enough orders for arbitrary inverse-power entry error. Constants and finite number of charts depend on h,J only.

Each resulting stationary critical-value phase has endpoint derivatives from first and last ordinary generating functions; hence on its chart it is a generating function for the single physical F^h branch. Exact equivariance of F lift under integer shifts means any intermediate momentum or position integer jump in the stationary equations yields only an overall input/output integer shift in the lift of F^h: inductively F(x+k)=F(x)+Lk, so composition with integer additions is F^h plus a fixed integer vector. Thus each local phase differs (on its chart) from one of §1's globally defined analytic lifted S_h branches by an affine linear endpoint term and constant (canonical endpoint momenta differ only by the fixed integer lifts). Extend it by this global branch formula, without changing its local phase where amplitude supported. This step gives (2) along ANY segment in the endpoint box, not just within charts. Finite-size partition on endpoint parameters gives smooth amplitudes supported in their charts, extended by zero to a slightly larger fixed box. We have proved, for each fixed h and whatever J is needed,
    (U_N^h)_{xy}=N^−1/2 Σ_{α=1}^{A_h} A_{α,N}(x/N,y/N)
             e(N S_{α,h}(x/N,y/N))+O_J(N^−J),            (3)
on sampled points in any fixed enlarged endpoint box, finite fixed list of globally extended analytic phases satisfying (2), and amplitudes uniformly bounded in every fixed derivative order. Periodic extension of U_N^h on the grid is respected by construction on all needed lifted endpoint boxes. No use of b_h invertibility modulo N; multiple stationary branches and aliases precisely include any such arithmetic degeneracy.

## 3. Exact shifted position identity and finite alias integral family

In the original physical position basis ordinary Weyl W_u, up to scalar, acts as coordinate shift k and multiplication phase l, for an integral linear sign/permutation transform (k,l) of centered physical covector u. Choose W_{k,l} f(x)=e_N(l(x+k/2)) f(x+k), with the ordinary lift phase (any constant parity phase cancels). Direct matrix multiplication gives (W^* U^h W)_{xy}=(U_N^h)_{x−k,y−k} e_N(l(y−x)), since W^*f(x)=e_N(−l(x−k/2))f(x−k). Consequently exactly
   χ_{u,h}=〈W_u,Ad(U^h)W_u〉_{2,N}
       =N^−1 Σ_{x,y} overline{(U_N^h)_{xy}} (U_N^h)_{x−k,y−k}
                      e_N(l(y−x)),                       (4)
Set v=(−k/N,l/N). This fixed signed permutation of centered physical labels preserves mutual separation ≥c√N and norm≥c√N for every nonzero label of the actual split zero line. Other ordinary Weyl conventions merely transform these labels by the corresponding signed permutation, which preserves the same bounds.

Insert (3) into both kernel factors, including shifted endpoints z+v_q d with d=(1,1), all in a fixed enlarged endpoint box. Error after normalized trace arbitrarily inverse-power via uniform kernel O_h(N^−1/2) and J high. Product prefactor is N^−2. Discrete grid sum can be expressed on real compact charts using smooth cutoffs θ(X)θ(Y) with periodized sum one (full exact expression periodic on sampled lattice; e_N phases integer). Then apply two-dimensional Poisson summation. Finite retained aliases give normalized integrals
   I_{u,αβ,ℓ}=∫ a_{αβ,N}(v,z) e(N Φ_{αβℓ}(v,z)) dz,
   Φ(v,z)= S_{β,h}(z+v_q d)−S_{α,h}(z)
                         + v_p(z_y−z_x)−ℓ·z,             (5)
possibly harmless unit constants. Here z=(X,Y) real, amplitudes have fixed compact support and fixed spatial derivative bounds uniformly v, obtained from the fixed smooth endpoint cutoff and branch amplitudes. Phases globally extended as §2. Large |ℓ| nonstationary uniformly (all phase first and higher derivatives bounded over compact boxes), arbitrary power tail. Only finitely many (α,β,ℓ) retained. This resolves sampling aliases before any cross-parameter Gram estimate; no unsupported claim that continuous integration by parts controls discrete samples directly.

## 4. Global mixed-gradient separation and uniform radial stationary sublevel

For each fixed phase family (5) and any v,v' in centered box, write Δq=v'_q−v_q, Δp=v'_p−v_p. Then
 G=∇_zΦ(v',z)−∇_zΦ(v,z)
   =∫_{v_q}^{v'_q} [D²S_β(z+r d) d] dr + Δp(−1,1).
Taking dot product with d and (2) yields |d·G|≥c_*|Δq|. Upper Hessian bound then gives |Δp|≤C(|G|+|Δq|), hence
            |G|≥c'_h |v'−v|.
All higher spatial derivatives of G have upper bounds C_{h,j}|v'−v| from the smooth globally extended phases on compact endpoint box. This is true even if one phase evaluation leaves its amplitude chart between v,v'—the global branch extension in §2 is essential. No local doubled center graph or assumption on caustic-free Ad(U^h).

For every v≠0 in centered box, ∇_zΦ(v,⋅) cannot be identically zero on an open z box. Indeed stationary equations identify both endpoint momenta of the two generating branches after the prescribed simultaneous shift of positions v_q, with momentum shift v_p at both endpoints modulo integers (ℓ terms are integers). If identity in z, the incoming graph map (Y,P_in) is open by B_h≠0; thus on open physical set F^h(x+(v_q,±v_p))=F^h(x)+(v_q,±v_p) modulo integer vector. Analytic continuation makes the chord constant globally; the audited every-nonzero-shift chord regularity for every fixed h excludes this. Here physical shift sign from (4) does not matter. In the centered parameter box, nonzero v has nontrivial shift mod torus. This also applies across branches with different lift integers.

Separate two possibilities for fixed α,β,ℓ at v=0: if ∇Φ(0,⋅) not identically zero, uniform analytic stationary sublevel holds without normalization, including v=0 by compactness. If ∇Φ(0,⋅)=0 identically, divide gradient by |v|; this extends real analytically in radial variable r≥0, direction θ∈S¹ by analytic divided difference. At r=0 its magnitude uniformly ≥c'_h by mixed-gradient bound (or its derivative limit). At r>0 nonidentity just proved. Thus in either case define normalized gradient G_0(v,z) equal to ∇Φ/(1 or |v|), with compact real-analytic parameter family incl boundary, no identically zero in z. Uniform sublevel as one-step note / TRACE1188:
     |{z in fixed compact box:|G_0(v,z)|≤2δ}|≤C_h δ^γ_h.  (6)
Proof by finite analytic derivative order/margin, polarization to finitely many directions, one-dimensional sublevel estimate and transverse integration. Smooth cutoff b_δ=β(|G_0|²/δ²) near stationary region has spatial derivatives polynomial δ^-1 uniformly across parameter box. Off cutoff gradient≥δ in normalized scale; at v≠0, large parameter at least N|v|=|u|≥c√N (in unnormalized case parameter N). Arbitrarily repeated integration by parts gives O_M(δ^−C_M N^−M/2) for each off-stationary integral.

## 5. Bessel sum of all sparse modulation labels

For each fixed finite phase family let f_u(z)=a_N(v,z)b_δ(v,z)e(NΦ(v,z)). Its L² norm squared ≤C δ^γ by (6). For distinct u,u', the phase difference gradient bound in §4 and derivative upper bounds give
  |〈f_u,f_{u'}〉|≤C_M δ^−C_M (N|v−v'|)^−M
                   ≤C'_M δ^−C_M N^−M/2
since the actual nonzero split modulation labels have mutual separation c√N. All amplitudes compactly supported, continuous integration by parts. Schur over at most N−1 functions yields Gram op norm ≤C δ^γ+C_M δ^−C_M N^{1−M/2}. Apply Bessel to constant function on the fixed compact support box (bounded L² norm). Thus Σ_u |∫f_u|² has same bound times fixed constant. The total squared off terms is ≤C_M δ^−2C_M N^{1−M}. Choose fixed M large and then δ=N^−ε for sufficiently small ε>0. All contributions decay as positive inverse powers. Sum finite phase families by Cauchy, add negligible arbitrary-order kernel/alias errors. We have proved
       Σ_{a≠0}|χ_{a,h}|²=O_h(N^−c_h)
for every fixed positive h. Parseval of exact split modulation χ_{a,h}=Σ_s D_s(U'^h)e_N(−as), χ_0=1, proves (1); negative h follows D_s(B*)=D_−s(B).

This delivers relative L² displacement flatness at the full uniform density 1/N for each fixed clock (in summed squared deviation). By diagonalization one can choose an arbitrarily slowly growing H_N→∞ for which max_{1≤|h|≤H_N} NΣ_s(D_s(U'^h)−1/N)²→0, but no explicit growth rate or polynomial exponent uniform h. General mechanism applicable to a fixed smooth/analytic perturbation of a hyperbolic toral map with uniform oriented cones ensuring B_h and (tr−2)/B_h same fixed sign, valid ordinary position FIO and every-shift chord nonidentity. No claim generic BGS or long clock suppression.

Audit requested particularly: exact shifted trace sign convention (irrelevant to squared sum but should state correct), arbitrary-order fixed h position kernel Poisson composition and branch extension, cone Hessian coefficients, analytic stationary nonidentity at all aliases/radial normalization, mixed-gradient Gram and Parseval.
