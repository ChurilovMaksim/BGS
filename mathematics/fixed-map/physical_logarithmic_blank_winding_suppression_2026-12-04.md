# Signed suppression of winding displacements with logarithmic zero runs

Fixed-map theorem, 4 December 2026. Use the actual midpoint kicked cat
\(U_N=\exp(i\tau N A_N)M_N\), \(\tau=10^{-80}\), and odd \(N\ge3\).
Throughout \(N<m<2N\). Set \(S=\left(\begin{smallmatrix}3&4\\2&3\end{smallmatrix}\right)\), \(L=S^{-1}\), \(A=S^T\),
\(\lambda=3+2\sqrt2\), \(J(x,y)=(y,-x)\), and \(e(t)=\exp(2\pi it)\).
The winding group is \(G_m=\operatorname{Fix}_{\mathbb T^2}(L^m)\).
Use the exact rooted amplitudes \(\beta_x\) with repetitions and physical phases,
and \(C(a)=\sum_{x\in G_m}\beta_{x+a}\overline{\beta_x}\).
The centered lift of \(L^ja\) is \(a_j\in[-1/2,1/2)^2\); a wrap digit is
\(a_{j+1}-La_j\), with clocks taken cyclically.

**Theorem.** For every \(D>0\), there is \(C_D\) such that the signed sum
over nonzero \(a\) whose wrap word contains a cyclic zero run of length
at least \(C_D\log(2N)\) is \(O_D(N^{-D})\).
The same bound holds tested against any uniformly bounded function of
all starts and exact lengths of those long runs, vanishing on the empty
pattern. Separately, uniformly over all nonzero \(a\), including those
with no such run,
\[
 |C(a)| \le C_\tau \exp[-c_\tau m/\log(2N)].
\]
If at most \(m/(1000\log(2N))\) digits are nonzero, the sum of \(|C(a)|\)
over this entire nonzero low-support family is \(O_\tau(e^{-c_\tau' m})\).
Also \(C(0)=1+O_\tau(e^{-c_\tau''m})\).

The first assertion is a signed sum over the actual union, not the
sum of absolute values over that union. The potentially exponentially
large family with no long run still needs its total signed contribution
evaluated; the full pair law and Sine₂ remain open. No result here uses
a shrinking kick or silently substitutes an unsigned overlap for \(C\).

Inputs: the [exact plane Bloch character and Gaussian-sector identity](physical_dense_winding_mass_and_sign_20261202.md),
the [translated return with its terminal Weyl insertion](winding_spectral_readout_20261203.md),
the [finite midpoint symbol](fixed_map_path_model.md), and, only for the
large-support branch, the [physical affinity bound (2)](physical_arithmetic_radical_suppression_20261204.md).
See also the earlier grouped [affine jump folding](dense_boundary_jump_folding_20261127.md).

## 1. Exact full-twist projection and single integer lift
The allowed full Bloch twists may be represented by z with k=N(S^m−I)z∈Z², modulo z∼z+N^(-1)Z². Their parameter Nz ranges over the full finite group Fix(S^m). The Bloch character, in the plane symmetric convention W(v)f(x)=e(Nv_p(x−v_q/2))f(x−v_q), is χ_z(n)=e(−N Ω(n,z)), Ω(v,w)=v^T J w. Indeed R_n=(-1)^(Nn_qn_p)W(n) is the identity on the untwisted fibre and R_n W(z)=χ_z(n)W(z)R_n. The physical exact rooted identity weights a sector x with χ_z((L^m−I)x) up to a common scalar; if the inverse-comb convention is used everywhere, all displacement classes below change sign, without effect on the bound. The squared Bloch return trace is, by the exact translated plane formula, the squared modulus of the finite untwisted trace of
  (K(g_z)M_N)(K(g_(Sz))M_N)...(K(g_(S^(m−1)z))M_N) W(−k/N),
where K(f)=exp(iτN Op_N(f)), g_z(x)=g(x+z). The unimodular Bloch prefactor cancels. The trace of its adjoint action on End(C^N) is exactly this squared modulus.

For the finite Weyl basis use V_w=W(−Jw/N) with w∈Z², one representative per residue mod N. This is precisely the ordinary midpoint label of exp(2πiw·x). Ad(M_N)V_w=V_(A w) exactly by the midpoint covariance. W(v)W(u)=e(−N Ω(v,u)/2)W(v+u) gives Ad(W(−k/N))V_w=e(k·w/N)V_w. Each internal kick jump u at index t contributes e((A^t u)·z), in addition to its Weyl amplitude. In physical propagation order j=0,...,m−1 (rightmost to leftmost), k is inserted first and t=m−1−j. Put ν=Σ_j A^(m−1−j)u_j. Closure of a finite End monomial requires ν+(A^m−I)w≡0 mod N. Exactly, its total twist factor is
  e(ν·z)e(k·w/N)=e(N b·z),  b=[ν+(A^m−I)w]/N∈Z².
The original individual C(a), not a quotient grouping, is the coefficient of e(Nκ·z) on this full Bloch group, where κ=J(L^m−I)ã and ã is a lift of a. This is because e(−NΩ(n,z))=e(N(Jn)·z), and exact Bloch orthogonality. The character condition is b≡κ modulo (A^m−I)Z². Therefore, for each loop of jumps with its finite start residue, replace w by the unique integer lift w+Ny with (A^m−I)y=κ−b: after this replacement ν+(A^m−I)w=Nκ exactly. There is no assumption that multiplication by N on the winding group is surjective, and no missing arbitrary-deck contribution.

A different lift represents the same finite basis vector up to a phase. More explicitly on the untwisted fibre
  V_(w+Nκ)=(-1)^(Nκ_1κ_2) e(Ω(w,κ)/2) V_w
by the Weyl group law and the preceding R_n relation. Hence, using the relocated w in all lifted intermediate steps, the finite End loop contributes precisely the exact lifted kick coefficients times this endpoint sign (a diagonal unimodular multiplier depending on initial w only). This also shows that changing the initial lift does not change the original computed finite loop amplitude. No terminal Weyl phase is silently dropped.

## 2. Uniform truncation, exact affine trace, scalar handling
Use the eigenframe norm |l|_*=|l_u|+|l_s|=max(|l_1|,|l_2|/√2) for basis eigenvectors (1,±√2) of A, and σ=1/10. The fixed physical symbol has Fourier support |u_1|≤9, |u_2|≤1 and B_g=Σ|ĝ_u|<2 (triangle inequality in the displayed trigonometric formula). In both finite and lifted settings each single generator move satisfies the crude operator bound 2N|ĝ_u|. Since |u|_*≤9, the sum of the norms of all jump components of the full kick operator Ad(K) weighted by e^(σ|u|_*) is at most exp(12|τ|N), by the exponential series and submultiplicativity. This follows even when different lifted jumps fold to the same residue; the Dyson expansion treats each sequence once. Thus cutting total (not per elementary generator) kick jump to |u|_*≤J_0 has operator norm error δ≤exp(12|τ|N−J_0/10), both for the finite Ad(K) uniformly in each twist and for the lifted shifted kick of any fixed integer deck. For the lift the untruncated skew-adjoint generator has coefficient from l to l+u equal to 2N ĝ_u sin(πΩ(u,l−c)/N) (real time τ is outside). Skew-adjointness uses ĝ_(−u)=overline ĝ_u and Ω(u,l+u−c)=Ω(u,l−c). Its row and column summands give the same estimates. Hence every truncated lift and finite kick has ℓ² operator norm ≤1+δ. Cat, affine translations and diagonal Weyl factors have norm one. The finite squared-trace truncation error, uniformly at every twist, is at most N² m δ(1+δ)^m by ordinary norm telescoping. Fourier projection to an individual displacement costs no additional factor because its averaging is normalized.

Choose the cyclic cut at the start of the inner clean interval. In the original centered orbit a_j, stability of the left end and instability of the right bound |a_j| by C λ^(−d) at distance d from both ends of the original blank. After discarding 4 log(2N)+O(1) positions at each end, NJa_j already lies in the interior of the centered unit square. Set v_j=center(NJa_j) cyclically and b_j=v_(j+1)−Av_j. Then b_j are integral and |b_j|_*<4 at all times. Inside the retained blank b_j=0, and at the cut v_0=NJã for that centered lift. Their total transported sum equals (I−A^m)v_0=−Nκ. Define integer c_0=0 and c_(j+1)=Ac_j+b_j as lifted integers; c_m=−Nκ. A jump loop lifted by §1 has w_(j+1)=Aw_j+u_j and w_m=w_0+Nκ. Then l_j=w_j+c_j solves the CLOSED recurrence l_(j+1)=Al_j+u_j+b_j, l_m=l_0, with c_j mod N its deck. Conversely every closed integer l-path gives the original End loop with correct full Bloch coefficient, since w=l−c has the required total Nκ. No multiplicity is inserted. Use the exact c_j lifts in coefficients to avoid sign changes from replacing c_j by its residue, though all magnitude bounds are unaffected.

For retained jumps, the periodic stable/unstable Green recurrence gives |l_j|_*≤[(λ+1)/(λ−1)](J_0+4)<2(J_0+4)=R. Thus the truncated individual coefficient equals precisely a finite aperture product trace with projection 1_(|l|_*≤R) at each step and the endpoint unitary diagonal in §1. Unweighted all complementary factors have norm ≤1+δ each, even after projections. On the clean block c=b=0 exactly in the chosen lift.

A zero Weyl residue is invariant and cannot be entered from a nonzero residue: all elementary generator moves to/from a lift of 0 mod N have sine zero. Once such a path hits, every whole kick has only its identity jump u=0, while cat carries 0 to 0 and affine insertion shifts l and c equally. If a≠0, a zero-kick loop in the newly relocated l system would imply (A^m−I)w=Nκ with N-independent character w mod N=0, i.e. κ∈(A^m−I)Z² and a=0. Thus for a≠0 all paths visiting l=0 within the zero-deck blank are absent, not approximated. If a=0, b=c=0 throughout, κ=0, and the all-zero l path, with endpoint sign +1, contributes exactly 1. Other paths of a=0 are bounded by the same nonzero-label argument.

## 3. A relative Dyson bound at zero deck
Use diagonal weight Q(l)=exp[−σ(|l_u|−|l_s|)]. The dilation gives Q(Al)/Q(l)≤exp(−0.08|l|_*) since λ>5 and 1−λ^(-1)>0.8. The weight ratio across a kick jump is at most exp(σ|u|_*).
At deck zero use the exact sine bound: Σ_u 2N|ĝ_u||sin(πΩ(u,l)/N)|exp(σ|u|_*) ≤600|l|_*. Indeed |Ω(u,l)|≤(9√2+1)|l|_*<14|l|_*, B_g<2 and exp(.9)<2.5. Along r elementary jumps |l_i|_*≤|l|_*+9i. Hence the sum of absolute weighted column entries of the full kick on input l is bounded by
  Σ_(r≥0) (600|τ|)^r/r! ∏_(i=0)^(r−1)(|l|_*+9i)
  = (1−5400|τ|)^(−|l|_*/9)
  ≤ exp(1200|τ||l|_*).
For l=0 this is 1 and there are no nontrivial jumps. The same bound holds after dropping entries at |jump|_*>J_0 or projecting to the aperture. Combining cat then kick, |A l|_*≤6|l|_* and, for l≠0 integer, |l|_*≥1/√2. Thus the weighted ℓ¹ column sum of one nonzero-label clean step is ≤exp[−(0.08−7200|τ|)|l|_*]≤exp(−0.05)=ρ at τ=10^(−80). This exact bound uses absolute values only AFTER weights; it does not replace the unweighted quantum angles by their linearization.

## 4. Dyadic clean contraction

### Conventions and safe rotation
The squared Bloch return trace is invariant under \(z\mapsto Sz\).
Indeed the one-step plane propagator carries each Bloch fibre unitarily
to the next one under the linear torus action: the periodic kick
commutes with lattice translations, and the cat permutes the twists
by exact Weyl covariance. The \(m\)-step return maps on consecutive
fibres are therefore unitarily conjugate. Using the inverse action to
label consecutive fibres gives the same invariance. Since
\(\kappa(La)=A\kappa(a)\) modulo the character lattice and \(A=S^T\),
Fourier inversion yields \(C(L^j a)=C(a)\) for every \(j\).
Rotate to the start of the central retained interval of an original blank, so the all-twist lift has c_0=0 and b=0 along that block as in the parent note. Discard at most ceil(log(100N)/log λ)+O(1) clocks on each end: left stable and right unstable centered endpoints make both coordinates of NJa smaller than 1/2 afterward. The affine correction v_j is then exactly NJa_j in every retained clean site, not just close. Further retained clean intervals in the same cycle have c_j≡0 mod N, because c_j=v_j−A^jv_0=NJ(a_j−L^j a_0)∈N Z² wherever v_j=NJa_j. If needed, changing an integral deck by N times an integer changes a jump coefficient only by a diagonal Weyl sign gauge, from the exact sine or Weyl relation; this leaves the weighted norm unchanged. Scalar labels cannot mix into a nontrivial full character; see §§1–2.

### A dyadic weight with bounded neighboring blocks
Use adapted eigenvector coordinates of A in basis (1,±√2): r(l)=max(|l_u|,|l_s|) and |l|_*=|l_u|+|l_s|. For nonzero integral l, r(l)≥1/(2√2)>1/4. Put k(l)=floor(log₂(4r(l)))≥0. Choose the stable type when |l_s|≥|l_u| (ties included) and unstable otherwise. Weight Q(l)=2^{4(k+1)} on stable type, Q(l)=2^{−4(k+1)} on unstable type. It is CONSTANT on each (type,k) block.

A clean step sends l by A to a kick input A l, then adds the exact total integer jump u. Write l'=Al+u, x=|u|_*, r=r(l), r'=r(l'). For a near jump x≤r/20, use 5.828<λ<5.829. Stable→stable has .12r<r'<.222r and hence k'−k∈[−4,−2]; unstable→unstable has 5.77r<r'<6r and hence k'−k∈[2,4]; stable→unstable has .12r<r'<6r and hence k'−k∈[−4,4]; unstable→stable is impossible because the unstable component remains ≥5.77r and the stable one is ≤.222r. (The round values deliberately broaden the actual interval.) Admit the ENTIRE block pair if it satisfies one of these three integer-offset rules, even when some of its entries are far. No entrywise mask is claimed unitary. There are at most 12 admitted blocks in each block-row and column, and Q(l')/Q(l)≤2^(-8) on every admitted block, including cross type. Each exact or already-cut kick block of the clean step, with any orthogonal aperture projections, has unweighted ℓ² norm ≤1+δ by compression (δ from the earlier exact Fourier-tail bound). Block Schur on the direct-sum Hilbert norms, with row and column sums ≤12·2⁻⁸(1+δ), bounds the admitted part.

### Far blocks with explicit constants
Every entry in a disallowed block has x>r/20, hence r'≤6r+x<121x and x>r'/121. Because 2^{k+1}≤8r, Q(l')/Q(l)≤(8r)^4(8r')^4. From r'≤6r+x and r≤6(r'+x) we get either bound 384^4(1+r)^8(1+x)^4 or the same with r' in place of r. Also (1+x)^4≤10^8 exp(x/20). For each column the prior exact relative Dyson series gives weighted nonzero-jump sum Σ_(u≠0)|K_(Al+u,Al)|e^{x/10}≤exp(1200|τ||Al|_*)−1≤15000|τ|r exp(15000|τ|r), since |Al|_*≤12r. For the row, use K^*=K at −τ, with row input l' and |l'|_*≤2r', giving the same bound with r'. These do not rely on total number of cells or jump cutoff. Since x>r/121 as well as x>r'/121, the first e^{x/20} factor can be charged against the moment at x/10 with an extra exp(−r/2420) or exp(−r'/2420). When |τ|≤10^(-65), −1/2420+15000|τ|<−1/2500; the maximum of (1+t)^9 e^(−t/2500) is <2·23000^9. Thus each weighted disallowed row or column absolute sum is at most
  384^4 × 10^8 × 15000 × 2 × 23000^9 × |τ| < 10^63|τ| ≤ .01.
This also holds after entry truncation or aperture projection. Ordinary Schur bounds the disallowed weighted operator norm by .01. The entire weighted clean step has ℓ² norm ≤12·2⁻⁸(1+δ)+.01<1/8 when δ≤1; physical τ is far inside the displayed margin.

### Time length, scalar, and full normalization
On aperture |l|_*≤R=2(J_0+4), Q has condition number ≤(8R)^8. For one blank of length B after trimming, undo Q only at its two ends. With aperture dimension d=O(R²), nonzero-label product norm gives complete trace bound
  d (8R)^8 (1/8)^B (1+δ)^m + N²mδ(1+δ)^m,
where J_0=ceil(240|τ|N+100(D+10)log(2N)), δ≤exp(−12|τ|N)(2N)^(−10(D+10)), and m is original. The second error is the true finite twisted End tail BEFORE sector projection, hence valid for the physical normalizations. Choose B≥((D+12)/log 8)log(2N) (plus bounded rounding allowance). This proves the announced fixed-τ short-blank statement. For q clean blocks and total B, replace (8R)^8 by (8R)^(8q) and multiply their contractions. The long-blank and C(0) theorem follows by B=m−O(logN) or B=m, respectively, at the literal fixed τ. For general |τ|≤10^(-65), a common cutoff with |τ| replaced by 10^(-65) gives a uniform exponential statement for the m−O(log N) band if desired. For the rest of the proof the coupling is the stated literal pin.


## 5. Fixed masks are enforced before Fourier extraction

### Aperture insertion is exact on the entire selected Fourier mask
Implement the prior exact total-jump cutoff J_0 for every actual finite twisted End product (full group of invariant twists, no multiplication-by-N quotient). Rotate the prescribed interval so its retained central segment of length B is the first block in propagation order; C(L^j a)=C(a), and rotate masks accordingly. Discard O(log N) positions at both ends of B_0 so for every a∈E the scaled centered lift v_j=NJ a_j needs no centering and b_j=0 all along B. This is uniform in a because it only uses homogeneous stable/unstable bounds from the endpoints in the centered square.

Now insert one and the SAME finite Weyl aperture projection P_R before and after each step of this fixed B-block for EVERY twist before taking the End trace (R=2(J_0+4)). P_R retains residues represented by integer |l|_*≤R, including scalar. This does not change ANY truncated individual Fourier coefficient with a∈E: expand a path with cut jumps and then perform the full Bloch character selection. The uniquely re-lifted integer path and affine correction have |l_j|_*≤R all times from the periodic Green bound; in the central block c_j=0, so the physical finite Weyl residue is exactly represented by the in-aperture l_j. Projection at those times can therefore delete no contributing monomial for a∈E. It cannot add monomials for any coefficient. This argument applies separately to every eligible direction, so it does not incur its cardinality, even though the projector is independent of a. All terminal phases and closing Weyl signs remained in the finite expression.

### Uniform suppression of the projected twisted trace minus its scalar
Inside the fixed B-block, the finite truncated and projected transfers are exactly the infinite zero-deck Weyl transfers compressed to P_R. Indeed a term with input and output l,l' of norm ≤R and |u|_*≤J_0 has l'=A l+u modulo N; ∥l'−Al−u∥_∞≤√2(7R+J_0)<N for the stated small coupling and N large, so there is no modular alias or folded extra sign. Its exact twisted coefficient only changes the generator Fourier coefficients by multiplication by e(u·S^t z), preserving their absolute values, reality in the Hermitian sense, skew-adjointness, and unweighted unitarity, for every allowed real z. Accordingly the dyadic clean norm proof holds uniformly at each step, including each signed cutoff. The scalar subspace is one-dimensional invariant throughout every factor. On it every factor, projection and terminal Weyl conjugation is the identity, contributing exactly 1 independent of twist. Elsewhere combine the B clean weighted steps, undo Q at its two ends only, and bound the rest by unweighted contraction with cutoff loss:
  sup_twist |F_projected,cut(z)−1| ≤ N² (8R)^8 8^(−B) (1+δ)^m.
The use of N² rather than aperture dimension is safe for the full End trace. For the original unprojected squared trace the true truncation error in the same uniform norm is ≤N² m δ(1+δ)^m. Ultimately a mask of Wiener norm O(N^p) incurs at most that factor on both estimates; choose B proportional to log N with enough slack. No claim that projection approximates the complete unmasked trace.

### Wiener norm of one prescribed clean cylinder on the full group
Rotate the interval to start at time 0. A centered lift x∈[-1/2,1/2)^2 has no wraps through B_0 iff L^(B_0)x lies in the same half-open square. The forward implication is immediate. For the reverse, L^j is a linear combination of I and L^(B_0) with nonnegative weights sinh((B_0−j)log λ)/sinh(B_0 log λ) and sinh(j log λ)/sinh(B_0 log λ); their sum is ≤1. Thus all intermediate centered lifts are the unwrapped ones, the half-open endpoints included. Consequently E is the conjunction of two endpoint row tests.

All G_m points are contained in the ambient square grid with denominator M=|det(L^m−I)|, since the inverse integer matrix has denominator dividing M. Write each centered coordinate x_i=n_i/M with n_i centered integer mod M. For a row r=(r_1,r_2) of L^(B_0), use auxiliary cyclic modulus P≥4M(1+|r_1|+|r_2|), so testing r_1 n_1+r_2 n_2∈[-M/2,M/2) is *exactly* an interval predicate on that auxiliary cycle; no wrap alias. The auxiliary interval Wiener norm is O(log(2P)) by the finite geometric sum. Each auxiliary character restricts to a product of two fractional characters on centered n_i: their normalized Fourier absolute sums are O(log(2M)) each, uniformly in the real frequency, by splitting the bound min(1,1/(2 dist(β−k,MZ))) into unit shells. Hence each row has Wiener norm O(log(2P)log²(2M)), and the conjunction O(m^6) since log P=O(m+B_0)=O(m). Restricting to the subgroup G_m cannot increase the norm: each ambient character restricts to a G_m character and coefficients can only coalesce. The argument thus covers genuinely full G_m, not just a specific invariant-subgroup or special parity Smith shape. This independently rederives the related clean-run control of mathematics/fixed-map/dense_boundary_jump_folding_20261127.md.

For the nonzero selection replace 1_E by 1_E−1_{a=0}; its Wiener norm differs by at most one, and the scalar Fourier contribution of the projected trace is killed. Finite Fourier inversion gives the claimed masked signed sum bounded by the mask norm times the two sup bounds in §2. For any v with polynomial Wiener norm, use v(1_E−1_0); its norm is controlled by submultiplicativity and its scalar coefficient is still tested with value zero. Polynomial time/re-mark factors can be absorbed where there is an exact displacement-dependent bounded-Wiener mask, not for arbitrary base-root masks.

## 6. The full cyclic union and its pattern measure

### Entrance marker eliminates overlap ambiguity
For nonzero displacement at least one wrap digit is nonzero: an entirely zero cyclic real lift satisfies L^m a=a in R² and hence is zero. Define E_j as “digit at j−1 is nonzero and next B_0 digits at j,…,j+B_0−1 are zero.” The union over j equals ℬ_m(N); all-zero label is absent. If q distinct entrance markers coexist, their zero intervals are pairwise disjoint and their start clocks are cyclically separated by ≥B_0+1. Therefore q≤m/(B_0+1) for every nonempty q-fold intersection. Apply ordinary finite inclusion-exclusion; its signed sum can be estimated by summing intersection bounds. No assumption of pairwise uniqueness of long blank starts.

### Use every disjoint interval in an intersection, with an adaptive jump cutoff
For fixed q and a set of q feasible entering clocks, rotate to the first retained central clean block, retaining the cyclic labeling of the mask. Trim T_0=ceil(log(100N)/log λ)+O(1) on both ends of each zero interval, and B=B_0−2T_0−O(1) true clean steps remain in each block. The central scaled coordinates equal v_j=NJ a_j without integer centering, so b_j=0 there and each deck is a multiple of N throughout every retained block, since c_j=v_j−A^jv_0=NJ(a_j−L^j a_0). This argument applies uniformly over every displacement in this intersection and does not require that intermediate raw decks vanish.

Choose
  J_q = ceil[240|τ|N + 20(D+40)(q+1)log(2N)],   R_q=2(J_q+4),
  δ_q ≤ exp(−12|τ|N)(2N)^(−2(D+40)(q+1)).
The Fourier cutoff per q is important; a predetermined logarithmic cutoff could exhaust its error budget against the q-linear Wiener loss. Take C_D≥10^4(D+40), enlarged by a fixed constant if needed. Since q≤2N/(B_0+1), eventually J_q<N/100 even for the largest feasible q, uniformly on the stated coupling range; thus √2(7R_q+J_q)<N. For each translated finite End product at every twist insert the low-Weyl aperture P_R before and after every step in all q retained blocks. For selected coefficients exact all-twist path lift gives |l_j|_*≤R_q and w_j≡l_j mod N there, so the projection retains every corresponding term after cutoff, just as in the one-cylinder proof. Elsewhere do not alter the product. At the projected blocks, finite entries have no modular alias and are precisely ordinary zero-deck compressions with translated-symbol phases. Even when c_j is a nonzero multiple of N in the relocated lift, this equality uses the finite centered representative w_j=l_j, and all reduction signs are already part of the original exact finite product.

After subtracting the exact scalar path 1, the weighted clean contraction 1/8 applies in each block to the non-scalar subspace; the fixed projection excludes no scalar and each kick preserves it. Undo the dyadic weight only at the two ends of each block. Thus the uniform projected squared-trace bound is
  N² ( (8R_q)^8 8^(−B) )^q (1+δ_q)^m.
The original unprojected cutoff contributes independent true error ≤N² m δ_q(1+δ_q)^m in sup over the full set of Bloch twists. The large C_D ensures both margins after applying the mask.

### Mask cost and exact summation
One entrance marker is the product of the prescribed B_0-zero test (norm O(m^6) by endpoint equality and the full group Wiener bound) and the complement of the preceding one-digit clean test (norm 1+O(m^6)). Thus the q-intersection has Wiener norm at most (C m^12)^q by submultiplicativity, regardless of its cardinality. It tests zero on the scalar label, so the scalar part of the projected trace contributes exactly zero. Multiply the two displayed norm bounds by this Wiener norm. For N large, all fixed coefficient constants and m<2N are absorbed; the choice of C_D gives interaction contribution ≤N^(−D−3q) uniformly q, and the given J_q gives the same for the true cutoff error. For example dim N², (8R_q)^(8q) and (C m^12)^q cost ≤N^(2+22q) eventually, while B≈C_D logN gives arbitrarily large decay per q, and 2(D+40)(q+1) powers in δ_q dominate N³ and the mask cost.
Now sum over at most m^q≤(2N)^q subsets of size q. Exact alternating inclusion-exclusion gives |Σ_{a∈ℬ} C(a)|≤Σ_{q≥1}(2N)^q·O(N^(−D−3q))=O_D(N^(−D)). If B_0>m the assertion is empty; if any intersection is geometrically inconsistent it contributes zero before all estimates.

The statement survives the original smooth time sum with its normalization (choose D with slack), and an extra fixed polynomial-Wiener displacement mask can also be included, by increasing D/C_D. It does not cover arbitrary subsets of base roots or the primitive-only analogue unless the corresponding aggregate subtraction is separately controlled (a per-direction deletion estimate is insufficient when summing exponentially many directions). It is about the exact full signed sum over nonzero displacements with a long clean block, not the even larger no-clean-block sector. It does not claim Sine₂ or pair-law closure.

### Stronger arbitrary location-and-length pattern test
At each cyclic clock j, define X_j(a)=0 if no threshold-B_0 entrance occurs, otherwise let X_j(a) equal the full length of that maximal clean run (between B_0 and m−1). For ANY deterministic bounded function H of the entire vector X=(X_0,…,X_(m−1)) with H(0,…,0)=0, the same signed bound holds uniformly:
  |Σ_a H(X(a)) C(a)| ≤ C_D ||H||∞ N^(−D).
Equivalently, the signed measure restricted to nonempty patterns and pushed forward by the *complete* list of marked run positions and lengths has total variation O_D(N^(−D)); not total variation before this pushforward. This includes arbitrary weights on the number, positions or exact sizes of the large blanks.

For S a subset of coordinates, write H_S(y_S)=Σ_(T⊂S)(−1)^(|S|−|T|) H(y_T,0). Then H(X)=Σ_(S≠∅)H_S(X_S), each H_S vanishes if any displayed y_j=0, and ||H_S||∞≤2^|S| ||H||∞. For fixed S of size q, expand over the exact positive lengths at the chosen entrances. At each such entrance, exact length ℓ≥B_0 is one zero-interval cylinder and two nonzero-digit tests (before/after), so its Wiener norm is O(m^18). All q truncated central intervals of length B remain disjoint, and the same q-dependent aperture and cutoff apply. Their margins still give O_D(N^(−D−4q)) for each assigned intersection: mask loss ≤N^(19q), aperture ≤N^10 per block, dimensional N², and δ exponent 2(D+40)(q+1). Counting at most m^q choices each for positions and lengths, with coefficients ≤2^q||H||∞, proves the bound. Additional fixed polynomial-Wiener displacement factors are possible with a changed D/start coefficient. A single bound on all complex-valued H gives the pushforward total variation by choosing phase per pattern, regardless of cancellation within the pattern.

## 7. Uniform estimates for one displacement

Let σ(a) count nonzero digits in the original centered wrap word. The [physical affinity estimate](physical_arithmetic_radical_suppression_20261204.md), §1 equation (2), gives for EVERY displacement at the literal pin
  W(a)=Σ_x |β_(x+a) β_x| ≤ C exp[C m/N² − c_τ σ(a)].
No rational-order assumption enters this section. When σ(a)≥m/(1000 log(2N)), this already gives the theorem (reduce c_τ by the factor 1000 and absorb m/N²).

It remains to handle 1≤σ(a)<m/(1000 log(2N)); σ=0 implies a=0 by homogeneous real recurrence. There are at most σ maximal zero intervals, using their immediately preceding nonzero digits. Retain every interval of length ≥100 log(2N). Discarding smaller intervals and the active clocks costs at most 101 log(2N)·σ <.102m. Trimming 4 log(2N)+O(1) at each end of each retained interval costs at most (8 log(2N)+O(1))σ. Thus there are q≤σ retained central intervals with total usable clean length B≥.8m for large N. At every retained central interval the scaled lift v_j=NJ a_j is already centered, so the affine deck after rotating to start of the first central interval satisfies c_j=v_j−A^j v_0 ∈N Z²; the physical finite Weyl residue w_j coincides with the integer aperture l_j modulo N. This is the exact multiple-clean-block all-twist argument, not approximate arithmetic.

Take a FIXED global cutoff J=ceil(240τN+1000log(2N)), R=2(J+4), which for large N satisfies √2(7R+J)<N. Its true error after the full twisted trace projection is ≤N²mδ(1+δ)^m, δ≤exp(−12τN)(2N)^(-100). For this individual selected coefficient insert the finite projector P_R at the q clean blocks (independently of twist) as in §5. Projection deletes no exact selected path after jump cutoff; scalar path does not contribute because a≠0. The complete projected nonscalar trace has uniform sup bound
  N² (8R)^(8q) · 8^(−B) · (1+δ)^m.
Here q log(8R)≤2m/1000 for all sufficiently large N since R≤N, whereas B≥.8m. This is exponentially small in m, and the true cutoff error is exponentially small in m at this literal fixed τ and m≤2N. The bound for the first branch and this exponential second branch prove the result. Exact arithmetic/winding identifications and dyadic operator contraction are the separately audited prerequisites; no extra structural conjugacy smoothness estimates occur.

For a≠0, the primitive or same-cycle root removal per a changes C(a) by O(e^(−cm)): at most O(m λ^(m/2)) labels solve period or same-cycle constraints, while the Gaussian sector supplies |β_x β_(x+a)|≤C exp[−m(log λ−.001)]. This removal can be summed only over a suitably small family, not over the complete exponentially large union of all no-long-block or all long-block displacements. Polynomial weights are absorbed in the exp(−cτ m/log N) output. The scale exp(c_τ m/log N) is still far below |G_m|≈λ^m, which is why this does not evaluate the full signed interference.

### Entire low-wrap-support region also has exponential ℓ¹ bound
In the low-support branch σ≤m/(1000 log(2N)) each coefficient is actually O(exp(−c_τ m)), before the transition to the high-support bound. A wrap word determines its displacement uniquely by the periodic real recurrence; its nonzero alphabet has at most 80 letters. Therefore the entire branch has at most Σ_{k≤m/(1000 log(2N))} binom(m,k) 80^k = exp[O(m log log N/log N)] = exp(o(m)) elements. Summing the exponential individual bound over the whole low-support sector still gives O(exp(−c'_τ m)), including fixed polynomial weights and per-direction primitive excision. This is a stronger absolute summed statement for this specific low-support region only, not for a full union that includes medium/dense wraps.

## 8. Exact finite interface replays

From the repository root:

```sh
python3 computations/verification/logarithmic_blank_weyl_replay_2026-12-04.py
node computations/verification/logarithmic_blank_pattern_replay_2026-12-04.js
```

The Python Fraction/integer replay checks 8,640 character/lift cases,
144 affine recurrences, and 122,500 Weyl sign cocycles. The BigInt
replay checks 81,924 cyclic word/threshold pairs, 86,815
inclusion-exclusion terms, 2,760 deck gauges (2,040 genuinely nonzero
multiples of N), and 2,616 adjacent step covariances. These tests
do not certify the physical phase cancellation or the asymptotic
norm estimates; those are analytical steps above. This packet does
not add a Lean formalization.
