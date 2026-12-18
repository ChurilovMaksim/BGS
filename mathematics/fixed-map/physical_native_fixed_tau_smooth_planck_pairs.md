# Smooth linked and interlaced Planck returns of the physical fixed map

**BGS-TRACE-843 (scoped analytic theorem).** The map is the original literal
odd, zero-boundary quantizer \(U_N\) at \(\tau=10^{-80}\). We work with its
chronological classical map \(F\), bare cat \(L=S^{-1}\), and conjugacy
\(HL=FH\). The exact winding coefficients \(\beta_{N,m}(x)\) are those of the
original rooted trace, with no character, origin, \(\tau\), or dimension
average. Write \(\operatorname{tr}_N=\operatorname{Tr}/N\),
\(e(u)=e^{2\pi i u}\), \(\lambda=3+2\sqrt2\),
\(\Lambda=\lambda(1+9000|\tau|)\), and \(D_p=N^{-1/2}+\Lambda^{p/2}/N\).
The forms \(\|\cdot\|_{r,\mathrm{av}}\) are normalized Schatten norms.

## 1. Statement and limits

Let \(I_N=[5N/4,7N/4]\cap\mathbb Z\). Fix two Schwartz functions \(\psi_i\)
on \(\mathbb R^2\) with compact Fourier support and put
\(\psi_{i,N}(z)=\sum_{n\in\mathbb Z^2}\psi_i(\sqrt N(z+n))\).
For integer \(p_i\in[.50,.60]\log N\), \(r=p_1+p_2<m\), define
\[
 T(m)=\frac1N\sum_{F^m x=x}\beta_{N,m}(x)
       \psi_{1,N}(F^{p_1}x-x)\psi_{2,N}(F^rx-F^{p_1}x).
\]
Then
\[
 |T(m)|\le C_\psi D_{p_1}D_{p_2},\qquad
 \sum_{m\in I_N}|T(m)|^2\le
 \frac{C_\psi}{N}(1+\Lambda^{p_1}/N)(1+\Lambda^{p_2}/N).             \tag{1}
\]
The band is \(O(N^{-.884})\), or \(O(N^{-1+2\delta_\tau})\) at genuine typical
\(p_i=(\log m)/(2P_{\rm a})+O(1)\), where \(P_{\rm a}\) is the absolute
pressure and \(\delta_\tau=\log\Lambda/(2P_{\rm a})-1\).

For integer \(p\in[.55,.58]\log N\), \(.075\log N\le d<p\), \(p+d<m\), define
\[
 I(m)=\frac1N\sum_{F^m x=x}\beta_{N,m}(x)
       \psi_{1,N}(F^{p}x-x)\psi_{2,N}(F^{p+d}x-F^dx).
\]
Then
\[
           |I(m)|^2\le C_\psi N^{-1.020},\qquad
           \sum_{m\in I_N}|I(m)|^2\le C_\psi N^{-.020}.            \tag{2}
\]
At genuine typical p the squared band is \(O(N^{-.042+\delta_\tau/2})\).
All pointwise estimates are uniform in the stated lags. For lag choices
varying with m use the supremum of the right sides; bounded rounding
offsets in the typical clock are permitted. TRACE-651 §1 gives
\(|P_{\rm a}-\tfrac12\log\lambda|<10^{-59}\), hence
\(|\delta_\tau|<10^{-57}\), and puts the typical clock inside the stated
ranges for large N. The pressure convexity bound \(2P_{\rm a}\le\log\lambda\)
uses \(P_{\rm top}(-\phi)=0\) and \(P_{\rm top}(0)=\log\lambda\), so
\(\delta_\tau>0\). Only this elementary pressure input from TRACE-651 §1
is used, not its equilibrium Fourier-decay theorem. For (2) the central interval up to \(d=.560\log N\)
uses a two-endpoint clipped Weyl comparison. The remaining interlacing
has a strictly positive middle leg \(p-d\) and is handled by a different
exact exchange, not identified with the linked endpoint \(d=p\).

These are statements about **two prescribed marks on the same rooted
orbit**, at the physical Planck width. They neither sum over all
chronological starts nor approximate a hard return indicator or a hard
union. They do not evaluate the unmarked form factor or imply a local
spectral limit.

