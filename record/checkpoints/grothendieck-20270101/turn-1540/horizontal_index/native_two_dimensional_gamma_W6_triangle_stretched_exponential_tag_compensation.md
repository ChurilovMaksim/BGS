# Two-dimensional exact gamma duration multipliers for the full finite W6 triangle: stretched-exponential selected tag compensation

**Native scope and result.** Extend the independently reviewed *literal original fully matched finite reflected* five-tag compensation 9a3310d4 from D=o(log N) to polynomial aggregate D_+≈N^α, any fixed 0<α<1/6, retaining actual endpoint density/phase corrections. The signed two-dimensional duration multiplier preserves the full direct/reflected/strict parity triangular response, with ABSOLUTE combined residual -8/3+o(1) while the plus-only completed library grows ≥exp(c N^α). This is a new scalable actual selected cross-profile compensation in the original W6 representation, not a transfer of polynomially many dense quantum attenuation marks (those earlier errors were only sublog), not all unmatched profile coverage, not full BGS. Uses the proved direct gamma contour kernel mechanism 13931805 and exact common-diagonal arrays 80131a81, e847ad38; the crucial new step is two independent numerator/slack degree multipliers, including exact Pascal differences, small numerator regime and cutoff-pair operator killing the constant residual.

## 1. Exact arrays as product gamma multipliers (no binomial replacement)

Write d=ceil(N^(2/3)/4), k=l+r where l≥1,r≥0. For a hook s_(l,1^r), declare all duration-binomial coefficients zero outside their actual supports. Define analytic hook germ and row germ

    S(u,v)=Σ_(l≥1,r≥0) s_(l,1^r) u^(l−1)v^r,
    B(u,v)=(u+v)S(u,v)=H(u)/H(−v)−1.                    (1)

