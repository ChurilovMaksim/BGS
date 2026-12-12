# Eight interleaved cuts: exact winding, hidden recurrences and minimal translated pieces

**BGS-TRACE-602.** 12 December 2026. This treats one connected eight-cut reconnection of the **original physical map**. It compares genuine positive geometric weights and the minimum number of oriented contiguous translations needed to match two classical orbits. It does not evaluate signed primitive interference or the uncut spectral form factor. Companion exact replay: [exact replay](../../evidence/executions/20261212/native-eight-cut-winding/README.md). The two-swap symbolic estimates are in [the two-swap winding and threshold theorem](physical_native_interleaved_winding_threshold.md); the needed extensions are justified here.

## 1. Scope and the concrete switch

Use the physical orbit map F in the inverse convention, fixed τ=10⁻⁸⁰. Write L=((3,−4),(−2,3)), λ=3+2√2, H=log λ. In the eigenbasis E with columns (√2,1) and (−√2,1), L is diag(λ⁻¹,λ). Use the flat quotient sup norm in these coordinates unless otherwise stated. The conjugacy χ sends L to F; J=χ⁻¹. Define
\[
 B_\pm=\lambda\pm10^{-70},\qquad \alpha=H/\log B_+,\qquad
 \gamma=\log B_-/H,\qquad \eta=3\cdot10^{-70}.
\]
Take odd N and m comparable to N. Let x be a rooted physical m-periodic point, X=Jx, with xᵢ=Fⁱx. Cut the orbit in eight nonempty forward arcs of lengths
\[
 (a,b,c,d,e,f,g,h),\qquad t_0=0,\quad t_i=\text{sum of the first }i\text{ lengths},\qquad t_8=m.
\]
Use h≥m/8 after choosing a long closing gap. Test four transpositions by requiring
\[
 \operatorname{dist}(x_{t_i},x_{t_{i+4}})\le\delta,\qquad 0\le i\le3.
\]
The product σ=(0 4)(1 5)(2 6)(3 7) sends arc i to i+5 mod 8 after the original successor. It is connected, and we root the partner with arcs
\[
        4,1,6,3,0,5,2,7.
\]
The last arc is aligned. A nearby periodic shadow y exists and is unique at small uniform tolerance for large N. We do not replace the target by a product of traces. In particular three transpositions on six cuts are not an analogous connected example: the successor times three swaps has positive sign but a six-cycle has negative sign. Fully interleaved six cuts give two cycles, not one.

For a fixed small tracking tolerance ε>0, define the complexity of (x,y) to be the minimum number of cyclic intervals on which a bijection π of the m dates is a translation, subject to dist(yⱼ,x_{π(j)})≤ε at every date. A globally constant translation counts as one piece. The definition allows cyclic rotations, arbitrary cut positions and every forward reordering; it does not allow reversal, omission, or reuse of dates. Changing either root only rotates the matching. For sufficiently small fixed ε all conclusions below hold for sufficiently large N. They also hold for tolerances decreasing to zero that include the exhibited O(δ) matchings.

**Concrete theorem.** Put δ=R/√N with R>0 fixed. Let
\[
 L_0=\left\lceil9\log N/(H-4\eta)\right\rceil,\qquad
 a=c=d=7L_0,\quad b=1,\quad e=a,\quad g=c,\quad
 f\in\{1,2\},\quad h=m-2a-2c-b-d-f .
\]
The total time m is identical in the two cases. Increasing f by one shortens h by one. Let M_f be the sum of |β(x)|², or of |β(x)β(y)|, over rooted sources satisfying the four tests with primitive source and target and distinct unrooted orbits. Then, with ι=10⁻⁶⁸ and constants independent of N and the chosen m in the fixed band,
\[
 N^{-3-\iota}\lesssim M_1\lesssim N^{-3+\iota},\qquad
 N^{-4-\iota}\lesssim M_2\lesssim N^{-4+\iota}.
\]
Except for sources of total positive weight O(N⁻⁷), the minimum is exactly **four** pieces for f=1 and **seven** pieces for f=2. Here “mass O(N⁻⁷)” refers to the same positive weighting and may be zero. In particular the restricted masses at those exact complexities have the same two-sided powers. These are two different marked families, not a statement that every single orbit changes complexity on moving a cut. The mass is rooted, not a count of distinct pairs over many schedules. The fixed coupling does not justify replacing the stated tiny exponent intervals by exact integer exponents.