## 2. Exact pulse compensation before taking absolute values

Use the ordinary, uncentered Weyls \(W_k\) with
\([a,b]=a_pb_q-a_qb_p\) and
\(W_aW_b=e([a,b]/(2N))W_{a+b}\). An integer label preserves the
compatible lattice character on its own chronological fibre.
The primary exact inputs are [the comb and compatible Weyl calculus,
R2 and R4–R5](physical_native_raw_synchronized_analytic.md),
[the one-pulse real closure, O2–O3 and O8–O9](physical_native_raw_macroscopic_chord.md),
[the displaced saddle, X3–X8](physical_native_raw_displaced_saddle.md),
and [the trace-class graph, W3–W6](physical_native_exact_wiener_sector_harmonics.md).
The [winding-character comb identity](physical_primitive_diagonal_phase_modulus_joint_20261208.md)
uses one common unit trace scalar independent of the Weyl insertions.
Set \(J_0(q,p)=(-p,q)\) and \(Z_m=\operatorname{Fix}(L^m)\), the finite
additive bare root group. Its Wiener norm is
\(\|g\|_{\mathcal A(Z_m)}=\sum_{\xi\in\widehat Z_m}|\widehat g(\xi)|\)
with \(\widehat g(\xi)=|Z_m|^{-1}\sum_{X\in Z_m}g(X)\overline{\xi(X)}\).
Restriction of a torus Fourier series to \(Z_m\) groups its
characters and does not increase the Fourier \(\ell^1\) norm.

For a fixed set \(S\) of at most four dates and independent small source
vectors \(t_j=k_j/N\), use the cyclic frames for the perturbed lift
\(z_{j+1}=F(z_j+J_0t_j)\) at the sources, with \(t_j=0\) elsewhere.
In the base-point weighted Fourier algebra of O2 (exponent .01) the
linear difference is \(v_{j+1}\circ L-Lv_j\); use the maximum norm
weighted by \(2^{\operatorname{dist}_m(j,S)}\). The distance is
one-Lipschitz, \(2\cdot7^{.01}<\lambda\), and
\(\sum_j2^{-\operatorname{dist}_m(j,S)}\le3|S|\). Both geometric sums
in the periodic stable/unstable inverse are thus uniformly bounded.
Solve the constant affine displacement first, then the small analytic
periodic correction by the same fixed-strip substitution contraction
as O2. On a fixed complex source disc the deviation from the unpulsed
frames is \(O(\max_j|t_j|\,2^{-\operatorname{dist}_m(j,S)})\);
the real maps are bijective by the same bounded two-sided orbit
inverse. Each old winding label gives exactly one continued stationary
root. The shifted edge
\(\mathcal S(Q,q-t_p)+t_q(q-t_p/2)\) has the same strictly negative
cyclic Hessian margin and coercive trace contour after recentering.
The exact inserted trace sector is consequently the displaced
coefficient on that winding label, in the same odd normalization
as R6, including its original deck/half-sign.

Write \(x_j=F^j HX\), \(X\in Z_m\). Stationarity of
the old cyclic action including the winding term eliminates the
linear orbit displacement, and the explicit first-order edge term
is \(e(\sum_j k_j\cdot x_j)\). The remaining action has ordinary Wiener
norm \(O((\max|t_j|)^2)\), by the integral edge Hessian (mixed neighboring
terms bounded by the sum of their squares), the local Weyl midpoint
quadratic, and the summable date weights above. The trace-class graph
kernels stay in the W4 ball. Their datewise differences are summable
\(O(\max|t_j|)\); summing the cyclic graph difference inequality
(contraction \(<.172\)) gives the same cost for log scalars.
Each cyclic complement divided by its own scalar product is
\(O(.22^m)\), and is inverted by a series. Thus the exact sector is
\[
 \beta_{N,m}(HX)\,e\left(\sum_j k_j\cdot x_j\right)
              C(\boldsymbol k/\sqrt N;X).
\]
The factor and inverse, including the full \(N\)-scaled phase, are
analytic and bounded in the finite-root-group Wiener algebra on any
fixed complex enlargement of the compact scaled packet. Indeed there
\(N(\max|t_j|)^2=O(1)\). Cauchy gives any fixed number of derivatives.
When two sources are merged, combine their integer labels **before**
the construction; a zero source is allowed. No quadratic chirp is
dropped or assigned twice.

