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

## Weighted cross-class first variation on every fixed odd-prime tower

Fix any odd prime \(p\). This includes \(p=3\), split primes, and
primes at which the order lifts later than the first power.
For \(N=p^k\), the actual first variation satisfies
\[
 N^{-2}\sum_{N<m<2N}w(m/N)C'_m(0)=O_{p,w}(N^{-1/3})
 \quad\text{and in fact}\quad o_{p,w}(N^{-1/3}).
\]
Here the derivative uses \(t=N\tau\), not \(\tau\).
This does not estimate the error of linearizing at the fixed
nonzero physical coupling.

Let \(d_0=\operatorname{ord}_{p}(S)\). The two eigenvalues
\(3\pm2\sqrt2\) are distinct modulo \(p\), in the split or
unramified quadratic algebra, so \(d_0\mid p-1\) in the split case
and \(d_0\mid p+1\) otherwise. Write \(a_*=v_p(b_{d_0})\ge1\),
finite since \(b_{d_0}\ne0\) over the integers. For \(s\ge a_*\) put
\(D_s=d_0p^{s-a_*}\) and \(B_s=b_{D_s}/p^s\). The identity
\(a_m^2-b_m^2/2=1\) gives \(v_p(a_{D_s}-1)=2s\) whenever
\(v_p(b_{D_s})=s\) and \(S^{D_s}\equiv I\bmod p\).
Expanding \(S^{D_s}=a_{D_s}I+b_{D_s}T\), \(T^2=I/2\), to the
\(p\)-th power then proves by induction that \(v_p(b_{D_s})=s\)
and the exact order modulo \(p^s\) is \(D_s\). At the initial
modulus \(p^{a_*}\), the order equals \(d_0\) by reduction and
the definition of \(a_*\); at each subsequent lift the order
multiplies by \(p\), by the first nonzero off-diagonal term.
In the same expansion
\(B_{s+1}\equiv B_s\bmod p^{2s-1}\), with modulus \(p^{2s}\)
for \(p\ge5\). In fact the first odd binomial term after
division by \(p^{s+1}\) is \(a_{D_s}^{p-1}B_s\), the intermediate
odd terms have valuation at least \(2s\), and the last term has
valuation \((p-1)s-1\).