## 2. General winding and its rank

Set pᵢ=tᵢ₊₄−tᵢ, G=gcd(p₀,p₁,p₂,p₃), T=t₇, D=Lᴳ−I. Let vᵢ be the small bare lift of L^{tᵢ}(L^{pᵢ}−I)X modulo the integer lattice; each has size O(δ^α). Define the integer matrices
\[
 C_i=L^{t_i}(L^{p_i}-I)D^{-1},\quad
 q=(e+b+g+d,\ b+g+d+a,\ g+d+a+f,\ d+a+f+c),
 \quad s=(a+f+c,\ f+c,\ c,\ 0),
\]
\[
 B_i=(-1)^i L^{s_i}(L^{q_i}-I)D^{-1}.
\]
Indeed q=(p₁−p₂+p₃, p₀−p₂+p₃, p₀−p₁+p₃, p₀−p₁+p₂); this integer coefficient matrix has determinant +1, so gcd(qᵢ)=G. The geometric sums are integral and all these matrices commute.

Let Y=Jy and E₀ be the small lift of Y−L^{t₄}X. Along the reordered word the jumps at the ends of its eight arcs are
\[
       -v_1,\ +v_2,\ -v_3,\ -v_0,\ +v_1,\ -v_2,\ +v_3,\ +v_0.
\]
The bare shadow errors obey Eⱼ=L Eⱼ₋₁−jumpⱼ over the reals: all terms are small by continuity and lattice injectivity. Sum around the cycle and add (Lᵐ−I)v₀. Collecting each jump gives
\[
 \boxed{ (L^m-I)(v_0+E_0)=L^{m-T}D\,\mathcal H,\qquad
           \mathcal H=\sum_i B_i v_i\in\mathbb Z^2 .}
\]
To see integrality independently, use ΣBᵢCᵢ=0. This polynomial identity follows by expanding the four products, or telescoping the same jumps before reduction with every vᵢ replaced by L^{tᵢ}(L^{pᵢ}−I)X on the plane. In that formal expansion the underlying source need not be periodic: the unreduced difference between the returned and initial source is (Lᵐ−I)X, exactly the term removed in comparing the two paths. As v₀+E₀ is a small lift of Y−X, physical **aligned equality** is equivalent to 𝓗=0.

For clarity, the internal offset is not determined by 𝓗. The subtractive Euclidean algorithm Lⁱ−I−L^{i−j}(Lʲ−I)=L^{i−j}−I and the unit L show that there are integer commuting polynomial matrices Uᵢ,Vᵢ with ΣUᵢCᵢ=ΣBᵢVᵢ=I. Regard C,V as block columns and U,B as rows. Then t=Uv equals DX mod 1, and
\[
 k=v-Ct\in\mathbb Z^8,\qquad Uk=0,\qquad Bk=\mathcal H .
\]
The lattice ker U is a rank-six direct summand, and V−C(UV) gives a right inverse of B on ker U. The aligned winding is therefore a surjective rank-two quotient of this abstract lattice, with a rank-four kernel. This is a rank assertion about integer offsets, not a claim that every integer vector is attainable at the chosen small cutoff.

A useful general obstruction follows from the integer pair minors Hᵢⱼ=Cⱼvᵢ−Cᵢvⱼ. Their zeros are the equivalence classes of equal Cᵢ⁻¹vᵢ. For i<j reduce the minor by replacing G in both coefficients by gᵢⱼ=gcd(pᵢ,pⱼ); the result is still integral, with exactly the same vanishing. If max |vᵢ|≤r, its stable component is O(rλ^{-tᵢ}) and unstable component O(rλ^{tⱼ₊₄−gᵢⱼ}). Every nonzero integer vector n has |n_s n_u|=|2n₂²−n₁²|/8≥1/8. Consequently a nonzero minor forces
\[
 r^2\lambda^{W_{ij}}\gtrsim 1,\qquad
 W_{ij}=t_{j+4}-t_i-\gcd(p_i,p_j).
\]
If 𝓗≠0 the zero-minor graph cannot be connected. Thus the same necessary inequality holds with W equal to the minimum over spanning trees of their largest edge weight. The next example shows why testing only that graph can miss internal windings invisible to the final partner.

