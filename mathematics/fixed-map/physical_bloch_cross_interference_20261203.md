# Physical Bloch cross-interference in the original Heisenberg window

This note evaluates the first variation of one signed subtotal of the physical
trace energy, then proves five finite signs at the literal coupling. It does
not evaluate the full signed trace remainder or prove the pair law.
Throughout, \(N\ge3\) is odd, \(S=\left(\begin{smallmatrix}3&4\\2&3\end{smallmatrix}\right)\),
\(L=S^{-1}\), \(t=N\tau\), and \(U_N=e^{itA_N}M_N\) uses the
[ordinary midpoint symbol](fixed_map_path_model.md), not the raw modular
symbol in place of its midpoint counterpart. All classes in the
finite certificate include repeats.

## Which part of the trace is measured?

Use the [exact marked Bloch return](physical_dense_winding_mass_and_sign_20261202.md)
and let \(n=(L^m-I)x\) be the plane winding of a fixed-point sector.
Changing \(x\) by an integer vector changes \(n_1\) by a multiple of \(d\),
where \(d=2\) for odd \(m\) and \(d=4\) for even \(m\), since the first row
of \(L\bmod4\) is \((-1,0)\). A cyclic shift negates that residue. At odd
times use classes \(P_e,P_o\) by parity; at even times use \(P_0,P_2,P_o\)
with \(P_o=P_1+P_3\) and \(P_1=P_3\) by cyclic invariance. Write
\(C_m(t)=\sum_{c\ne c'}P_c\overline{P_{c'}}\). This is the cross term
between classes, not the within-class interference. For the marked
traces \(T_j\) with character \(e(jn_1/d)\), Fourier inversion gives
\[
C_m=
\begin{cases}
 (|T_0|^2-|T_1|^2)/2,&m\text{ odd},\\
 (|T_0|^2-|T_2|^2)/2+|T_0+T_2|^2/8-|T_1|^2/2,&m\text{ even}.
\end{cases}
\]
Indeed at even times \(T_0,T_2=P_0+P_2\pm P_o\) and \(T_1=P_0-P_2\).
A common scalar for all the \(T_j\) does not affect the formula.

### Exact translation back to the untwisted fibre

Let \(W_N(v)\) denote the symmetric Weyl translation on the plane in
physical coordinates \(v=(q,p)\):
\(W_N(q,p)f(x)=e(Np(x-q/2))f(x-q)\). Write
\(\Omega(v,w)=v_1w_2-v_2w_1\) and \(R_k=(-1)^{Nk_1 k_2}W_N(k)\) for
integer \(k\). Then \(W_N(v)W_N(w)=e(-N\Omega(v,w)/2)W_N(v+w)\).
With plane metaplectic \(U_L\), use \(U_LW_N(v)U_L^*=W_N(Lv)\).
Let \(K_f=e^{i\tau N\operatorname{Op}^{pl}_N(f)}\) and
\(\mathcal V=K_gU_L\). Periodic symbols commute with all \(R_k\) and
these are identity on the untwisted fibre. Conjugation of the exact
plane Weyl operator by \(W_N(-v),W_N(v)\) translates the symbol to
\(f\circ R_v^{\rm tor}\), where \(R_v^{\rm tor}\) is ordinary translation
by \(v\). This follows directly by changing the variables in its Weyl
kernel, and holds for the exponential by functional calculus.

For \(k_m=(L^m-I)v\in\mathbb Z^2\), \(W_N(v)\) identifies the trivial
fibre with a Bloch fibre of character
\(n\mapsto e(\pm N\Omega(n,v))\), the sign depending on the convention for
linearized winding (irrelevant at order two, permutes +/− at order four).
Indeed use \(W_N(v)R_nW_N(-v)=e(N\Omega(n,v))R_n\) and the eigencharacter
definition. Commute the unperturbed metaplectic powers through the kick
word, then conjugate by \(W_N(v)\). On the trivial fibre the result is
\[
  W_N(-v)\mathcal V^m W_N(v)
  \simeq \epsilon_{m,v,N}\,(K_{g_v}M_N)(K_{g_{L^{-1}v}}M_N)\cdots
       (K_{g_{L^{-(m-1)}v}}M_N),
\quad
 \epsilon_{m,v,N}=e\big(N\Omega(v,L^m v)/2\big)(-1)^{N(k_m)_1(k_m)_2},
\]
where \(g_a(q,p)=g((q,p)+a)\), and on the RHS \(K_f\) and \(M_N\)
are the untwisted finite matrices. The possible global metaplectic-fibre
phase is the same as for \(v=0\) and may be fixed once. For the algebra,
\(W_N(-v)\mathcal V^m W_N(v)\) first yields the ordered product
\(\prod_{j<m} U_L^j K_{g_{L^{-j}v}} U_L^{-j}\) and last factor
\(W_N(-v)U_L^m W_N(v)=\epsilon_{m,v,N}R_{k_m}U_L^m\).
All factors in the product commute with \(R_{k_m}\), so it disappears
on the trivial fibre. This derivation is exact for every N and m with
the specified integer condition, with no accumulation of Egorov error.