For a marked product, Fourier periodization contributes \(N^{-1}\)
per mark. Insert the inverse \(C^{-1}\) before summing characters
and labels. Each character gives the exact pulsed unitary trace on
one compatible chronological fibre path. The path depends on the
character, not the integer pulse labels. Absolute character
coefficient cost is exactly the Wiener norm; Cauchy and parameter
integration by parts are taken before summing characters. The two
choices of pulses below give exactly the geometric carriers of
§1, with no unweighted approximation to the trace.

## 3. Two packet bounds on one short leg

Let \(K:\mathcal H_0\to\mathcal H_1\) be a compatible \(p\)-step leg,
\(p\in[.50,.60]\log N\), possibly with one internal integer Weyl. Both
fibre spaces have dimension N, and the inter-fibre Weyl basis is
orthonormal in normalized Hilbert–Schmidt norm, on one fractional
translate of the integer grid modulo N. For a fixed compact smooth
profile \(f\) set \(P_f(K)=N^{-1}\sum_k f(k/\sqrt N)W_k^{(1)}K W_{-k}^{(0)}\).
The two estimates needed are
\[
 \|P_f(K)\|_{2,\mathrm{av}}\le C\|f\|_{C^8}D_p,\qquad
 \|P_f(K)\|\le C\|f\|_{C^{40}}
 \left[\lambda^{-p/2}(1.0002)^p(1+\lambda^pN^{-\alpha})+N^{-1}\right],
 \quad\alpha=\log\lambda/\log6>.98.                              \tag{3}
\]

**Midpoint and HS gain.** Use the exact sine and linear integer lifts
of TRACE-496/500 and the weighted absolute **single-step** estimate
[TRACE-501 (2)](physical_native_weyl_deck_eighty_percent.md). In the
adapted radius \(r(v)\) the bare step has norm \(\lambda\) in both
directions. Kick shifts have radius at most 9; their generator
column absolute sum is at most \(100r(v)\). From radius \(R\)
a Taylor word of length \(a\) has total modulus at most
\[
 \frac{(100|\tau|)^a}{a!}\prod_{j=0}^{a-1}(R+9j).
\]
Its exponential generating majorant at weight \(e^a\) is
\((1-900e|\tau|)^{-R/9}\le e^{200e|\tau|R}\); truncate each column
at \(\lceil1000|\tau|R+80\log N\rceil\) for tail \(\le N^{-80}\).
The reverse chronology kicks before the inverse linear step and
the forward chronology kicks after its linear step. In either
case the retained radius update is bounded by
\(R\mapsto\Lambda R+5000\log N\). On the deterministic supports of
each half, the discarded operator norm is \(O(N^{-79})\) by the
column HS estimate; telescope with exact unitary contractions.
This uses the same lift and unit-modulus central aliases on each
compatible fibre. An internal integer Weyl acts on adjoint labels
by a diagonal unit-modulus multiplier, including its inverse;
it needs no radius or weighted-column surcharge.

Let \(B_*=\lfloor N/(10^4\Lambda^{\lceil p/2\rceil})\rfloor\).
For \(0<\|b\|_\infty\le B_*\), launch \(W_b\) from both shores
of K, forward and backward to the **same** middle fibre. Their
retained half-supports lie strictly inside the centered grid
(the full chronology need not). Pairing these halves is the
integer-cover diagonal up to \(O(N^{-78})\). The positive
TRACE-501 column majorant for each nonzero label bounds it by
\(e^{-22p-\|b\|_\infty/10}\), the weights cancelling at its equal
endpoints. The identity label is isolated. If \(K=\sum_v c_v W_v\),
this diagonal matrix element is, up to a fixed bracket rotation,
the Fourier coefficient of \(\sum_v|c_v|^2\delta_{v/N\bmod1}\);
the Weyl scalar is \(e([b,v]/N)\) with no residual Bloch phase.
The product Fejér kernel of order \(B_*+1\), its lower bound in
a box of side \(O(B_*^{-1})\), and summing larger boxes give
mass \(O((a+B_*^{-1})^2)\) in **every translated** box of radius a.
By Weyl multiplication \(P_f\) multiplies \(c_v\) by the Poisson
periodization of \(\widehat f(J_0v/\sqrt N)\); it has Schwartz
decay on that scale. Sum its square in dyadic shells with the
box bound to get the first inequality of (3). Multiplying a
fixed cutoff profile by \(e(u\cdot\theta/L_0)\) merely translates
the Poisson center and incurs **no** growth in frequency u.