## 3. Two paired lengths: which windings survive

Now let e=a and g=c. Set
\[
 P=a+b+c+d,\quad Q=a+f+c+d,\quad G=\gcd(P,Q),
 \quad W=P+f-G=Q+b-G.
\]
Here p₀=p₁=P, p₂=p₃=Q. Write A=Lᵃ, Z=Lᶜ, C=(Lᴾ−I)D⁻¹, B=L^{a+b}(L^Q−I)D⁻¹ (from now on C and B without indices are the two scalar blocks). Define
\[
 j_0=Av_0-v_1,\qquad j_2=Zv_2-v_3,\qquad K=Bv_0-Cv_2 .
\]
All are integral. The exact winding reduces to
\[
 D\mathcal H=L^{f+c}(L^P-I)j_0+(L^Q-I)j_2.
\]
For max |vᵢ|≤r small enough, **𝓗=0 iff j₀=j₂=0**. In fact |(j₀)_s|≤(1+λ⁻ᵃ)r, |(j₂)_u|≤(1+λᶜ)r. If the two outer contributions canceled, the unstable equation would give |(j₀)_u|≲rλ^{-b}, since Q−P=f−b. The irrational product bound forces j₀=0 and then j₂=0.

When f=b, C=I, B=L^{a+b} and one can write j₁=Lᵇv₁−v₂. Then K=Lᵇj₀+j₁ and 𝓗=L^{b+c}j₀+j₂. A nonzero j₁ alone does not move the aligned partner. In either case nonzero aligned winding requires
\[
 r^2 \lambda^{\max(a,c)}\gtrsim1.
\]
This follows by applying the product bound to either outer integer. In particular a long middle gap alone cannot create a distinct partner, even if it admits many nonzero internal offsets.

## 4. Haar volume hierarchy

For bare Haar X let V(r) be the measure of the four bare tests |vᵢ|≤r, and V₊ the part with nonzero aligned winding. Uniformly for sufficiently small r,
\[
 \boxed{ V(r)\asymp \mathcal V(r)
 :=r^2(r^2+\lambda^{-a})(r^2+\lambda^{-c})(r^2+\lambda^{-W}). }
\]
If r²λ^{max(a,c)} exceeds a sufficiently large absolute constant, V₊ has the same order, on a subpatch where every endpoint may be perturbed by ε₁r without losing the cutoff or nonzero outer winding. The statement refers here to bare Haar X; physical weights are treated in §5.

Here is the full count. Put C₀=(1−λ⁻¹)⁻¹<1.21. The eigenvalues of C and B satisfy
\[
 1\le C_s\le C_0,\quad 0<B_s\le C_0\lambda^{-a-b},\quad
 \lambda^{W-f}\le C_u\le C_0\lambda^{W-f},\qquad
 \lambda^{a+W}\le B_u\le C_0\lambda^{a+W}.
\]
Each outer integer at length ℓ=a,c has stable width O(r), unstable width O(rλ^ℓ), so there are O(1+r²λ^ℓ) choices by applying the integer product bound to differences. Given j₀,j₂, the central K has stable size O(r) and its unstable component differs from
\[
 K_* = B_u\lambda^{-a}(j_0)_u - C_u\lambda^{-c}(j_2)_u
\]
by O(rλ^W), giving O(1+r²λ^W) choices. This last estimate follows by substituting v₀,u=λ^{-a}(v₁,u+j₀,u) and v₂,u=λ^{-c}(v₃,u+j₂,u). These three width estimates hold with multiplier 1.5 on both stable and unstable radii, including the translated K box.

Choose commuting integer U,V with UC+VB=I. Then t=Uv₀+Vv₂ equals DX mod 1 and
\[
 v_0=Ct+VK,\qquad v_2=Bt-UK .
\]
The variable t mod 1 is Haar, since D is an integer nonsingular endomorphism. For fixed offsets, the independent coordinates v₀,s and v₃,u have Jacobian C_s λᶜ B_u relative to the eigen-coordinates of t. Thus each offset tuple contributes O(r²λ^{-a-c-W}) in t area. Multiplication gives the upper estimate.