- \(v=(0,1/2)\): \(S^j v=v\bmod\mathbb Z^2\) for all j. This is the
  parity character at odd N and its trace equals \((-1)^m\) times the
  ordinary trace with the half-shifted kick \(g(q,p+1/2)\). The scalar
  can also be checked by the bare calculation below; for each one-step
  \(\Omega(v,Lv)=1\) and \(k=(-2,1)\) has even product.
- \(v=(0,1/4)\) at even m: \(S^jv=(-1)^jv\bmod\mathbb Z^2\);
  \(k_m\) is integer and \(N\) odd permutes the two primitive order-four
  characters. The corresponding trace is a bare scalar of modulus one
  times the ordinary trace of the alternating product
  \((K_{g_{+v}}M_N K_{g_{-v}}M_N)^{m/2}\).
  The opposite order is conjugate by a cyclic shift and has identical
  trace. The scalar is the same for +v and -v by its quadratic formula.
  Its phase is only relevant if comparing different quarter and half
  channels linearly, not in \(|T_1|^2\) above.

## Bare map

For the bare map, let \(F=\operatorname{Fix}(G)\) with \(G=L^m\) acting
on the torus. The quadratic action on \(F\) is
\(s(x)=(\Omega((G-I)x,x)+n_1n_2)/2\bmod 1\). Expanding it gives the
polarization \(s(x+v)-s(x)-s(v)=\Omega((G-I)x,v)\bmod1\).
In particular, \(v=(0,1/2)\) belongs to \(F\), and translation by \(v\)
inserts the parity character with scalar \((-1)^m\). Thus the associated
trace is \((-1)^m T_0\). This scalar also follows by the one-step
translation formula above.

The map \(F\to\mathbb Z^2/(G-I)\mathbb Z^2\), \(x\mapsto(G-I)x\), is
an isomorphism. The pairing \(\Omega((G-I)x,v)\bmod1\) on \(F\) is
nondegenerate: if \(v\) pairs integrally with all integer representatives
then \(v\) is an integer vector. Squaring any \(T_j\) and summing the
base variable by this polarization leaves only \(v\in F[N]\).
There \(e(Ns(v))=1\), since it is an even character of the odd-order
group \(F[N]\). The Bloch characters of order dividing four likewise
restrict trivially to \(F[N]\). All squared moduli are therefore
\(|F[N]|\). For even \(m\), parity gives \(T_2=T_0\); for odd \(m\) only
the moduli enter. Substitution yields \(C_m(0)=0\) in both cases.
In particular, vanishing of this subtotal alone is compatible with
large arithmetic returns of the complete trace.

## First variation and exact nonvanishing

Here use the finite Weyl-label convention, in which
\(G=S^m=\left(\begin{smallmatrix}a&b\\b/2&a\end{smallmatrix}\right)\) modulo
\(N\). Write \(A_N=D+H\), with \(H\) the hopping part; the half-shifted
kick has generator \(D-H\). Let \(E_m(t)\) be the original squared trace
minus the half-shifted squared trace, both at time \(m\).

**Theorem.** \(E'_m(0)=2C'_m(0)\), and the derivative is nonzero
exactly when \(\gcd(a-1,N)=1\) and \(N/\gcd(b,N)\notin\{1,7\}\).
At each such \((N,m)\), both \(E_m(N\tau)\) and \(C_m(N\tau)\) are
transcendental for every real, nonzero algebraic \(\tau\). Along the
prime dimensions \(N=p>7\), at most \(O(p/\log p)\) times in the
original window fail this sufficient test. This does not give a lower
bound uniform in \(N\), a result on primitive-only finite signs, or
an asymptotic value of the signed average.