**Coherent operator gain.** Here the internal Weyl, if present, has
\(|\ell|=O(\sqrt N)\), as in §5. Shift a compatible, possibly fractional,
label a to close the p-leg: \(A_a=W_{-a}K\) on its starting fibre.
On the plane let \(R_n\) be the honest lattice representation.
For the return \(C=W_v V^p\) its covariance is
\(CR_n=e(L^pn\cdot v)R_{L^pn}C\).
If C closes the character \(\vartheta\), then
\(e(L^pn\cdot v+\vartheta\cdot(L^p-I)n)=1\).
An internal integer Weyl preserves this covariance. In the twisted
comb trace, grouping winding \(w+(L^p-I)n\) and tiling its coherent
integral cancels exactly that character factor. Thus O2's
exact affine closure and the finite relative-source construction
of O8–O9 apply on the fixed fibre, also after further integer
Fourier probes. The same real shifted-contour and W4 graph
bounds hold with the finitely many sources; no macroscopic-clock
asymptotic such as equation (O3) is used at \(p\asymp\log N\).
A fractional Weyl on the plane is not individually required to
preserve the starting fibre.

For \(|a|\le N^{1/2+1/16}\), the short affine root set has one
continued root per \(\operatorname{Fix}L^p\), with one closing
and at most one internal translation. The real graph bound W4
gives weight at most \(C\lambda^{-p/2}(1.0002)^p\) per shifted root.
For integer n of Planck size the relative phases of
\(\operatorname{tr}_N(W_n A_a)\) have the linear carrier at each
such root and a uniformly analytic phase vanishing quadratically
in \(n/N\) before multiplying by N; the amplitudes and fixed
relative derivatives are uniformly bounded. This is the localized
relative pulse argument of §2 on the two translated bases, with
one moving probe; the finite-source Green sum and W4 margin also
hold for closing affine translations. The exact coherent dual
R5 expansion multiplies these coefficients by
\(e^{-\pi |n|^2/(2N)}\). After a smooth cutoff
\(|n|/\sqrt N\le 2N^{1/16}\), unitarity pays a superpolynomial
tail; Poisson on the resulting uniformly Schwartz scaled
profiles gives rapid decay away from each shifted root.

For completeness, a nonzero difference u of two bare roots
satisfies \((L^p-I)u\in\mathbb Z^2\setminus\{0\}\). The product
of the two stable/unstable components of that integer vector
is a nonzero fixed-scale quadratic norm. Thus the bare root
spacing is \(\ge c\lambda^{-p/2}\). Physical inverse Hölder
exponent \(\alpha\) follows by following two close points
forward and backward for
\(\lfloor\log(c/\mathrm{dist}(x,y))/\log6\rfloor\) steps.
The real translations have derivative one and the affine frame
constants cancel in the differences. In a fixed small chart
the near-identity periodic frame corrections leave a strict
deck margin, so the short bare differences obey the honest
linear recurrence. Two-sided growth gives the claimed inverse
Hölder exponent. A physical ball of radius b therefore contains
\(O(1+\lambda^p b^{2\alpha})\) shifted roots. The coherent
matrix element of \(A_a\) is bounded by
\(C\lambda^{-p/2}(1.0002)^p(1+\lambda^pN^{-\alpha})+O(N^{-10})\).