For the lower choose κ=1/64. Restrict each j at length ℓ to stable radius κr and unstable radius κrλ^ℓ. When r²λ^ℓ is above a large constant, the count is ≳r²λ^ℓ, even restricting the unstable component to [κrλ^ℓ/2,κrλ^ℓ]. This follows by applying the integer automorphism L^{-⌊ℓ/2⌋}, balancing the rectangle into one with both dimensions comparable to rλ^{ℓ/2}. Unit-square interior counting gives the lower bound regardless of the center: shrink each side by one in eigen-coordinates and round ordinary coordinates, using ‖E⁻¹‖∞<1. For example r²λ^ℓ≥256λ/κ² suffices. Below this fixed threshold take zero, still ≳1+r²λ^ℓ choices with a smaller absolute comparison constant. If an active patch is required, use the displayed nonzero subinterval for an outer gap above the large threshold.

For K take stable radius κr and unstable radius κrλ^W about K_*. The same lower count applies for large r²λ^W, now for a translated rectangle. If P≠Q and r²λ^W is bounded by the fixed threshold, then G≤|f−b| and W≥a+c+d+2min(b,f). Both outer counts are bounded as well; taking all offsets zero gives the required lower bound. If P=Q then W=b, K_*=λᵇ(j₀)_u−λ⁻ᶜ(j₂)_u. In this equal-lag case one may instead choose j₀,j₁,j₂ independently from the three small centered boxes and recover v by stable-forward and unstable-backward iteration. Each feasible cell has area ≍r²λ^{-a-b-c} from free v₀,s and v₃,u. The geometric series with ratio λ⁻¹ keeps every coordinate below r/2 if the free variables also have radius κr. This avoids requiring a uniformly populated translated box at small W.

For the unequal-lag inner boxes choose |v₀,s|,|v₃,u|≤κr freely. Recover
\[
 v_{2,s}=(B_s v_{0,s}-K_s)/C_s,\qquad
 v_{1,u}=\lambda^a(K_u-K_*)/B_u+
              \lambda^{a-c}C_u v_{3,u}/B_u ,
\]
then finish by the two outer recurrences. All coordinate magnitudes are ≤4κr. The exact Jacobian yields ≳r²λ^{-a-c-W} area per tuple. Distinct tuples cannot double count t mod 1 because all four lifts are uniquely small and determine j₀,j₂,K and t. Within a tuple the free t rectangle has small diameter. Finally perturbing each marked endpoint by at most ε₁r with ε₁=κ/32 changes any active j_u by at most 2ε₁r(1+λ^ℓ)<κrλ^ℓ/2. All four tests persist and the selected outer winding stays nonzero. This proves the claimed robust lower patch.

## 5. Physical transfer, alternate rotations and rare self-tracks

The inputs are the literal strip derivative and pressure bounds in physical_exact_tripling_pressure_sign.md and physical_edge_sine_variance.md §2, and the geometric coefficient comparison in physical_primitive_diagonal_phase_modulus_joint_20261208.md §§1–3. The conjugacy χ is γ-Hölder, J is α-Hölder. Indeed both physical maps F,F⁻¹ have Lipschitz bound B₊ and differ in derivative from their linear counterparts by <10⁻⁷⁰ in eigen-coordinates, using the forward bound 1.2·10⁶τ and inversion. Physical differences sufficiently small throughout a two-sided interval expand by at least B₋ forwards or backwards according to the initial dominant cone, which remains invariant in that direction. Retain the input closeness for ±⌊log(ε₀/distance)/H⌋ bare steps and apply continuity of χ and this cone estimate. In reverse retain physical closeness for ±⌊log(ε₀/distance)/log B₊⌋ and use exact linear hyperbolicity of the small lifted label differences.