Exact hook identity; Z1=0 so B starts degree2, including the actual k2 library (independently verified 9a3310d4). S analytic on bidisk whenever H,H^-1; apparent denominator u+v removable. Indeed S=[∫_0^1 H'(−v+s(u+v)) ds]/H(−v), convex disk segment. On fixed smaller bidisks all derivatives under consideration bounded exp(CD) if log H bounded O(D) on larger disk.

For positive integer q,j define W_q=q/d, W_j=j/d and the two exact scalar multipliers on nonnegative integral degree n:

    f_q^-(n)=q^{-n} Γ(q−(d−1)n)/Γ(q−dn),
    f_j^+(n)=j^{-n} Γ(j−(d−1)n+1)/Γ(j−dn+1).           (2)

On their physical supports q≥dn+1 and j≥dn respectively for n≥1, these are products ∏_{a=0}^{n−1}(q−dn+a)/q and ∏_{a=1}^n(j−dn+a)/j. Set zero for unsupported n≥1, values n=0 unity (q≥1); if j=0 only n=0 survives. For large q,j use their analytic gamma interpolation near degrees0 as in §2 below. Both exact supported products between0 and1 since d≥1. Let F_q^-,F_j^+ act diagonally on powers u^n,v^n respectively by these multipliers, including the total source cutoff k≤K imposed on the originating hook. Evaluation at u=q/N,v=j/N always understood with actual q,j nonnegative integers (for q' shifts below, still ≥cN in the high band).

The exact arrays of e847ad38 Eqs3–4 are

    c1=s_r l! r! N^-k binom(q−ld−1+l,l) binom(j−rd+r,r),
    c2=s_r (l−1)! (r+1)! N^-k binom(q−(l−1)d−1+l−1,l−1)
                                             binom(j−(r+1)d+r+1,r+1),
    c3=k s_r (l−1)! r! N^-k binom(q−ld+l−1,l−1) binom(j−rd+r,r).

Thus the EXACT increment1 common row c=Σ(c1+c2) over physical hooks k≤K is F_q^- F_j^+ B(u,v), by (2). The exact cutoff rectangle pair row has

    N c_cutoff(q,j)=F_(q−d+1)^- F_j^+ A((q−d+1)/N,j/N),
    A(u,v)=(1+u∂_u+v∂_v)S(u,v)
          =[u R_u+v R_v]/(u+v), R=H(u)/H(−v).          (3)

Indeed n=l−1, q'−nd−1+n=q−d(n+1)+n, and the extra k factor equals one plus degree of S. Last identity follows Euler derivative and homogeneity of 1/(u+v). This is crucial: if R suppressed to0 with derivatives, cutoff row A also suppressed, rather than inheriting an unwanted constant. No unproved cancellation at cutoff edges used.

**Exact finite differences.** Pascal at interior q support gives for any fixed a=0,1,2,

    N^a Δ_q^a c(q,j)
      =F_(q−a(d−1))^- F_j^+ [∂_u^a B]((q−a(d−1))/N,v). (4)

For c1 q exponent l, lowering degree to l−a introduces q shift a(d−1) as is immediate from the top binomial integer q−ld−1+l. If l<a this term zero. c2 same with exponent l−1. Formula valid uniformly when all relevant q in interior (true q≥cN, Kd=oN). For j differences at seam j≈N/2, analogous j'=j−b(d−1); hence

    N^(a+b) Δ_q^a Δ_j^b c
       =F_(q−a(d−1))^- F_(j−b(d−1))^+ [∂_u^a∂_v^b B]
             ((q−a(d−1))/N,(j−b(d−1))/N)

when supports interior (we use b≤1 only there). Same with c replaced by N c_cutoff, B by A and q additionally shifted d−1. No finite differences in j at its near-zero support discontinuities are asserted; the triangle never needs those. For fixed small q step h=d or d−1, differences can sum exact forward unit differences, keeping q shifts O(d). Truncation total original degree k≤K corresponds to derivative germ cutoff degree k−a−b, or k−1−a−b for A; analytic tails remain exponentially small by same Cauchy radius.

## 2. Two one-dimensional gamma kernels and small-numerator alternative

The direct theorem 13931805 §§1–3 (independent PASS) establishes for its f(k) the two-sided analytic interpolant, gaussian real bound/complex growth and tapered Poisson kernel. Exactly the same proof applies to both (2) with general large integer q or j: log gamma ratio integrated over length n gives

    log f(n)=n log(1−n/W)+O((|n|+1)^2/q)

(or denominator j). Right half-plane arguments on |n|≤3δW, exact f(0)=1, leading −n²/W. Hence for both signs analytic interpolation on rectangle |Re n|,|Im n|≤2δW gives |f(x+iy)|≤C e^{−c x²/W+C y²/W}. Truncate at half-integer M≈δW with same analytic double-zero taper [1−(n/M)^(2L)]², L≈aW (small a), extend by zero, Poisson plus horizontal contour/vertical endpoint estimates exactly as 13931805. Thus each kernel P_W(θ) has exact integral1, possibly complex, and

    |P_W(θ)|≤C√W e^-cWθ²+C e^-cW,  ∫|P_W|≤C.         (5)

For q≥cN, W_q≈N^{1/3}; when j≥εN with fixed ε>0, also W_j≈N^{1/3}. In these regions D=o(N^{1/3}) ensures K=A D<M/2 for both. The exact product multiplier of any analytic two-variable germ of degree cutoff K on fixed bidisk (radius>2.1, bounds e^{CD}) equals its product angular convolution with these kernels up to e^-cD+e^-cW+CD via joint Cauchy tail. Proof simply extract each degree and taper error; at most polynomial K additional coefficient count absorbed by choosing A large. At full polynomial D, we take K=A D and actual maximal source count m/d≈N^{1/3}≫K. Negative interpolation degrees never couple to analytic germs, no unphysical source clocks. All derivative germs fixed order analytic bound e^{CD} and same reasoning.

When v=j/N SMALL (0≤v≤ε), do NOT apply a j gamma kernel with small W_j. Use exact f_j^+(n)∈[0,1] with exact support/zero extension. If analytic g(u,v) after q signed convolution is bounded F on circle |v|=v0>ε, then its v-multiplied value at real v≤ε is ≤F/(1−ε/v0) by coefficient Cauchy and f≤1. This works even j=0 (constant only) and even K>j/d. For relative estimates on fine H at tiny v also use coefficient Cauchy radius 2v if v>0; at v=0 just constant. No approximating small j binomial by powers, and no multiplying a physically unsupported degree. All estimates uniform even within O(dK) of numerator support onset.

## 3. Combined negative five-tag row suppression (D=o(N^(1/3)))

Use actual fine plus group H_+ and disjoint coarse group with negative relative five-cycles only, as in full W6 9a3310d4. Aggregate H_hat(z)=H_+(z) exp(Z5 z⁵/5), Z5=−p⁵D5+o(D5), D5=L0 p^-3 D_+, p fixed small and L0 fixed sufficiently large. All actual local endpoint density factors and phase corrections RETAINED; uniform chart log law for fine H and actual coarse tag coefficient already established. Let D=D_++D5 comparable D_+. For high output t=m/N∈[1.25,1.75], everywhere in exact triangle response q/N lies in a fixed positive interval [a,b] with a e.g. .2,b<1.8, and j/N∈[0,.6], including O(d), O(light shift) perturbations used below. The fifth exponent q_tag=(u⁵+v⁵)/5 has real part uniformly >c on a SMALL fixed pair angular neighborhood around positive real u,v (u≥a), and also when |v|≤v0 with arbitrary v angle, choosing v0<a/3 and small u angle. Fine ratio log bounded O(p² D_+)+o(D) in fixed disk (actual uniform analytic pressure law), so choose L0 for strict negative margin also these neighborhoods. Thus

    |R_hat(u,v)|≤e^-cD

on these regions; its fixed partial derivatives ≤D^C e^-cD by log derivatives, including first/second u and j seam derivatives. A=(uR_u+vR_v)/(u+v) also exponentially small with its needed derivatives there, since |u+v|≥c within those neighborhoods. Globally on fixed bidisks R,B,S,A and derivatives ≤exp(CD), with S analytic by (1).

Apply §2 signed product gamma convolution for j≥εN with fixed ε<v0/2. Uniform gaussian angular kernels suppress far angles by exp(−cN^{1/3}+CD), near angles exponential D suppression, both vanish absolutely if D=o(N^{1/3}). For j<εN use q convolution on |v|=v0, same suppression uniform in v-angle; then exact small-j coefficient bound. Crucially gamma preserves constant at degree0 EXACTLY; B=R_hat−1, so subtract1 only after transforming R_hat. Truncated physical B degree≥2 (Z1=0) extends analytically with constant0; comparing B to R_hat−1 introduces degree-zero −1 and +1 exactly algebraically, no spurious physical k0 cycle. Therefore for polynomial D≈N^α, 0<α<1/3, uniformly physical rows (including all shifted q/j above)

    c(q,j)=−1+O(e^-c'D),
    N Δ_q c, N² Δ_q² c, N Δ_j c=O(e^-c'D) (j seam),
    N c_cutoff(q,j)=O(e^-c'D).                            (6)

Here finite K tail e^-cD and all gamma taper/far errors absorbed. If needed same bounds for fixed scaled cutoff derivatives via (4). This is absolute signed row suppression despite each raw term of enormous possible magnitude.

## 4. Exact finite triangle of combined library, with actual light tail

Use original R-matched finite coefficient representation 80131a81 (do not multiply R twice), actual L_N light coefficients uniformly exp decaying on fixed tridisk. For polynomial D=N^α, k≤K=A D, cannot truncate light at C logN by naive absolute envelope; instead take light total shifts ≤N^γ with α<γ<1 (e.g. any within α<γ<1/3 for α<1/6). Beyond cutoff exact exponential decay exp(-cN^γ) beats exp(O(Klog N)) times polynomial overall unsigned coefficient envelope up to physical output≤2N. This envelope follows crude true source positive weights and finite duration/permutation/mark entropy; no extra unbounded root pressure. All output clocks nondecrease input under triangle, so truncation legitimate. Within retained light shifts, q,j positions differ by at most O(N^γ+d) and normalized ranges still as §3. Strict parity of N−a1−a2 retained for each light monomial.

Apply exact increment-one rectangle to (6), with physical original j indexing as e847ad38. Full direct rows c(q,j)=−1+exp-small. Full reflected rows c−(V1+V2−2)Δ_q c+(V1−1)(V2−1)Δ_q² c=−1+exp-small (multipliers at most O(N),O(N²)). Counts each full branch N/2+O(N^γ+1); normalized output K_N(m)/N→−1. Odd seam exact c−(ab+N)Δ_q c has normalized O(1/N)+exp-small; even seam a_Lb_L[c(q,L)−c(q+1,L−1)] cancels constants and O(N exp-small). Cutoff pair full/partial rows may now simply bound absolutely: each output numerator derivative weight ≤N², row c_cutoff≤N^-1 e^-cD, O(N) rows and O(1) corners/branches; after divide N gives O(N e^-cD)→0 (polynomial D). No strict parity or equality corner dropped; all are included in exact original triangle, exponential bound makes cutoff/seam negligible. This avoids needing a large-D absolute coefficient difference estimate. Summing actual light coefficients uses their total L_N(1,1,1)=1 and uniform abs sum, hence same -1. Thus combined library genuine canonical response −8/3+o1, including k2 (if removed its explicit actual quadratic residual can be analyzed separately; we keep it).

Physical errors: actual fixed literal β and exact local endpoint-density-corrected connectors of 1403c484, full primitive excess profile and own-name matched spectator completion 4c38a132. KEEP each actual r_h^u,r_h^s (cannot drop at polynomial D). Their local uniform relative 1+O(N^-3/2) suffices for log laws and bounds; no N^-3/2 multiplied by exp(D logD) discarded. Good-source and full-branch/finite-shadow/atom transfer errors exp(-c√N+O(KlogN)) and spectator own-name errors exp(-c d_*+O(KlogN)); physical normalized triangle polynomial factors harmless. Thus absolute o1 for K=O(N^α), α<1/3 (even <1/2 for errors, physical cutoff stricter). The local true global class, exact all-free duration and complete R+L remain original W6, not quantum soft aperture (none needed).

## 5. Fine plus-only original complete triangular positivity for D=o(N^(1/6))

To claim actual large negative tagged complement also need original positive full W6 fine selected response at this polynomial size. The direct gamma lemma 13931805(ii) alone does not control reflected row derivatives; here separate positivity proof. Let fine H=H_+ with log H/D→h_p(z)=−pz−log(1−pz) uniformly on disk>2.1, real positive H, fixed small p. On real compact u∈[a,b], h_p'>0 and analytic derivative convergence give cD≤(log H)'(u)≤CD with fixed c,C>0; log derivatives higher O(D). On |v| small, Z1=0 and analytic log bound give |log H(−v)|≤C D |v|². Define E(v)=1/H(−v). Real fine ratio R(u,v)=H(u)E(v). The expected direct main integral

    J_D(t)=∫_0^(1/2) R(t−v,v) dv

satisfies J_D(t) ≍ H(t)/D uniformly high t. Indeed near v≤1/D, R≈H(t)e^{-O(1)}; on small fixed v interval u shift decreases log H by ≥cDv and |log E|≤CDv², and farther v the fine limiting real rate h_p(t−v)−h_p(−v) strictly less than h_p(t), uniform gap. (Here h_p(−v)>0, derivative negative.)

Let D=N^α, 0<α<1/6 so q gamma kernel relative estimate D/√W_q→0 (W_q≈N^{1/3}) applies uniformly. Choose light cutoff N^γ with α<γ<1/3; shifts q by O(N^γ) or d create relative H change exp(O(D(N^γ+d)/N))=1+o1. For a fixed retained light monomial first analyze DIRECT increment1 rows q=m−a0−j, v=j/N.

**Near direct endpoint v≤M/D** (fixed M arbitrary large): q-multiplied H(u)=H(u)(1+o1) by gamma relative positivity (13931805(ii), using constant term and signed complex kernel). For v>0 tiny, Cauchy at radius2v and exact f_j^+(n)≤1 give v-multiplied E(v)=1+O(D v²)=1+O(M²/D); this includes v=0 by constant. Indeed log E analytic Z1=0, sup|E−1|≤C D v² in this window. Exact separability R=H(u)E(v), product multipliers (degree cutoff errors exp-small) hence c(q,j)+1=H(t−v)(1+o1) uniformly. Both H ratios and exact gamma coefficients real on real data so no hidden sign. Thus direct near-endpoint rows give their genuine positive integral with relative o1.

**Small v tail M/D≤v≤ε** for fixed sufficiently small ε: q factor still bounded C H(u), v multiplier absolute Cauchy at radius2v gives ≤C exp(CD v²). So |c+1|≤C H(t) exp(−cDv/2), choose ε small. Summing normalized rows from M/D yields ≤C (H(t)/D)e^-cM, uniformly t. **v≥ε:** both gamma kernels localized with widths W^-1/2 and D=o√W, product relative estimate for H(u)E(v) gives bounded ratio and fixed exponent gap below H(t), hence o(H(t)/D). Let M→∞ after N to conclude normalized full direct increment1 sum =(1+o1)J_D(t). The subtracted −1 row B differs by O(1) after normalization, negligible versus H(t)/D. Direct Riemann error controlled by derivative O(D) times envelope H(t), absolute O(D H(t)/N)=o(H(t)/D) since D²/N→0. Light shifts relative change o1 uniformly; missing/extra end rows near j≈N/2 exponentially smaller. Thus common direct main for all retained light monomials (not merely positive sum of light terms).

**Reflected row and exact seam derivatives:** u=t−1+v+o(1), v∈[0,.5+o], fine ratio rate max h_p(t−.5)−h_p(−.5)<h_p(t) uniformly (as e847ad38), fixed positive exponential gap. For v≥ε, localized q/v kernels bound R and fixed scaled derivatives by poly(D) times H(u)E(v), relative factor bounded: complex angular derivative costs exp(CD(|θ_q|+|θ_j|)), integrable uniformly D=o√W. For small v use q kernel on H^(a), |H^(a)|≤C D^a H(u) exp(CD|θ_q|), and v Cauchy ≤exp(CD v²) as above; u≤t−1+ε+o, fixed gap even after small ε correction. Formula (4) shifts by O(d/N), negligible or bounded exponent o1. Thus entire exact reflected increment1 and strict parity-seam terms are at most polynomial N times exp(D[h_p(t)−η]+oD), negligible versus J_D(t), even without a separate limiting parity polynomial. Both even and odd formulas still EXACTLY included; no averaged parity. L_N actual signs irrelevant in this exponentially dominated sector.

**Cutoff d,d−1 pair:** use formula (3) and derivative analogues. On direct rows (small v or ≥ε), A=(uR_u+vR_v)/(u+v), denominator bounded near q angular peak and small v disk as before; on full disk analytic from S, growing exp(CD) far tail. For fixed a≤2, exact scaled q differences obey |N^{a+1}Δ_q^a c_cutoff|≤C D^{a+1} H(t) e^-cDv/2 on small direct v; for v≥ε exponential gap (and -1/homogeneous part identically killed in A). Proof same convolution/Cauchy on derivative of A with H derivative O(D^a H), E derivative norm polynomial D and small-v analytic Cauchy radius, explicit numerator vR_v prevents singular v factor. Fully direct combined cutoff response = d² c_cutoff(q,j)−(d−1)² c_cutoff(q−1,j). Use exact difference bound, get small-v row ≤C (dD/N +d² D²/N²) H(t) e^-cDv/2. Normalized sum is o(J_D(t)) since dD/N→0. Far direct v exponentially smaller. Other fully reflected and partial/seam cutoff rows have u=t−1+v+O(d/N+light/N), or direct u≈t−.5 near partial seam, hence same FIXED exponent gap, and individual derivative weights polynomial N; their total negligible against J_D. This preserves exact d,d−1 strict seam while no longer relying on absolute error N^-1/3 times exp(CD). For combined suppressed §4 all cutoff/edge rows exp-small; here positivity uses relative direct estimate and far-gap instead of a crude absolute cancellation bound.

Putting together, for every retained light monomial, its full actual finite completed row K_N(m)/N = (1+o(1)) J_D(t) uniformly light shifts, with exact finite response at both parities. Sum actual light coefficients: abs norm O(1), total value1, and discarded tail exponentially small as §4. Thus actual plus-only normalized canonical subtotal W_+≥exp(cD) (indeed positive rate governed h_p(b), b=7/4), integrating positive interval of w. Physical good/local density and spectator errors unchanged as §4, with fixed same full sparse linked group.

## 6. Consequence and strict boundaries

Let D_+≈N^α for 0<α<1/6, D5/D_+=fixed L0 p^-3, actual disjoint chart groups in genuine return-free packing (N/polylog available), k≤A(D_++D5)≪N^(1/3). Use all arbitrary upper/lower target permutations, include valid k=2, all matched spectators of each literal primitive excess name profile, exact finite reflected triangle and actual L_N. Then §4 proves combined five-tag allowed-number library W_combined=−8/3+o(1) ABSOLUTELY, and §5 proves its zero-tag plus-only W_+≥exp(cN^α). Exact class restriction tags on disjoint chart colors and unique physical cut recovery as 9a3310d4/1403c484 therefore give

    W_≥1tag = −W_+ −8/3 + o(1).

This is actual stretched-exponential selected **full original W6 finite triangle** cancellation, stronger scale than the earlier sublog 9a3310d4 and different from direct-only gamma 13931805. Negative tag uniform suppression can even operate for D=o(N^1/3) polynomial independently, but above α<1/6 is required here for proved positive plus-only relative transfer. Do not extrapolate physical dense quantum soft-return polynomial-size marked error (c31114fd only sublog), no extension to D≥N^1/3 violating duration cutoff, no full unmatched profile exhaustion or BGS universality. The genuine new signed mechanism is two-dimensional exact duration smoothing preserving a tagged residual under ALL finite direct/reflected/strict parity operations, with homogeneous cutoff-row cancellation, not blind coefficient replacement amplified by huge pressure.

## Bounded exact coefficient controls

`verify_two_dimensional_gamma_W6_triangle.py` SHA `e3643d25a749eed1e4a85741580a8c10ac1b11f97d0bb979b1ceba5621d3fb20` verifies 3000 exact binomial product arrays, 1493 cutoff arrays, 4300 interior Pascal shifts, including 234 unsupported numerator/source cases, 200 exact homogeneous constant cutoff cancellations, and 210 high precision gamma interpolation/product comparisons (max error 1.82e-71). The cutoff identity uses q≥d (automatically true in actual high band q≥cN); for the irrelevant q=d−1, l=1 zero-degree edge, the zero-support binomial convention would differ from treating q'=0 constant multiplier universally. We explicitly do not extend (3) to that unsupported low-q edge. Normal/optimized replay byte-identical JSON SHA `44a9b0f3025ad96742b79cbd6fb06848037cb27c6595d968f9e1bd594e7d83f2`. This verifies exact bounded algebra only, the uniform analytic localization and physical envelope proofs are given separately above. Earlier independent finite strict triangle/light parity checks for k2 in f3ebd946 remain applicable, with no omission of the valid quadratic class.
