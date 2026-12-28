# Signed, matrix-marked words of the literal Floquet map: a local crossed-product trace law

Use 0a5d61a46f5f8ae6747e426e8b83c51facdfd9d75bb2b88c3a06527a975bc643
and the genuine one-body good grids of
2d4da90de31bf0157291092ca26fc446faaddb8af5b7148cd62105dc511217e0,
on the zero twist of the physical N=41^n, τ=10^-80. Keep its fine and
coarse exponents 0<a<K0, 0<b<a/3, b+a/8<1/2, signed clock cap
T=floor((a/8)log_λ N), and a good coarse translated structural-charge
grid C of mesh 1/floor(N^b). For any finite-dimensional coefficient
space K of any dimension, choose arbitrary (possibly nonnormal,
noncommuting) contractions D_{i,C} on K, independently for each mark i
and cell C. Define the actual operator-valued positive-map quantization
$$ A_i(s_i)=\sum_C (U_N^{-s_i} M(C) U_N^{s_i})\otimes D_{i,C},\quad
 W=(U_N^m\otimes I) A_1(s_1)\cdots A_r(s_r),\quad |s_i|\le T.$$
All A_i are op contractions. Any interleaved word of native positive
or negative times with these marks is in this form when commuting the
explicit powers to the left, taking m its true net time and s_i the
resulting partial clocks. The coefficient order below is the original
ordered multiplication and is not cyclically rotated. Let
$$ B=\int_{\mathbb T^2}\prod_{i=1}^{r} D_{i,\operatorname{cell}(h(F^{s_i}x))}
                    \,dx ,$$
where dx is the physical invariant area probability. Uniformly in K,
contractions, r, and the clocks, for some ν>0,
$$
 \| (\mathrm{tr}_N\otimes\mathrm{id})(W)-{\bf1}_{m=0}B\|_{op}
     \le C(r+1)N^{-\nu} \qquad(|m|\le T). \tag{1}
$$
This is signed full-word amplitude cancellation with arbitrary actual
matrix-valued marks, not just a comparison of positive outcome laws.
For example it covers a polynomially growing number of marks so long
as rN^-ν→0; the clocks themselves stay in the logarithmic corridor.

Let Q_I be a whole Floquet spectral arc projector with y=tr_N Q_I
and s=|I|, s log N→∞. Then uniformly for **all** |m|≤T/2,
$$
 \left\|\frac{(\mathrm{tr}_N\otimes\mathrm{id})[(Q_I\otimes I)W]}{y}
 -\left(\frac1s\int_I e^{2\pi i m\theta}d\theta\right) B\right\|_{op}
 \le C\frac{(r+1)N^{-\nu}+(\log N)^{-1}}s .
 \tag{2}
$$
In particular on a window shrinking slowly compared to 1/log N the
net-time scalar need not vanish: its correct factor is the ordinary
arc Fourier coefficient divided by the arc length. Rates and conclusions
must not be carried to |m| beyond the proved logarithmic horizon or
to Heisenberg-time traces. Positive instrument feedback is a different
result and is not needed in this deterministic ordered-word statement.

**Dimension-free per-packet reduction.** Write R_j for the retained
fine packets of 2d4da90d with rank weights p_j, each with a deterministic
classical coarse itinerary f_s(j). Their complement has normalized rank
O(N^-κ), and for all unit ψ in R_j, all |s|≤T, the actual effect
E_{f_s(j),s}=U^-s M(f_s(j))U^s has probability ≥1−l_N with
l_N=O(N^-κ). The total variation between the tracial hidden fine-rank
record trajectories and the indicated continuous classical trajectories
at *all allowed times* is O(N^-κ), independently of r; effect failures
and discarded masses may use different positive κ. The native
spectral compression (2) of 0a5d61a4 remains valid on every good R_j.

For V_s=Σ_C |C⟩⊗sqrt(E_{C,s}) on the physical system, each A_i(s)
is (V_s*⊗I) diag_C(D_{i,C}) (V_s⊗I), with identity system factors
understood. On R_j⊗K, the weight of all wrong labels after V_s is in
op norm at most sqrt(l_N), since the wrong-effect compression on R_j
is ≤l_N I. The diagonal comparison to I⊗D_{i,f_s(j)} vanishes on the
correct label and has norm ≤2 elsewhere. Thus
$$\|(A_i(s_i)-I\otimes D_{i,f_{s_i}(j)})(R_j\otimes I)\|_{op}
       \le 2\sqrt{l_N}.$$
This holds even on entangled inputs, at arbitrary coefficient dimension.
The standard product telescope takes all earlier ideal factors to the
right of the replaced one, preserving R_j⊗K, and leaves actual
contractions on its left. Consequently the whole product on that packet
is within 2r sqrt(l_N) of I⊗B_j, B_j=∏_i D_{i,f_{s_i}(j)}.
Taking the normalized physical partial trace in a basis adapted to the
packets, after any left physical contraction C, costs at most this
same bound and O(rank_remainder/N). Indeed for every physical basis
vector v, the coefficient map (⟨v|⊗I)(C⊗I) times the column error on
|v⟩⊗K has op norm bounded by that column's estimate, and the d
columns are averaged, not added without normalization. The resulting
sum is Σ_j tr_N(C R_j) B_j. When C=I, replacing Σ_j p_j B_j by B costs
O(N^-κ) by the total variation trajectory coupling. When C=U_N^m and
0<|m|≤T, |tr_N(C R_j)|≤p_j C N^-κ by near orthogonality of the
actual recurrency-excised packets. This proves (1).

**Shifted band-limited interval, uniformly oscillatory test.** For any
unit v in R_j let μ_v be its true Floquet circle law. At all nonzero
|l|≤T we have |μhat_v(l)|≤C N^-κ, and μ_v gives at most C/T to
every interval of length 1/T (Fejér argument in 0a5d61a4). Take
n=floor(T/4); the normalized positive Jackson kernel made by squaring
the normalized Fejér kernel of degree n−1 has degree 2(n−1)≤T/2
and boundary-strip estimate from 0a5d61a4. Replace 1_I by 1_I*J;
its L¹(μ_v) and L¹(Haar) errors are both O(1/T), uniformly including
atoms at the endpoints. **Multiply the already smoothed indicator by
exp(2πimθ)**; do not smooth the rapidly oscillating product. The
absolute pointwise error is unchanged and every shifted Fourier
frequency is ≤T. Except for the zero frequency, integrating against
μ_v rather than Haar costs O(N^-κ log T), because the unshifted
interval coefficients are bounded by C/(1+|l|). The constant
frequency has no error since both laws are probabilities. Therefore
$$
 \left|\int_I e^{2\pi im\theta}d\mu_v(\theta)
              -\int_I e^{2\pi im\theta}d\theta\right|\le C/T
       \quad(|m|\le T/2).
$$
Averaging over the packet basis gives
tr_N(Q_I U_N^m R_j)=p_j[∫_I exp(2πimθ)dθ+O(1/T)], uniformly with
possibly complex errors. Use the preceding partial-trace estimate with
C=Q_I U_N^m and the single classical trajectory coupling. Dividing by
y≥s/2 and using |y−s|≤C/T, |∫_I exp(2πimθ)dθ|≤s yields (2).
No growing factor |m|/T was introduced by a variation estimate.

For fixed bounded marks admitting uniform approximation by these cell
functions, the net-zero versus nonzero rule is the familiar tracial
crossed-product moment law of the classical invertible system. The
assertion here is on actual quantized, possibly N-dependent cells,
fully signed logarithmic clocks, window conditioning and uniform
matrix amplification. It is not a classification theorem for an entire
operator algebra of the quantum map.