Write r₊=C₁δ^α and r₋=c₁δ^{1/γ} with fixed sufficiently large C₁ and small c₁. For δ=R/√N or δ=R√(log N/N) with fixed R>0, the positive rooted off-orbit mass satisfies
\[
 M_{\rm off}\ \lesssim r_+^{-16\eta/H}\mathcal V(r_+).
\]
If r₋²λ^{max(a,c)} is sufficiently large, even requiring both orbits primitive and distinct gives
\[
 M_{\rm off}\ \gtrsim r_-^{16\eta/H}\mathcal V(r_-).
\]
The lower remains true after the good-source restriction defined below. If r₊²λ^{max(a,c)} is sufficiently small, no aligned off-diagonal partner exists.

Here are details on the relative comparison. Use a genuine mixing Markov partition of L of diameter ρ well below expansivity, transported by χ. Its Parry law ν projects to bare Haar. The Gibbs law μ for the physical negative unstable potential has pressure zero; in eigen-vector gauge its log multiplier differs from H by at most η by the indicated physical bounds. The products along closed roots agree with the unstable products used in the coefficient formula, independently of gauge. In particular |β(x)|²=e^{-S_m φ(x)}(1+O(N⁻¹)) relatively, not a global absolute O(1/N) approximation.

For a union of specifications on at most eight intervals, first merge overlaps. If j is the total number of specified symbols, then uniformly in the gaps
\[
 e^{-\eta j}\nu(E)\ \lesssim\ \mu(E)\ \lesssim\ e^{\eta j}\nu(E).
\]
Each single cylinder has this comparison by the Gibbs bounds. For every admissible concatenation μ[uv]≍μ[u]μ[v] follows by applying those bounds to the same sequence. Sum the finitely many intervening bridges separately: the weights of all bridges between attainable endpoints of any prescribed length have sum bounded above by 1 and uniformly below by a positive constant. For long bridges pad an arbitrary middle word at both ends by fixed-length connectors using primitivity, with a bounded Gibbs cost and an injective completion. Short admissible cases form a finite list. The argument applies also to ν and to a closing bridge. Constants do not depend on the span between marks.

The specified blocks have radius O(log N); the final h≥m/8 leaves a long free closing interval. For the upper, choose any code of each m-root including boundary points. Different m-roots cannot share a full length-m word because of small partition diameter and expansivity. Apply the lower Gibbs bound to those disjoint cylinders. For the lower, close each admissible word around the free interval as above and apply the upper Gibbs bound to its full periodic cylinders. Multiplicities are uniformly bounded: all length-m cylinders of periodic completions representing one label lie over its bare m-date Bowen ball of radius ρ, of Haar area O(λ^{-m}) by small lifts in stable and unstable coordinates. Each disjoint m-word cylinder has Parry mass ≍λ^{-m}. This reasoning includes boundary and imprimitive words, without counting artificial extra rotations of a shorter word.

For the upper take unions of tuples realized by the physical event, with centered symbolic blocks at the eight endpoints of radius ⌈log(1/r₊)/H⌉+O(1). Each block has bare diameter O(r₊) by linear hyperbolicity. The resulting union is contained in the enlarged bare cutoff event, whose volume remains O(𝒱(r₊)). For the lower take all tuples meeting the robust active inner patch with radius ⌈log(1/r₋)/H⌉+C₂ so that each endpoint varies by at most ε₁r₋. Then χ-Hölder regularity yields the physical cutoffs, and §4 ensures nonzero aligned winding for every completion. The total specified length is at most 16 log(1/r)/H+O(1), proving the two powers before excluding rotations and imprimitive targets.

**Good sources.** Fix a small physical tolerance εₛ>0 such that J sends any εₛ-close points to distances below the linear lift threshold. Delete any source having a nonzero offset j mod m for which two tracks x_{i+v}, x_{i+j+v} stay εₛ-close at each of L₀ consecutive dates 0≤v<L₀. For fixed i,j the bare lift z=(Lʲ−I)LⁱX satisfies |z_s|≲1 and |z_u|≲λ^{-L₀} by the small-lift argument. Use two centered endpoint cylinders of radius L₀+O(1), merging overlaps and choosing the free closing gap on the longer side. This preserves the enlarged strip and costs at most e^{4ηL₀+O(1)} relative to Parry. For bare Haar X the displacement z mod 1 is Haar, as j≠0 and Lʲ−I is nonsingular and integral. Therefore the total deleted mass is
\[
 O(m^2 e^{-(H-4\eta)L_0})=O(N^{-7}).
\]
This covers all imprimitive sources. If 𝓗≠0 and y were a rotation of x, the offset would have to be nonzero on the last h consecutive dates of the aligned word. The shadow is O(δ)-close there and h≫L₀, which is impossible on good sources. Imprimitive targets cost exponentially little: for a fixed schedule the map to a rooted shadow is injective by undoing the same permutation and using expansivity. There are O(mλ^{m/2}) imprimitive targets and each source has |β|²≤C exp[−m(H−.002)]. The deleted O(N⁻⁷) is negligible against even the smallest lower bound, ≳r₋^{8+16η/H}.