Finally partition the \(v/\sqrt N\) torus into bounded cells with
a fixed smooth partition of unity. In each select the nearest
compatible a. Its contribution is \(W_a\) times the single-fibre
cell multiplier applied to \(A_a\). On the local scaled box
the exact coherent anti-Wick map has multiplier
\(\sum_{j\in\mathbb Z^2}e^{-\pi|v-a+Nj|^2/N}\), bounded below with
bounded derivatives there. The two Gaussian frame factors
carry inverse alias phases from \(W_{v-a+Nj}\) and \(W_{-v+a-Nj}\),
so their product is the stated real multiplier. Divide by it
**only on that box**; the quotient has Fourier \(\ell^1\) cost
\(C\|f\|_{C^{40}}(1+\mathrm{dist}(a/\sqrt N,0))^{-20}\) by Poisson
and four derivatives, interpreted periodically. It is a sum
of actual Weyl conjugations with that operator norm bound.
The anti-Wick op norm is bounded by the coherent scalar supremum
via frame compression. For \(|a|>N^{1/2+1/16}\) use the direct
Schwartz multiplier \(\ell^1\) cost and unitarity (total
\(O(N^{-18/16})\)). Summing the cell costs proves the second
inequality of (3), without a Gaussian inverse on a growing
frequency ball.

## 4. Linked pair: two independent short legs

At \(0,p_1,r=p_1+p_2\) the true labels are \(-k,k-\ell,\ell\).
Write \(K_1,K_2\) for the associated chronological short legs.
On their common middle fibre,
\[
 W_\ell K_2W_{k-\ell}K_1W_{-k}
 =e([\ell,k]/(2N))(W_\ell K_2W_{-\ell})(W_kK_1W_{-k}).
\]
This holds including \(k=\ell\), with no extra half-sign from
recentering. Expand the exact joint compact coefficient
\(\widehat\psi_1(\theta)\widehat\psi_2(\eta)C^{-1}
e([\eta,\theta]/2)\), \((\theta,\eta)=(k,\ell)/\sqrt N\),
in a fixed product Fourier box and then in bare winding characters.
Use fixed compact cutoffs equal to one on the packet supports.
For its Fourier coefficients \(f_{u,v}\), integration by parts
with \((1-\Delta_\theta)^6(1-\Delta_\eta)^6\), justified by §2,
gives
\(\sum_{u,v}(1+|u|)^8(1+|v|)^8\|f_{u,v}\|_{\mathcal A}\le C\).
The exact middle chirp is retained in \(C^{-1}\) at \(\theta-\eta\),
not evaluated as a product of independent marks. The two factors
have HS bounds in (3), including the cutoff Fourier profiles.
For the free chronological unitary \(L_{\rm f}\), normalized
Hölder gives \(|\operatorname{tr}_N(L_{\rm f}P_2P_1)|
\le\|P_2\|_{2,\mathrm{av}}\|P_1\|_{2,\mathrm{av}}\).
Sum the profile costs and use \(|I_N|=O(N)\),
\(ND_p^2\le 2(1+\Lambda^p/N)\), and \(\log\Lambda<1.763\).
This proves (1).

## 5. Interlaced pair: the two-endpoint clipped estimate

The four true labels at \(0,d,p,p+d\) are \((-k,-\ell,k,\ell)\).
Expand the exact inverse \(C^{-1}\) against the winding characters
as in §2. The scalar character profiles \(f_\xi(\theta,\eta)\)
with compact support have \(\sum_\xi\|f_\xi\|_{C^L}\le C_L\)
for each fixed L: apply the fundamental theorem once in each
parameter coordinate before taking the supremum. Fix such a
profile f and its compatible path. The three short chronological
legs \(K_A,K_B,K_C\) have lengths \(d,p-d,d\). Define
\[
 A_\ell=N^{-1}\sum_k f(k/\sqrt N,\ell/\sqrt N)
           W_k(K_BW_{-\ell}K_A)W_{-k},\qquad
 B_f=N^{-1}\sum_\ell W_\ell K_C A_\ell .
\]
This is the literal short operator. Apply both estimates in (3)
to the internally pulsed \(p\)-leg. In the p-range of (2) use
\(\|A_\ell\|_{2,\mathrm{av}}\le C\|f\|_{C^L}N^{-.488}\) and
\(\|A_\ell\|\le C\|f\|_{C^L}N^{-.468}\).
At the true typical p use .567 and .568 as strict lower/upper bounds
for \(p/\log N\) at large N; these estimates then are \(N^{-1/2+\delta_\tau/2}\)
and \(N^{-.478}\), respectively.

