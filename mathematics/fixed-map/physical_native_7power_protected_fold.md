# Fixed-strength folded phase law on a full-symbol averaged character sector

**BGS-TRACE-676 (scoped).** For the complete turn average on the literal
7-power tower, the sector with principal slope c=4 mod 7 contributes
phase probability `(39/392)δ_1+(9/392)Haar` as a subprobability of
all N states in the fixed-strength limit. This identifies the averaged
law in that sector, including the active degenerate saddles, not the
phase law of the physically ordered turn. The same protected projection
also has an exact coarse Weyl formula on the actual map.

Let N=7^n, T=3N/7, `Q=T^(-1)Σ B^j A B^(-j)`, and
`P_avg=exp(iτ N T Q)`. For the two-color primitive c=4 class, the
full-symbol computation below proves
`(13/16)δ_1+(3/16)Haar` when normalized within that class.
The atom contribution gives `liminf dim ker Q/N ≥39/392`; no
claim of sharpness is made for the full N-dimensional kernel.
The actual bare-phase-normalized return is denoted by `P=ζ^(-1) U_N^T`
and is never replaced by `P_avg`.

## All stationarity digits, including nonsquare lifts

Retain all 32 coefficients, with the normalization of [TRACE-674](physical_native_7power_protected_turn.md). For N=7^n, l=floor(n/2)≥2, c≡4 mod7, the stationary-phase test modulo 7^l holds using the same split by 7^ceil(n/2) as TRACE-674. The six remaining unit labels have q=±1, ±8, ±6; Δ_q=2q²+8dc. A square discriminant modulo 7^l is necessary for any stationary point. The signs ±q give the same condition. The three exceptional c-lifts modulo49 are disjoint {11,18,4}. On each exception class, Δ_q/49 runs over all residues modulo 7^(l−2) once as c runs over its lifts because 8d is a unit. The other classes have no square Δ_q modulo49. Furthermore Δ_q∈49Z is square mod7^l iff Δ_q/49 is square mod7^(l−2), including zero. Thus in c≡4 mod7, the disjoint union of the three allowed discriminant sets has fraction (3/7) P_(l−2), where P_r is the proportion of squares (including zero) mod 7^r. P_0=1, P_1=4/7, P_r=3/7+P_(r−2)/49 for r≥2, since there are 3/7 unit squares, and among 49-divisible residues the quotient criterion applies (no odd valuation 1). Eventually P_r→7/16. All other c give two-dimensional exact zero blocks for every tame choice, as TRACE-674's two dominant terms vanish in the entire initial c≡4 class. This proves
 dim ker Q / N ≥ (6/49)[1−(3/7)P_(floor(n/2)−2)] → 39/392.
This is a lower bound, not a proof of equality: possible other character classes/cancellations. For n=4 one recovers 24/343. Analytic recurrence error O(7^(−floor(n/2))). Exact stabilized limiting fraction in c≡4 class is 13/16. Orthogonal probability spectral weights argument in native_protected_Haar_transport_threshold.md then gives conditional liminf protected RMS ≥ sqrt(D(39/392)/(39/392)), as rank proportion at least sequence trending to 39/392. No claim on physical ordered chronological shifts; cotangent rank-release from TRACE-675 only four original mod49 classes, which suffice for Ω(N/logN).

## Nonzero blocks with two merging saddles

For principal c=4 mod7 (all tame characters), in the three exceptional mod49 classes, only the one q pair ±q, |q|∈{1,8,6}, can contribute. By the exact mod7 support in TRACE-674, q and −q go in opposite color orientations, and both diagonal entries vanish, including the dominant ±7 terms. In the nonzero-root orientation one has exactly one Weyl label in the 2-by-2 block offdiagonal. Its coefficient in the literal symbol is nonzero.
Let Δ_q=2q²+8dc∈49Z be a nonzero square mod p^n with v_p(Δ_q)=2h≥2, h≥1, p=7, and suppose n≥6h+3 (valuation and square status determined by finite c digits). Let r_± denote two exact p-adic roots of b x(x+a)−ca=0 after choosing p-adic lifts of the torus root and character label. Any eligible c mod p^(n−1) in this range admits such lifts and conclusions about sums are independent of them. Roots belong to the same admissible unit source residue x mod7 from TRACE-674, with x+a in the other color. Their difference has v_p=h. The tame factor is identical on that residue. For the additive phase Φ whose derivative is b−ca/(x(x+a)), Φ''(r_±)=p^h times units. The phase difference between roots has valuation 3h: letting δ=r_+−r_−,
  Φ(r_+)−Φ(r_−)= bδ³∫_0^1 [t(t−1)/( (r_−+δt)(r_−+a+δt))] dt.