The same assertions hold with |β(x)β(y)|. On each unbroken arc the true shadow error w has sup O(δ). The stable-forward, unstable-backward geometric Green estimate for w_{i+1}=DF(x_i)w_i+O(|w_i|²) gives ∑|w_i|^κ=O(δ^κ) for a Hölder exponent 0<κ≤1 of the physical potential, by summing the κ-th power and absorbing Cδ^κ∑|w_i|^κ. There are only eight joins. Thus the reordered unstable products agree relatively up to O(δ^κ), with an additional O(N⁻¹) in the true modulus comparison. No phase cancellation is assumed.

## 6. Minimal numbers of contiguous translations

In the two-paired-length situation write the source and the actual reordered word as
\[
 A\,B\,C\,D\,A'\,F'\,C'\,H',\qquad
 A'\,B\,C'\,D\,A\,F'\,C\,H',
\]
where the capital letters here denote **arcs**, not matrices, and F′,H′ have lengths f,h. On the eight successive target intervals, the source date minus target date modulo m is
\[
        +P,\ 0,\ +Q,\ 0,\ -P,\ 0,\ -Q,\ 0 .
\]
These offsets refer to the displayed target rooting. If one uses a rival cyclic rooting the common constant shift is absorbed into the rival bijection.

Choose ε<εₛ/3 for large N. If a candidate matching and the true tracking overlap on at least L₀ consecutive dates on which both their offsets are constant, then those offsets agree on good sources: otherwise the triangle inequality gives an excluded self-track. A target arc of length ≥(k+1)L₀ contains such an overlap for any candidate with ≤k cuts, by splitting at its cuts. Use one date of that overlap as an anchor. Where successive anchors have different offsets there must be a cut between them. The image of each anchor lies in its specified source arc. Necessarily a cyclic interval bijection uses disjoint image intervals covering the source, preserving orientation on each one.

**Five-offset lower bound.** With b=1, f=2, a,c,h≥5L₀ and 0<P<Q<m/2, the five arcs A′,C′,A,C,H′ have distinct offsets. Any candidate with ≤4 pieces would have to realize all five; impossible. This does not claim that five pieces suffice. For instance one may take d=1 and a=c=5L₀ for this weaker obstruction.