Let \(R=N^{.501}\). The scalar Poisson multiplier gives a
normalized HS tail \(O(\|f\|_{C^L}N^{-4})\) outside the centered
Weyl ball of radius R (a fixed large L suffices, e.g. 4004).
Cut there; the operator norm changes by at most \(\sqrt N\)
times that tail. The product \(A_\ell A_{\ell'}^*\) then has
ordinary Weyl labels of radius at most \(2R\) because the
inter-fibre fractional offsets cancel. In the exact expansion of
\(\|B_f\|_{2,\mathrm{av}}^2\), each pair has a unit Weyl scalar
and a pairing with \(E_\delta=K_C^*W_\delta K_C\),
\(\delta=\ell-\ell'\). The low projection of \(E_\delta\)
can be inserted exactly. There are \(O(N)\) pairs per difference,
and \(|\delta|\le C_\psi\sqrt N\). Using one packet op norm,
one HS norm, and Cauchy on the remaining differences gives
\[
 \|B_f\|_{2,\mathrm{av}}^2
 \le C\|f\|_{C^L}^2D_p N^{-b}
       \left(N^{-1}\sum_{|\delta|\le C_\psi\sqrt N}
                   \|P_{2R}E_\delta\|_{2,\mathrm{av}}^2\right)^{1/2}
       +O(\|f\|_{C^L}^2N^{-8}),                                 \tag{4}
\]
with \(b=.468\) or \(.478\) at the typical clock. No absolute
expansion in all middle labels is used.

**Joined low-low paths.** Write the mean in (4) as
\(N^{-1}\|P_B Q^d P_A\|_{\rm HS}^2\) on the adjoint Weyl Hilbert
space, with \(A=\{|\delta|\le C_\psi\sqrt N\}\), \(B=\{|v|\le 2R\}\),
and Q the actual compatible adjoint step (or swap endpoints and
use the adjoint). Let \(\mathscr U\) denote the matching actual
classical Fourier transport. For each step of the exact quantum
or classical integer lift use the **column-dependent** Taylor cap
from §3. The Taylor bound also applies to the classical linear
bracket generator: the same exponential majorant gives an
absolutely convergent weighted analytic series for an integer
Fourier input and solves its genuine Liouville equation on the
small real kick interval. In the reverse step charge the cap to
its own kick input, namely the forward **output** label.

Split at \(\lfloor d/2\rfloor\), propagating the smaller legs
toward a common middle fibre from the two endpoints.
For \(d\le .560\log N\) every retained half-label has radius
\(O(N^{.501+.280\log\Lambda})=O(N^{.99464})\), strictly interior
for large N. Both halves have operator tails \(O(dN^{-79})\)
on their deterministic input supports. Middle contraction is
therefore by **equal integer labels**, not by a modular alias.
Each joined retained path in its original forward chronology
satisfies \(v_{j+1}=Tv_j+n_j\), where T is the bare Fourier step,
and
\[
 r(n_j)\le9000\lambda|\tau|\max(r(v_j),r(v_{j+1}))+C\log N .
\]
The endpoints have adapted radius \(R_0=C_\psi R\). Solving the
stable recurrence from the first endpoint and the expanding
recurrence backward from the last gives, with \(M=\max_j r(v_j)\),
\[
 M\le R_0+(1-\lambda^{-1})^{-1}(9000\lambda|\tau|M+C\log N)
       \le 2R_0 .
\]
Thus one fixed projection to radius \(4R_0\) at every date leaves
the retained endpoint pairing exactly unchanged, both quantum
and classical. This statement is pathwise and precedes taking
any moduli. It is not a low-radius statement about an unclipped
whole-time single-endpoint forward history. Replace the retained
clipped factors by the exact clipped contractions, with the
same negligible tail.

In the clipped products apply [R14](physical_native_raw_synchronized_analytic.md)
only from one low input per step. Its interior sine/linear
difference is \(C R_0^3/N^2\) by the \(H^3\) generator bound;
the finite-width wrap layers cost
\(C_a N(R_0/N)^a\) by the \(H^a\) tail from that low input.
The exact metaplectic factor has the same interior action in the
two lifts. Telescoping the low contractions with \(a=10\)
gives endpoint block operator difference \(O(N^{-.496})\).
To square the normalized HS block difference costs only
\(\min(\operatorname{rank}P_A,\operatorname{rank}P_B)/N=O(1)\),
not the product of endpoint ranks.

**Classical two-box mean, including wraps.** Majorize the two
endpoint balls by Gaussian Fourier weights of widths \(R\) and
\(\sqrt N\); expanding squares and Poisson gives the positive
integral of \(K_R(x-y)K_{\sqrt N}(G^dx-G^dy)\), where G is
the actual forward or inverse map and
\(K_u(z)=u^2\sum_n e^{-\pi u^2|z+n|^2}\).
Except for a superpolynomial tail, the restrictions have radii
\(a=N^{.001}/R=N^{-.500}\) and \(b_0=N^{.001}/\sqrt N=N^{-.499}\).
On each initial contracting-coordinate slice in the first
ball, the expanding coordinate of the lifted output is
strictly monotone with derivative at least \(5.8^d\), by the
actual invariant cone near the diagonal bare cat; the lifted
curve length is at most \(C a6^d\).
Cover that curve by \(O(1+a6^d)\) bounded balls; it can meet at
most this many radius-\(b_0\) targets centered on distinct
integer translates of \(G^dx\). Each target restricts the
expanding input to length \(O(b_0 5.8^{-d})\). Multiplying
by the contracting slice length and kernel suprema yields
the normalized mean
\[
       C N^{.003}5.8^{-d}(1+N^{-.5}6^d).
\]
For \(.075\log N\le d\le .560\log N\) this is \(O(N^{-.128})\),
including the wrapping term \(O(N^{-.478})\).
The squared quantum comparison above is negligible.
Substitute into (4), and pair with the free compatible unitary
before summing character costs. The squared pointwise exponent
is \(.488+.468+.064=1.020\), or
\(1.042-\delta_\tau/2\) at the typical clock. This proves (2)
on the entire clipped interval.

## 6. Interlaced pair: the remaining near-touching endpoint

Put \(q=p-d>0\) and \(V=K_B\). On the output fibre of V use
\(X=V W_{-\ell}V^{-1}\) and
\(\mathcal E=X^{-1}W_k X W_{-k}\). Exact multiplication gives
\[
 W_\ell K_C W_k V W_{-\ell}K_A W_{-k}
  =(W_\ell K_C V W_{-\ell}) V^{-1}\mathcal E
            (W_k V K_A W_{-k}).                                  \tag{5}
\]
The two parentheses contain true p-legs. The exact geometric
\(C^{-1}\) from §2 is still inserted: the short middle gap
does not flatten the possibly non-negligible mixed phase.
We need a quantitative smooth operator bound for \(\mathcal E\),
not a scalar metaplectic phase or its Weyl \(\ell^1\) norm.

Use periodic translation derivations in the two adapted
eigendirections, and supremum of operator norms over compatible
fibres. The literal kick is \(e^{i\tau N g_N}\), where the
signed corrected \(g_N\) is a finite integer Weyl polynomial.
A Weyl \(W_n\) has exact commutator
\([W_n,B]=(\gamma_{J_0 n/N}B-B)W_n\), where \(\gamma_x\) denotes
physical translation of the operator, with
\(\gamma_x=\operatorname{Ad}(W_{NJ_0^{-1}x})\) on the plane.
The translation
integral pays \(N^{-1}\) with one derivative on B; the
metaplectic step transforms these derivations by reciprocal
powers of \(\lambda\). More quantitatively TRACE-496 §1
has shift radius at most 9 and
\(2\pi\sum_{n\ne0}|\widehat g_n||n|_1<50\).
Each adapted directional derivative on one support label
costs at most 1000; its shift in the adapted norm is
at most \(4|n|_1/N\). Thus
\(N\|[D^\beta g_N,B]\|\le1000(1000)^{|\beta|}\|B\|_{C^1_{\rm tr}}\).
Differentiating kick adjoint evolution to order M (\(1\le M\le10\))
leaves its highest homogeneous term isometric; every other term
has a positive-order derivative on \(g_N\), so the commutator
costs at most M derivatives of B. Duhamel and the binomial sum
give one-step seminorm growth at most
\(\lambda^M e^{1000(1001)^M|\tau|}\le\varrho^M\), \(\varrho=5.83\),
for both orientations. On order zero the adjoint is isometric.

Let \(W_a=e^{2\pi i H_a}\) on the plane with the real linear
generator \(H_a\). The commutator with \(H_\eta\) contributes
one Weyl derivative and an exact \(N^{-1}\); Duhamel gives a
bounded periodic correction from a kick. With the exact
metaplectic covariance, summing propagated corrections along V
as a geometric series gives
\[
 P_\eta=VH_\eta V^{-1}=H_{\eta_q}+R_\eta,\quad
 |\eta_q|+\|R_\eta\|\le C\lambda^q|\eta|,\quad
 \|R_\eta\|_{C^M_{\rm tr}}\le C_M\varrho^{Mq}|\eta|\quad(1\le M\le10).
\]
Both terms are linear in \(\eta\). The generator equality
holds on the common Schwartz domain and then by bounded
perturbation. Write
\(A=2\pi\sqrt N P_\eta\),
\(B=2\pi\sqrt N(\gamma_{J_0\theta/\sqrt N}P_\eta-P_\eta)\).
Here B has a scalar linear-translation part of size \(O(\lambda^q)\)
and a bounded periodic difference. The exchange is exactly
\(E_1=e^{iA}e^{-i(A+B)}\); \(E_t\) solves
\[
 E'_t=-iB_t E_t,\qquad
 B_t=\operatorname{Ad}(V)\gamma_{tJ_0\eta/\sqrt N}
                           \operatorname{Ad}(V^{-1})B .
\]
This is a bounded periodic ODE on every fixed middle fibre:
intermediate real Weyls may change the fibre, not the
commutator. Derivatives are taken in the bounded interaction
equation, not separately on the unbounded exponentials.
Put \(S_0=\varrho^q\). On a fixed real parameter box
the difference quotient gives \(\|D^jB\|=O(S_0^{j+1})\);
\(a\ge1\) \(\theta\)-derivatives cost
\(O(N^{(1-a)/2}S_0^{a+j})\). One \(\eta\) derivative
on this linear term is harmless. Derivatives in \(\eta\)
hitting the interaction translation instead cost additional
\(S_0^2/\sqrt N\) factors after \(\operatorname{Ad}(V^{-1})\).
For \(q\le .060\log N\) these factors are \(o(1)\).
All fixed parameter derivatives of \(B_t\) through order six
are thus \(O(S_0)\). The real unitary homogeneous evolution
and Duhamel induction give \(\|\partial^\gamma E_1\|\le
C_\gamma S_0^{|\gamma|}\) through order six.

For each character multiply this matrix-valued exchange by its
compact scalar profile \(f_\xi\). Fourier-separate the full
result in the four real parameters on a fixed box. Apply
\((1-S_0^{-2}\Delta_{\theta,\eta})^3\) by parts: summed over
characters the differentiated integral is bounded by the
Wiener derivative estimates of §2 and the preceding scaled
operator bounds. Coefficients are bounded in summed op norm
by \(C(1+c|(u,v)|^2/S_0^2)^{-3}\), so their total \(\ell^1\)
cost is \(C S_0^4\). The two actual p-packets in (5) have
the HS estimate (3) uniformly in the Fourier modulation,
because its Poisson center is arbitrary. Pairing (5) with
the free unitary and using normalized Schatten Hölder gives
\[
 |I(m)|\le C \varrho^{4q}D_p^2,\qquad
 \sum_{I_N}|I(m)|^2\le \frac{C\varrho^{8q}}{N}
                               (1+\Lambda^p/N)^2.              \tag{6}
\]
This costs at most \(O(N^{-.038})\) even for the larger p-range
\([.50,.60]\log N\) and \(q\le .060\log N\).
At the true typical p it is \(O(N^{-.1537+2\delta_\tau})\).
When \(d>.560\log N\) and \(p\le .58\log N\), \(q\le .020\log N\)
and (6) covers the entire remainder of (2); no endpoint
is skipped. The linked case \(q=0\) uses §4 instead.

The [finite verification record](../../evidence/research/native_smooth_planck_pairs/README.md)
checks exact ordinary Weyl chronology and the rational exponent
margins independently of any native long-clock computation.