Here the integral denotes termwise integration of the p-adic formal expansion; its constant denominator term is −1/(6r_−(r_−+a)), a unit, and every higher degree k term has at worst denominators (k+2)(k+3) (from t(t−1)), with v_p((k+2)(k+3))<k for k≥1. Each higher term contains δ^k, so they contribute multiples of p. No choice of additive constant affects this identity.
Write m=floor(n/2), e=n−m. Split x into residues mod p^e, shift by p^e and sum the last m digits. Quadratic and higher terms vanish mod p^n since 2e>=n (denominators j for log do not compromise higher terms). Surviving residues have Φ'(x)=0 mod p^m. Since m≥3h+1, the condition is precisely x≡r_± mod p^(m−h): if the distance to one root is >h, distance to other is h, and otherwise total valuation <=2h. For each root take residues r+p^(m−h)t mod p^e. There are p^(e−m+h) of them. Taylor expands Φ to the quadratic at r since 3(m−h)≥n (under n≥6h+3), and potential higher denominator factors do not reduce to <n. The surviving phase = Φ(r)+u_r p^(2m−h)t² with u_r unit; this expression is well defined modulo p^n for t mod p^(e−m+h), consistent across r reduced modulo p^e. Consequently each root yields p^m·e_N(Φ(r)) times a quadratic Gauss sum modulo p^(e−m+h), both with equal nonzero magnitude p^((n+h)/2). Since p^k Gauss sum for unit u differs from the u=1 sum by a real sign (even exponent independent, odd exponent Legendre symbol), the two contributions can cancel only if e_N(Φ(r_+)−Φ(r_−)) equals ±1. It is an odd-order root different from 1 because 3h<n, hence neither. Thus the kernel dimension is zero for this bare block (offdiagonal scalar nonzero), proving exact within-class density minus exceptional undetermined discriminant valuations that have proportion O(7^(−n/3)); sufficient that h≤floor((n−3)/6). Combined with nonsquare exclusions, proportion of zero character blocks among c≡4 (both unit colors) tends to 13/16, yielding contribution exactly 39N/392+o(N) to the full kernel from this c class. Other character blocks could add rank. This is solely about the full averaged operator, not actual chronological return.

## Phase permutation and the fixed-strength averaged limit