1. With z_m(t)=Tr((exp(itA)M)^m), cyclicity gives z'_m(0)=im Tr(AM^m). Consequently
E'(0)=-4m Im[overline(Tr M^m) Tr(HM^m)].
For odd m, C=E/2. For even m write Z0,Zh for the original/half-shift traces on the standard fibre and Zq for the alternating-quarter trace. The common-metaplectic convention gives Z0(0)=Zh(0)=z, and half-translation scalar +1; the quarter scalar has modulus one and cancels. In the definition C=E/2+|Z0+Zh|²/8−|Zq|²/2 one has (|Z0+Zh|²/8)'=(|Z0|²+|Zh|²)'/4. The average of the two quarter-shift generators is D, since the two shifted hopping functions have opposite signs. Thus the ordered product defining Zq has |Zq|² derivative equal to the arithmetic average of the original and half-shift energy derivatives at zero: each of the m summands has insertion trace Tr(A_{±}M^m). Hence C'(0)=E'(0)/2 also for even m.

2. T(u)T(v)=e_N(Omega(u,v)/2)T(u+v), Omega(x,y)=x1 y2−x2 y1, and M^mT(v)M^-m=T(Gv) by the displayed canonical finite kernel (can check the two generators). If some prime p divides both N and a−1 then b²=2(a²−1) implies b=0 mod p. Hence G=I mod p, y=(0,N/p) is in ker(G−I), and conjugating T(l,k)M^m by T(y) multiplies its trace by e_p(−l), nontrivial for l=±1. All hopping insertion traces vanish: E'(0)=0. Otherwise I−G is invertible because det(I−G)=2(1−a) is a unit. The Weyl-basis trace of Ad(M^m) is then 1, so |Tr M^m|=1. For w=(l,k), z=(I−G)^−1w, conjugate M^m by T(z):
T(z)M^mT(−z)=e_N(−Omega(z,Gz)/2)T(w)M^m.
Inverting I−G gives Omega(z,Gz)/2 = (b k²−(b/2) l²)/(4(a−1)) = kappa (2k²−l²), where kappa=b/[8(a−1)] in Z/N. Multiplication by the sign (−1)^{lk} gives the ordinary W(l,k) ratio. Alternative independent proof when b is a unit: intertwiners are unique, so M^m agrees up to scalar with the chirp kernel e_N(−(ax²−2xy+ay²)/(2b))/sqrt(N); completing its diagonal square gives the same answer because b/[8(a−1)]=(a+1)/(4b). This derivation does not assume intermediate powers are nonsingular.

3. H is the quantization of r(q+1/2)cos(2πp−alpha)/100. Its Fourier factor (−1)^k from the q translation cancels (−1)^{lk} for l=±1; summing over the two hopping signs gives cos(alpha)/100=−3/500 times R=Σ rhat(k)e_N(kappa(2k²−1)). The aggregate coefficients for |k|=0,1,6,7,8 are 1,1,−1/2,−1,−1/2 respectively. The first pair gives 2 cos(x), where x=2πkappa/N, so
Im R = −(sin(71x)+2sin(97x)+sin(127x))/2,
E'(0)= (3/125)m Im R.
Let Y=e_N(kappa), a primitive n-th root n=N/(b,N). Im R=0 iff P(Y)=0, with
P=X^254+2X^224+X^198−X^56−2X^30−1.
Its only odd cyclotomic orders are 1 and 7. Indeed P mod 2=(X^56+1)(X^198+1)=(X^7+1)^8(X^99+1)^2. If Phi_n divides P with n odd, its roots mod 2 have exact order n (separability of X^n−1), forcing n|7 or n|99. If n|99 then sin(71x)+sin(127x)=0 (frequencies 99±28) and sin(97x)=−sin(2x); since n odd, n=1. Conversely all Y^7=1 give 1,−1,1 for the frequencies mod 7; sine sum vanishes. This proves the iff.