The singular indices are exactly the multiples of \(d_0\): if
\(a_m\equiv1\bmod p\), the identity forces \(b_m\equiv0\bmod p\).
On nonsingular indices write \(\kappa=b/[8(a-1)]\). Then
\[
 a=\frac{32\kappa^2+1}{32\kappa^2-1},\qquad
 b=\frac{16\kappa}{32\kappa^2-1}.
\]
The denominators are units even for split primes, since
\((a-1)(32\kappa^2-1)=2\) on the image. Thus the nonsingular
indices modulo \(D_s\) inject into \(\mathbb Z/p^s\mathbb Z\);
no surjectivity is needed. Put \(\eta_j=b_j/[4(a_j+1)]\) for multiples
of \(D_s\). Multiplying \(S\)-powers gives the addition law
\(\eta_{j+j'}=(\eta_j+\eta_{j'})/(1+8\eta_j\eta_{j'})\) and the
mixed law \(\kappa_{m+j}=(\kappa_m+\eta_j/2)/(1+16\kappa_m\eta_j)\).
For \(m=m_0+D_s q\), expand these laws to obtain
\[
 \kappa_m\equiv\kappa_{m_0}
    +p^s q B_s(1-32\kappa_{m_0}^2)/16
      \pmod{p^{\min(3s,2s+v)}},\qquad v=v_p(\kappa_{m_0}).
\]
Indeed \(\eta_{D_s q}\equiv p^s q B_s/8\bmod p^{3s}\);
the quadratic term of the mixed law contains \(\kappa_{m_0}\),
and the cubic remainder is divisible by \(p^{3s}\).
Here one may compute \(\kappa_{m_0}\) in \(\mathbb Z_p\) from the
integer matrix at a chosen representative \(m_0\), and take
\(v=+\infty\) if \(\kappa_{m_0}=0\). If the valuation is at least
\(s\), only the combined high shell below is used.

Consider the complete exponential sum with phase
\(u\kappa_m/p^k+hm/D_k\), where \(u\) is a fixed nonzero integer prime to \(p\), and \(h\bmod D_k\).
We work with \(k\) large enough that \(\ell=\lfloor k/3\rfloor\ge a_*\). In the shell
\(v<\ell=\lfloor k/3\rfloor\) use
\(s=\max(\lceil k/3\rceil,\lceil(k-v)/2\rceil)\) and \(d=k-s\).
The \(q\bmod p^d\) summation vanishes unless
\(h+u B_s(1-32\kappa_{m_0}^2)/16\equiv0\bmod p^d\).
Here \(d>2v\) and \(s\ge d-v\).
After division by \(p^{2v}\), the unit square equation has at most
two roots modulo \(p^{d-2v}\), so there are at most
\(2p^{s-d+v}\) base labels and the shell sum is \(O_p(p^{s+v})\).
It is supported in \(h\) on the single residue
\(-uB_s/16\bmod p^{2v}\) (no condition if \(v=0\)).
For the combined shell \(\kappa\equiv0\bmod p^\ell\) take
\(s=\lceil k/3\rceil\), except that for \(p=3, k=3\ell\)
take \(s=\ell+1\). The expansion still holds modulo \(p^k\),
and \(d=k-s\ge2\ell-1\); consequently the Fourier support is
contained in \(h\equiv-uB_s/16\bmod p^{2\ell-1}\).
The absolute sum is at most \(p^{k-\ell}\) by injection at
modulus \(p^k\), regardless of the period length.

Extend \(a_N(m)=(m/N)w(m/N)\) by zero outside the original band
and fold it modulo \(D_k\) by summing the aliases. There are at most
\(O_p(1)\) aliases because \(N/D_k=p^{a_*}/d_0\) is fixed. The
cyclic variation of the folded weight is at most the ordinary
variation of the zero-extended weight: apply the triangle inequality
to its consecutive differences, including at the seam.
Summation by parts gives normalized Fourier coefficients
\(O_{p,w}((1+|h|)^{-1})\) for centered \(h\). In the completion,
a change of sign in the Fourier coefficient index is immaterial
to this bound. The harmonic sum over
a residue class modulo \(p^{2v}\) is
\[
 O\big((1+H_v)^{-1}+p^{-2v}\log N\big),
\]
where \(H_v\) is its smallest absolute integer representative.
Separate the closest term on each side of zero and sum the
remaining arithmetic progressions. Multiplying by the shell sizes
and adding all shells gives \(O(N^{2/3}+\sqrt N\log N)\) before
division by \(N\): the low shells have
\(p^{s+v}\ll_p p^{(k+v)/2}\), and the \(p^{-2v}\) terms form a
geometric series. This proves the claimed \(O\)-bound.

For the little-\(o\), the resonance centers are coherent reductions
of \(-uB_\infty/16\); for low shells \(2v\le2s-1\), and
for the high shell the retained modulus is \(p^{2\ell-1}\). With the \(p\)-adic logarithm,
\[
 B_\infty=\frac{2\log_p(\lambda^{d_0})}{p^{a_*}\sqrt2},
 \qquad \lambda=3+2\sqrt2.
\]
This follows from \(b_m=(\lambda^m-\lambda^{-m})/\sqrt2\) and
\(\lambda^{d_0}\in 1+p^{a_*}\mathcal O\) in a chosen split
or unramified embedding: use \(\lambda^m=a_m+b_m/\sqrt2\)
and apply \((\exp_p z-\exp_p(-z))/z\to2\) at
\(z=p^{s-a_*}\log_p(\lambda^{d_0})\).
Its logarithm is nonzero and lies in the disk of convergence of
the \(p\)-adic exponential. By
[Mahler's \(p\)-adic Lindemann theorem](https://ems.press/books/dms/252/4974)
it cannot be a nonzero algebraic number, because its exponential
is the algebraic \(\lambda^{d_0}\). In particular
\(-uB_\infty/16\) is not an ordinary integer, so \(H_v\to\infty\).
Split the shells at a fixed \(v_0\) and then let \(v_0\to\infty\);
the closest-term contribution is \(o(N^{2/3})\). The
\(O(\sqrt N\log N)\) contribution was already little-\(o\).
If \(p\mid u\), write \(u=p^j u_0\) with \(u_0\) a unit.
The phase is then the unit-frequency phase modulo \(p^{k-j}\),
with period \(D_{k-j}\); singular times are unchanged. Fold the
same original weight into this period, with at most
\(O_{p,u}(1)\) aliases, and repeat the proof. Since \(j\) is fixed,
\(o(p^{2(k-j)/3})\) is \(o(N^{2/3})\) before division by \(N\).
The three physical frequencies are fixed, so the sum of their
sine contributions has the asserted order for every fixed odd
prime. The implied constants are not uniform over \(p\).
No effective power improvement or nonlinear conclusion is implicit.


## Weighted first variation on dimensions supported by a fixed finite set of odd primes

For each finite set \(\mathcal P\) of odd primes,
\[
 N^{-2}\sum_{N<m<2N} w(m/N)C'_m(0) = o_{\mathcal P,w}(N^{-1/3})
 \quad (N\to\infty,\ p\mid N\Rightarrow p\in\mathcal P).
\]
Here \(C'_m(0)\) is a constant times \(m\) times a fixed linear combination of \(\sin(2\pi u\kappa_m/N)\) at \(u=71,97,127\), set to zero on all singular times (and possibly vanishing also at some nonsingular times). Use the exact first-variation formula above. We prove that the sum of any fixed nonzero harmonic with weight \(a_N(m)=(m/N)w(m/N)1_{\{N<m<2N\}}\) before division by \(N\) is \(o(N^{2/3})\). No uniformity for prime sets growing with \(N\).

### Fixed and divergent factors; exact completion
It suffices to show along every subsequence on which each prime exponent is either constant or tends to infinity, by the finite diagonal subsequence criterion. Thus write \(N=H\prod_{p\in P}p^{k_p}\), \(H\) fixed, \(P\ne\varnothing\), each \(k_p\to\infty\), and \((H,\prod_{p\in P}p)=1\). Fix the harmonic \(u\ne0\); put \(j_p=v_p(u)\), \(K_p=k_p-j_p\), \(n_p=p^{K_p}\), and \(G=\prod_{p\in P}p^{j_p}\). For sufficiently large \(N\), reduction of \(e_N(u\kappa_m)\) gives modulus \(N'=N/G=H\prod n_p\) and numerator \(u'=u/G\), a unit at every \(p\in P\). The nonsingularity restriction is unchanged, since the removed powers do not remove any divergent prime. Chinese remaindering reduces the phase at \(p\) to \(e_{n_p}(u' (N'/n_p)^{-1}\kappa_m)\); the factor at \(H=1\) is simply omitted.

Use local notation \(d_{0,p}=\operatorname{ord}_pS\), \(a_p=v_p(b_{d_{0,p}})\), \(D_{p,s}=d_{0,p}p^{s-a_p}\) and \(B_{p,s}=b_{D_{p,s}}/p^s\). Take a fixed common base \(B\), the lcm of all \(d_{0,p}\) and \(\operatorname{ord}_H(S)\) (order 1 if \(H=1\)). Let \(f_p=v_p(B)\), \(q_p=p^{K_p-a_p-f_p}\), \(Q=\prod q_p\), \(D=BQ\), with positive exponents for large \(N\). Then \(D\) is a common period, \(D/N'\) is a fixed positive rational number, and the weight folded onto \(D\) has Fourier coefficients \(O((1+|h|)^{-1})\) for centered \(h\) by bounded cyclic variation and \(D/N\) fixed. For \(m=m_0+Bq\), fixed \(m_0\bmod B\), all singular tests are fixed: at \(H\) the matrix is fixed, at \(p\) it depends on \(m\bmod d_{0,p}\). The \(H\)-phase is constant on each retained class. The local \(p\)-phase depends only on \(q\bmod q_p\) as all differences of that size are multiples of \(D_{p,K_p}\). Therefore after CRT on the variable \(q\bmod Q\), the complete \(h\)-sum on this residue class factors exactly as a phase times the product of its \(p\)-adic sums, with local time Fourier factor \(e_{q_p}(h (Q/q_p)^{-1}q)\). This holds for each independent shell vector as well.

### Local shell bounds and fixed resonance center
At each \(p\), apply the single-prime Cayley expansion from the preceding proof at \(K=K_p\), \(\ell=\lfloor K/3\rfloor\), and the same \(s=s(K,v)\) for low shells \(v=v_p(\kappa)<\ell\), or the same high-shell choice for \(v\ge\ell\), including the correction at \(p=3, K\equiv0\bmod3\). All \(s\) exceed \(a_p+f_p\) eventually. Split the local \(q\) into base residue modulo \(p^{s-a_p-f_p}\) plus that modulus times \(y\); this changes \(m\) by \(D_{p,s}\zeta_p y\), with \(\zeta_p=B/(d_{0,p}p^{f_p})\) a \(p\)-adic unit. The variable \(y\) has period \(p^{K-s}\), and its coefficient in the additive character at this modulus is
\[
 u'(N'/n_p)^{-1}\zeta_p B_{p,s}(1-32\kappa_{m_0+Bq}^2)/16
      + h (Q/q_p)^{-1}.
\]
Thus summation in \(y\) forces the same square congruence, with a unit scalar, as the single-prime proof. The base labels still inject modulo \(p^s\): equality of labels forces equality of the matrices modulo \(p^s\), hence time congruence modulo \(D_{p,s}\), and then equality of the local \(q\)-residues. Consequently the respective magnitudes \(A_p(v)\) can be bounded by \(2p^{s+v}\) and \(p^{K-\ell}\) in low and combined high shells. The Fourier support condition is a single residue \(h\equiv r_p\bmod p^{e_p}\), where \(e_p=2v\) in low shells, \(e_p=2\ell-1\) in the high shell and
\[
 r_p=-\frac{u'B_{p,\infty}}{16}\frac{D p^{a_p}}{d_{0,p}N'}.
\]
Indeed \(\zeta_p(Q/q_p)/(N'/n_p)=D p^{a_p}/(d_{0,p}N')\), an exact rational unit independent of all \(k_p\), and the coherence of \(B_{p,s}\) suffices for the stated moduli. By the same Mahler result as the single-prime proof, this fixed \(p\)-adic center cannot be an ordinary integer, as it is a nonzero algebraic multiple of a nonzero transcendental logarithm.

### Completion bound with unequal exponents
For a shell vector, all its Fourier support lies on a single residue modulo \(R=\prod p^{e_p}\), so the coefficient sum has bound \(O((1+J)^{-1}+R^{-1}\log N)\), where \(J\) is the smallest absolute integer representative, allowing \(J\) larger than the centered window if the class is absent. Summing the \(R^{-1}\) term factors: \(\sum_v A_p(v)p^{-e_p}=O_p(p^{K_p/2})\) by a geometric series in the low shells and \(p^{K_p-3\ell+1}=O_p(1)\) in the high shell. This gives \(O(\sqrt{N'}\log N)=o(N^{2/3})\) after the fixed \(m_0\)-sum. Also \(\sum_v A_p(v)=O_p(p^{2K_p/3})\). Choose any one divergent \(p_0\). Its low shells \(v\le v_0\) contribute \(O_{p_0,v_0}(p_0^{K_{p_0}/2})\); after multiplying other local total bounds, this is \(o(N^{2/3})\). On all other shells, for \(K_{p_0}\) large, \(e_{p_0}\ge2v_0\); every integer satisfying full support also represents \(r_{p_0}\bmod p_0^{2v_0}\). The least absolute representative of this latter congruence goes to infinity with \(v_0\), by nonintegrality and finiteness of bounded integer sets. Thus the closest-term contribution divided by \(N^{2/3}\) has limsup tending to zero. This proves little-o along each fixed/divergent subsequence, hence on the entire finite-prime dimension family. No bound used relative growth of the divergent exponents.

See the [finite BigInt replay](../../computations/verification/replay_fixed_smooth_cross_bloch_20261204.js) for 48,000 exact composite phase checks and 109,600 local affine slope and resonance checks, including 1,326 high shells. The computation checks finite identities rather than the asymptotic estimate. This extension still only estimates the derivative in \(t=N\tau\) at zero.
