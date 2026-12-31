# Compact exterior clocks: uniform gauge-free rank-one Lévy and Dyson Casimir rate comparison at every finite excitation depth

**Scope.** Exact rate comparison for neutral irreducible characters of bounded exterior depth, including arbitrarily small microscopic rates. This is not a uniform pointwise semigroup comparison, not native stationarity, and not a proof of BGS. The two-hole harmonic mean source supplies the exact sharper scalar rate.

Let S={0,...,N-1}, and let A be a strictly increasing neutral N-set of integer exponents, meaning sum A=sum S. Center both sets by (N-1)/2. Write P_k(A) for their centered power sums, ΔP_k=P_k(A)-P_k(S). The normalized one-coordinate character is
\[
 f_A(e^t)=\frac{(N-1)!}{(e^t-1)^{N-1}}\sum_{a\in A}\frac{e^{ta}}{\prod_{b\in A\setminus\{a\}}(a-b)}.
\]
Let W be the integer character weight: f_A(e^t)=E e^{tW}. Its mean is zero by neutrality. The gauge-free cot-level Lévy generator J has eigenvalue -2π E|W|; the unscaled Laplacian Casimir is ΔP_2, and the microscopic Dyson rate is a fixed normalization times ΔP_2/N².

Define H_A(t)=sum_{k>=0} h_k(A_centered)t^k/(N)_k, where (N)_k=N(N+1)...(N+k-1) and h_k is the complete homogeneous symmetric polynomial. The elementary divided-difference identity
\[
 \sum_a a^{N-1+k}/\prod_{b\ne a}(a-b)=h_k(A)
\]
holds for distinct entries, from partial fractions of prod(1-a x)^(-1) or its expansion at infinity. Lower powers have zero divided difference. Therefore f_A(e^t)=H_A(t)/H_S(t): the common exponential centering and (e^t-1) factors cancel since f_S=1. The generating functions are entire near t=0 and H_S(0)=1. This also handles centered half-integer entries for even N.

Neutrality gives P_1=0. Newton's elementary expansions h_2=P_2/2, h_3=P_3/3, h_4=P_2²/8+P_4/4 yield
\[
 \boxed{E W²=\frac{\Delta P_2}{(N)_2},}
\]
and
\[
 \boxed{E W⁴=\frac{3(\Delta P_2)^2+6\Delta P_4}{(N)_4}
 +6P_2(S)\Delta P_2\left[\frac1{(N)_4}-\frac1{(N)_2^2}\right].}
\]
The cross term follows by division of the two generating series, not by an independence assumption. Its coefficient is negative for every N>=2.

Suppose there are at most p exterior points, all centered absolute coordinates <=RN, R>=1. Every exterior point has greater absolute centered coordinate than every sea hole. Pair the equally numerous exterior points and holes arbitrarily; then each squared difference is nonnegative, ΔP_2<=pR²N², and ΔP_4<=2R²N²ΔP_2. Dropping the negative cross term gives
\[
 E W^4\le (3p+12)R² E W²
\]
since (N)_4/(N)_2=(N+2)(N+3)>=N². By Hölder interpolation, E W²<= (E|W|)^{2/3}(E W⁴)^{1/3}; since W is integer, E|W|<=E W². Thus
\[
 \boxed{\frac{\Delta P_2}{(N)_2 R\sqrt{3p+12}}\le E|W|\le\frac{\Delta P_2}{(N)_2}.}
\]
Zero Casimir causes no division issue (both moments and rates vanish). No minimal exterior clock, separation between exterior points, or cancellation estimate is needed. The comparison applies simultaneously to every nonconstant character of a fixed positive product hierarchy because its depth is at most twice its number of ratio factors.

## Global all-depth comparison with relativistic heat

The compact clock restriction can in fact be removed. Set r_0=(N-1)/2. Any exterior coordinate e has e²<=r_0²+ΔP_2 by the same arbitrary pairing: its individual squared increase is at most the sum of all nonnegative increases. Every hole has squared coordinate <=r_0². Hence ΔP_4<=(2r_0²+ΔP_2)ΔP_2. With v=E W²=ΔP_2/(N)_2, the exact quartic identity implies
\[
 E W^4\le \frac{9(\Delta P_2)^2+12r_0^2\Delta P_2}{(N)_4}\le9v²+3v.
\]
The final inequality uses (N)_2²<=(N)_4 and 4r_0²<=(N+2)(N+3). Hölder and the integer constraint, together with Cauchy--Schwarz, now give **every neutral character, no excitation or clock restrictions**:
\[
 \boxed{\frac{v}{\sqrt{3+9v}}\le E|W|\le\min(v,\sqrt v).}
\]
Thus the full central Haar L² Dirichlet form of the cot-level rank-one generator is comparable, with absolute dimension-independent constants on the whole neutral sector, to the relativistic spectral heat generator with symbol sqrt(1+v)-1. For instance sqrt(1+v)-1=v/(sqrt(1+v)+1) lies between v/(2sqrt(1+v)) and v/sqrt(1+v), whereas the lower bound is at least v/(3sqrt(1+v)) and the upper bound is at most sqrt(2)v/sqrt(1+v). This is a global comparison of **quadratic forms** by character orthogonality and extends from finite character sums to the closed form domains. It is not a pointwise comparison of Markov distributions or a positive-kernel order.

**Boundary:** this gives a uniform spectral rate and Haar L² Dirichlet-form comparison on the compact exterior sectors. It does NOT imply a uniform L∞ semigroup comparison of native probes. Character amplitudes evaluated at a fixed U can be enormous, and the signed Toeplitz coefficients may cancel before a changed multiplier. Moreover R is a fixed exterior-clock cutoff, not a uniform tail estimate in native norms. To use it for the actual problem one needs a bounded positive-probe functional-calculus/graph-core estimate, not merely pointwise rate inequalities. No such estimate is asserted.

Dependencies: exact two-hole harmonic mean `micro-heat-31/gauge_free_levy_two_hole_harmonic_mean.md`; exact bounded exterior depth `native_full_positive_ratio_finite_hole_character_cancellation.md` §1. Confluent Weyl alternants are classical; only the explicit uniform compact-exterior comparison is derived here.