4. M and all kick generators have algebraic complex entries (including all p-translation phases of half/quarter). Hermitian spectral projectors are algebraic by polynomial interpolation with the distinct algebraic eigenvalues, regardless of degeneracies. At real t each trace word and its complex conjugate hence has a finite exponential expansion in frequencies i times real algebraics with algebraic coefficients. Products, sums and the full energy contrast preserve this property. If a grouped expansion has nonzero derivative at 0, some nonzero-frequency coefficient survives. Lindemann–Weierstrass then prevents any algebraic value at any nonzero algebraic t, since subtracting that value only changes the coefficient of exponent zero. This applies to E and C. Nonzero algebraic linear combinations whose total derivative is known to be nonzero are also transcendental. The actual original smooth weight has not been shown to possess algebraic samples and the signed full-window derivative may cancel. Strict positivity of a weighted ABSOLUTE or squared cross distance as a real number at a finite N follows from any good time with strictly positive weight, without any uniform scale. No asymptotic value of the smooth signed average follows.

5. For prime N=p>7 the good criterion is simply G≠±I. The exceptional powers are multiples of h_p, the order in PSL_2. If p divides the positive integer b_{h_p}=(lambda^{h_p}−lambda^{−h_p})/sqrt(2), then h_p ≥ (log p−O(1))/log lambda. This gives O(p/log p) exceptions in the original window; absolute normalization is not addressed, and this asymptotic is through prime dimensions, not density one of all integers.


## Five finite certificates with the *actual* prescribed smooth weight (all signed times)
Define φ(x)=exp(−1/(1−x²)) on |x|<1 and 0 outside, ŵ=(φ*φ)² (the original w has one further common positive normalization). Put A*=N^−1 Σ_{N<m<2N} m f_m ŵ(m/N), taking f_m=0 on the singular times. Exact outward intervals, as verified by the accompanying integer BigInt checker:
N=11: (−0.000249,−0.000246);
121: (0.000386,0.000477);
1331: (0.008916,0.009812);
14641: (0.004684,0.014478);
161051: (−0.127514,−0.020445).
The leading term of Σ ŵ(m/N)C_m(t) is t N (3/250) A*. At any time, including non-unit or singular G−I, all Weyl insertions have trace ≤N. For each shifted generator, the sum of absolute Fourier coefficients is smaller than 2 (use the product defining \(r\)); hence its operator norm is smaller than 2. A trace of an \(m\)-kick word has absolute \(j\)-th Taylor coefficient at most \(N(2m)^j/j!\), by expanding the exponentials and using the product norm. This bound holds also for the conjugate series on real \(t\). The sum of the absolute scalar coefficients of the products of trace factors in \(C_m\) is at most 2, including both parities. The tail from order two is at most \(16N^2(m|t|)^2e^{4m|t|}\). Since ŵ≤4, summing over m gives ≤256 N^5 t² exp(8N|t|). For N<2×10^5, t=10^−80 N, this divided by N|t| is ≤512N^5×10^−80 <2×10^−51. Hence the actual full signed original-weight observable at literal tau has signs negative, positive, positive, positive, negative at these five consecutive powers. This result is for full Bloch classes and their cross subtotal, not the entire Q statistic or a limiting signed statement.

Exact quadrature details: L=4096, K=10^5. Bound Kφ(j/L) by integer endpoints via positive Taylor expansion of exp(x), x=L²/(L²−j²), to degree 100 in fixed-point with outward floor/ceil (scale 10^28), paying twice the next term for x<16; for x≥16, φ<1/K (use e>5/2). At t=k/L, since x,t−x∈[0,1] and move in opposite directions, endpoint products across each integration cell bound (φ*φ)(t). For intermediate t use monotonicity of the autocorrelation: represent the even decreasing bump as a positive mixture of indicators of centered intervals, whose convolution is decreasing for positive argument. The integer quadrature sums are ≤L(10^5+1)²<2^53 and exactly represented. For trigonometric enclosures use standard 3.14159265<π<3.14159266, reduce by quadrants to [0,π/2], and round down the lower rational approximation for the angle at scale Z=10^9. The angle differs from the true argument by <7/Z. The floor-rounding error in every Taylor magnitude recurrence is <3 units because the largest ratio is <2/3. Sum nine successive signed terms (through degree 17); next true sine error ≤2^19/19!<1/Z, so each returned sine integer differs from Z sin by <50. The sum has total absolute frequency coefficient 4 (counting the factor 2), giving ±200 integer units in the sine numerator. Final sign enclosures computed by inclusive integer arithmetic. See the [integer checker](../../computations/verification/check_physical_bloch_interference.js). The checker accepts grids 4096 and 8192. Its output uses outward integer endpoints in units of 10^-9. Neither the finite certificate nor the algebraic theorem estimates the asymptotic size of the full trace defect.