For each q and finite h where Δ_q valuation 2h and unit part a square, separate the finitely many admissible c cylinders modulo p^(2h+1). For a specific cylinder write c=c_*+p^(2h+1)u, and choose a branch δ(u)=δ(0)(1+pBu)^(1/2) for the discriminant-root difference; B∈Z_p^×. Put r_±=(-a±δ(u))/2. Each r_± is a power series in the formal variable w=pu with bounded integer coefficients, convergent after substitution w=pu, constant term a unit and difference p^h unit. Let D(u)=Φ_c(r_+)−Φ_c(r_-). The integral formula for the phase gap yields D(u)/p^(3h) as an analytic integral power series in pu. To justify coefficientwise integrality, expand the inverse denominator in δt, with coeff in the formal bounded-coefficient series ring Z_p[[w]], evaluated at w=pu (units r_- and r_-+a); jth term is multiplied by δ^j/((j+2)(j+3)), which is integral and tends to zero as j grows. The extra analytic factor δ³/p^(3h) is integral as well. Thus [D(u)−D(0)]/p^(3h+1)=Lu+pF(u) with F integer 1-Lipschitz. Here L is a unit: modulo p this is also seen directly by differentiating additively in c, since endpoint terms vanish at the stationary roots and ∂_c Φ_c = log((x+a)/x), whose derivative −a/[x(x+a)] is a unit on that residue. At r_± its log difference has valuation h because both inputs coincide mod p^h, and the leading linear coefficient is a unit. Therefore the map u↦[D(u)−D(0)]/p^(3h+1) is an isometry and permutation mod any p^k. For finite c mod p^(n−1) the result is that D(c) mod p^n is uniform on the (rotated) grid of length L_N=p^(n−3h−1) (each value repeated p^(h−1)). The relative signs of the two Gauss sums are constant on the cylinder: they depend only on n parity, h parity and unit coefficients mod p, and at the two saddles the quadratic leading coefficients are opposite modulo p after dividing p^h.
In a fixed cylinder the two eigenvalues of Q are ±|β_q| p^((n+h)/2)/T times |1±exp(2πi D(c)/N)|, with normalization T for the two equal-length primitive color states. Fixed scalar phases from Weyl conventions drop out. Thus the kth trace of exp(iτ NT Q) on the paired states is the average of exp(±i C_(k,τ,q,h) N^(3/2) cos πx), or with sin instead of cos, with grid x=D(c)/N, since pairing removes the absolute-value issue. The constant ≠0 for k≠0 and τ≠0. Fix h so L_N∼_h N. The second derivative in the grid index has size ∼_h N^-1/2 times |cos| (or |sin|). Remove |cos|≤N^-1/8 as O(N^-1/8+L_N^-1), split into O(log N) dyadic arcs with comparable curvature per arc, and use the standard second derivative estimate |Σe(f(j))|≪L_N√λ+λ^-1/2 on each such arc. λ between c_h N^-5/8 and C_h N^-1/2, so the normalized total tends to zero uniformly in grid rotation. By Weyl's criterion, every fixed active exact valuation cylinder's linearized phase pairs tend to Haar at literal fixed τ. Tail h→∞ can be discarded uniformly by O(7^(-2h)) (three disjoint exceptional lifts of linear discriminants). Thus within c≡4, the fixed-strength spectral measure of the complete average converges to (13/16)δ_1+(3/16)Haar: exact atom on all nonsquare cylinders, Haar on every fixed active cylinder. As a subprobability of all N states this says (39/392)δ_1+(9/392)Haar. Normalizing c≡4 is important; outside c≡4 there may be further atoms or absolutely continuous sectors.
There is also a uniform-in-the-cylinder estimate giving
\(O_{k,τ}(N^{-1/4})\) for each fixed nonzero Fourier coefficient of
the difference from the limiting mixture. With grid length \(L\)
and phase size \(F\), the elementary third-difference bound for either
sinusoidal grid average is
\[
 C\bigl(F^{1/6}/\sqrt{L}+F^{-1/6}\bigr).
\]
The estimate is trivial for \(F\le1\) or \(F\ge L^3\). Otherwise
remove \(|\sin|\le F^{-1/4}\) in the cosine case (interchange sine and
cosine for the other phase). On a remaining dyadic arc with
\(|\sin|\asymp v\), there are at most \(C(vL+1)\) positions.
Write \(M\asymp vL\) for an upper bound on arc length and
\(λ\asymp Fv/L^3\) for the third derivative in the grid coordinate.
Choose \(H\asymp λ^{-1/3}\le C M\). Differencing by an integer
\(1\le s\le H\), the second derivative on overlapping supports
has magnitude comparable to \(sλ\). Cauchy--Schwarz and the second
derivative estimate give
\[
 |S|^2\le C\bigl(M^2/H+M^2\sqrt{Hλ}+M/\sqrt{Hλ}\bigr).
\]
After dividing the square root by \(L\), the corresponding terms
are bounded by \(C[v^{7/6} F^{1/6}/\sqrt{L}+v^{1/3}F^{-1/6}]\).
They are summable over the dyadic arcs with no logarithmic loss.
The removed positions cost \(O(F^{-1/4}+1/L)\). Constants here
are uniform in the grid rotation.

In a valuation-\(2h\) cylinder,
\(F\asymp_{k,τ} N^{3/2}7^{h/2}\) and \(L=N/7^{3h+1}\),
so the first error term is \(O_{k,τ}(N^{-1/4}7^{19h/12})\),
and the second \(O_{k,τ}(N^{-1/4}7^{-h/12})\).
The total weight at depth \(h\) is \(O(7^{-2h})\).
Summing \(h\le\lfloor(n-3)/6\rfloor\) gives \(O_{k,τ}(N^{-1/4})\),
and the remaining possible active and unresolved depths cost
\(O(N^{-1/3})\). This remains strictly an averaged result:
the physically ordered return is not substituted or estimated here.

## Polynomial powers on each active cylinder

For any fixed \(A>0\), the same active Haar conclusion holds for
\(W_N^{k_N}\) with any nonzero \(|k_N|\le N^A\), uniformly in powers
in this range at each fixed valuation cylinder. To see it, keep
the valuation fixed, so the grid length \(L\asymp N\). For any
fixed nonzero test moment \(d\), its sinusoidal phase has size
\(C_{d,\tau,h,q}|k_N|N^{3/2}\) with positive fixed constant.
Choose an integer \(j>A+2\) and a differencing range
\(H=\lfloor N/(|k_N|N)^{1/j}\rfloor\). This tends to infinity at
least polynomially, \(H=o(L)\), and \(H^j\asymp N^{j-1}/|k_N|\).
Delete the fraction \(O(N^{-1/8}+1/L)\) of the grid near zeros
of the normalized derivative of order \(j+1\), where its modulus
is below \(N^{-1/8}\). Split the remainder into finitely many
arcs on each of which that derivative has one sign and is
monotone.