**Four pieces, f=1 in §1.** The one-date arcs B and F′ are O(δ)-close by the second transposition. Exchanging these two in the displayed target therefore preserves the actual shadow and gives the four-arc rearrangement
\[
       (A'F'C')\,D\,(ABC)\,H'.
\]
For the lower, the long target arcs A′,D,A,H′ force cyclic offsets +P,0,−P,0; adjacent offsets differ. Three or fewer cuts cannot realize these four required transitions.

**Seven pieces, f=2 in §1.** Split F′ into the two one-date arcs F₁F₂. Exchanging B with F₁ preserves an O(δ)-tracking and gives the rearrangement
\[
 (A'F_1)\,C'\,D\,(AB)\,F_2\,C\,H'
\]
of the seven source intervals AB,C,D,A′F₁,F₂,C′,H′. To exclude ≤6 pieces, use anchors on the six long target arcs A′,C′,D,A,C,H′, each of length ≥7L₀. Their forced cyclic offsets are +P,+Q,0,−P,−Q,0. Adjacent offsets differ, so any such candidate uses exactly six intervals, one per anchor. The cyclic order of their disjoint **source** images is forced by the anchors to be A,C,D,A′,C′,H′. In particular the interval anchored in A is immediately followed by that anchored in C in both the target and the source. Two consecutive forward translations sharing a boundary in the same order on both sides must have equal offsets modulo m. This would give −P=−Q mod m, whereas Q=P+1. Hence seven is minimal.

In the chosen schedules P=3a+1, Q=P+f−1. For f=1, W=1. For f=2, G=1 and W=P+1. At both r₋ and r₊, the λ^{-a}, λ^{-c} terms are negligible compared to r²; the W term is constant at f=1 and comparable to r² at f=2. Thus the respective volume powers are r⁶ and r⁸. Inserting the physical exponents in §5 proves §1, since (8+16η/H)/(2γ)<4+10⁻⁶⁸ and α(8−16η/H)/2>4−10⁻⁶⁸, and the analogous estimates hold with 6 instead of 8.

**Eight-piece variant.** If all eight arcs have length at least 8L₀, the same argument with a rival having ≤7 cuts uses eight long arcs. All adjacent entries of the eight-offset list differ; a matching needs eight cuts. The original word gives eight. For example take a=b=c=d=e=f=g=9L₀ and h=m−63L₀. Here all effective lengths a,c,W are large, so the positive mass has the r⁸ scale. This is a separate example, not the f=1 short-middle case.

## 7. Exact finite audit

The Python replay uses exact Python integer arithmetic. It checks all 2,187 matrix schedules with the first seven lengths in {1,2,4}; in particular BC=0 and the right inverse on the internal offset lattice. Of 750 planted rational periodic candidates, 749 are within the certified small-lift tolerance, 269 have zero aligned winding and 480 give distinct orbits. Among zero aligned windings, 18 equal-lag and 107 mismatched-lag examples have nonzero internal offsets. These are tests of the finite algebra, not a limiting law.

**Two actual finite witnesses.** In ordinary coordinate sup metric at tolerance 1/1024, the replay constructs separate pairs of primitive period 101 for the two gap lists (10,1,10,10,10,f,10,50−f). It verifies all source and target dates explicitly and exhaustively enumerates every admissible bijection. For f=1 it finds 512 bijections, minimum four pieces, attained 12 times. For f=2 it finds 3,840, minimum seven, attained 81 times. All 20,402 rational distance comparisons have margin >10⁻⁴ from the tolerance. The same finite classifications hold for the literal physical map on conjugating the roots. In fact the forward displacement is bounded by 600τ in eigen-coordinate sup, and the linear inverse for the conjugacy equation on bounded sections has norm ≤1/(1−λ⁻¹). Thus ‖χ−id‖∞ in ordinary coordinates is <2400τ. The change in any tested distance is <4800τ, far below the margin. Uniqueness of the nearby shadow at this tolerance follows by applying J and using 2(1/1024+4800τ)(1+‖L‖∞)<1 in ordinary coordinates to rule out wrapping of the difference of any two proposed bare shadows, then hyperbolicity. These are finite **classical orbit** witnesses, not evaluations of the physical quantum coefficients at N=101.

**Rotations.** For m=120, gaps (16,1,16,16,16,f,16,39−f), f=1,2 and X=(L¹²⁰−I)⁻¹L^{120−j}(1,0) mod 1, j=7,8,9, the six exact primitive bare examples all have nonzero 𝓗 and shadow L⁷¹X. These show why aligned nonidentity cannot itself imply a different unrooted orbit. The same closeness survives the literal conjugacy at a fixed small tolerance.

**Independent checks.** Exhaustive completion of finite anchor models, with every nonanchored assignment unrestricted, tested 1,612,800 bijections and gave minima 4,4,4 and 7,7,7 under first, last and mixed placements, 6 in the relaxed five-anchor example (consistent with ≥5), and 8 in the eight-anchor model. Six complete bare Haar integrations enumerate feasible j₀,j₂,K and intersect their affine endpoint rectangles in t, with exact comparisons in the quadratic field ℚ(√2). For each pair of outer offsets the central unstable range is translated by K_*, not assumed centered at zero. The program balances candidate rectangles by L^{-⌊W/2⌋} and rounds only for an outward enumeration bound; the area comparisons themselves are exact. These tests are separate from the symbolic comparison and the uniform asymptotic no-self-track bound, for which the analytic proof is required.

No step asserts a lower bound for the signed sum, a once-count of unrooted pairs across schedules, or Sine₂.