Apply the fixed \(j\)-fold Cauchy--Schwarz differencing inequality,
on each arc, with shifts at most \(H\), normalizing by \(L\).
The \(2^j\)-th power of the normalized sum is bounded by a
constant times \(H^{-1}\) plus the mean over the shift tuples
of the normalized sums of the differenced phases. This follows
by averaging translates of the zero-extended summands on supports
of length at most \(L+H\); the zero shifts cost \(O(H^{-1})\) and
the iteration uses Cauchy--Schwarz. Tuples with some shift
\(h_i<H N^{-1/(8j)}\) cost \(O_j(N^{-1/(8j)}+H^{-1})\).
On any remaining overlapping interval the derivative of the
differenced phase is the integral of the original derivative
of order \(j+1\) over the shift box, up to the harmless frequency
normalization converting radians to turns. It is monotone and
one-signed. Its modulus is between \(cN^{-3/4}\) and
\(CN^{-1/2}\), since
\[
 |k_N|N^{3/2}L^{-(j+1)}H^j\asymp N^{-1/2},
\]
and the derivative cutoff and the lower bounds on shifts each
cost at most a factor \(N^{-1/8}\). Eventually the upper bound
is below \(1/2\). The first derivative estimate then bounds
the unnormalized sum by \(O(N^{3/4})\): use the telescoping
difference of consecutive phase factors divided by their
geometric increment, with total variation controlled on the
monotone-increment interval. All error terms vanish uniformly
in \(k_N\) in the stated range. Weyl's criterion gives active
Haar; take any finite union of cylinders first and then remove
the arbitrarily small high-valuation tail. No long-time
Egorov estimate for the actual map is involved.

## A fixed coarse Weyl formula for the physical readout

Fix ell≥2, n≥2ell. Use split coordinates, remove bare scalar so bare scaling D_u, action D_v|x>=|vx>. N=7^n, M=7^ell, d=N/M, T=3N/7. v=u^(T/M)=1+db mod N with b a unit mod M (exact order and LTE). It sends x=x0+dt (x0 mod d, t mod M) to x0+d(t+b x0), since M|d. Let e_{x0,ξ} be the normalized discrete Fourier vector along t with coefficients exp(−2πiξt/M), ξ mod M. Then D_v acts by exp(2πi b x0 ξ/M). A bare character j mod T restricts to eigenvalue exp(2πij/M) on D_v, with j linked to logarithmic character slope c by j=−c L_n mod M where L_n=log(u³)/7 is a unit (mod 49 L_n=2). The minus sign follows because a column with entries described by the positive character χ_c is acted on by permutation through its inverse. Thus projection onto any set J of bare residues j mod M is exactly the diagonal mask 1_J(b x0 ξ mod M). The p-adic exponential gives b=L_n mod M since n≥2ell. The protected selection is J=−L_n C_ell with C_ell={c≡4 mod7 and all three discriminants nonsquare mod M}; it has rank proportion (6/49)(1−3P_(ell−2)/7). This agrees with exact first-order Q annihilation for n≥2ell and includes no nonprimitive c.
The two Weyl operators X_d (shift by d) and Z_d (modulate by exp(2πix/M)) commute because d²≡0 mod N. In the e basis their eigenvalues are exp(2πiξ/M) and exp(2πix0/M). The projector is exactly Π=Σ_{a,b mod M}  ĝ(a,b) Z_d^a X_d^b, where g(x,ξ)=1_C_ell(−xξ mod M) and ĝ is its normalized finite Fourier transform. Every character has exactly N/M² multiplicity. For literal physical P=ζ⁻¹U_N^T, E=2a_ell−2 Re Σ ĝ(a,b) tr_N(Z_d^a X_d^b P). This is an exact phase-sensitive expression in M² Weyl amplitudes, M fixed as N→∞ and not N². No replacement P→average, no boundary phases and no changes to coupling; still need a signed bound in this concrete finite expression. All modes are multiples N/M in split chart. Equivalent independent derivation: trace of D_v W(a',b') vanishes unless both labels divisible by gcd(v−1,N), by solving the fixed-point congruence and summing the additive character on the fixed-point coset.
We use a positive eigenvalue angle j with the negative coefficients in the Fourier vectors. Opposite conventions replace j and its defining residue set together and preserve Π.
