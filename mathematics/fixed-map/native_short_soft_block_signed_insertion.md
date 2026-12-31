# Genuine short soft-block replacement in the original signed Heisenberg trace

**Native scope.** Retain ec90dc2f (actual sharp P, static k=2, all-traceless, K=P U₂P, S swap) and its fixed deep holonomy core R. The original signed trace cannot currently be replaced by all-date soft propagation. Here, however, we prove the following exact-to-small-error replacement of a **growing consecutive block** inside the actual signed trace. Let R_P=P R P on ran P, a positive contraction, and L=R_P K R_P. For any h on a fixed positive proportional N band and any integer ℓ≥1 with ℓ=o(N),

\[
 \boxed{\big|\operatorname{Tr}(S K^h)-\operatorname{Tr}(S L^\ell K^{h-\ell})\big|
   \le C\ell^{5/2} N^{1-c_*}(1+\log N)^C.}\tag{1}
\]

Here c_*>0 is from the actual scalar high moment ladder and true HS survival a16ca120. Thus one may replace a log-length block, or even ℓ≤N^{c_*/4}, at o(N) signed cost per clock. No Schur spectral cutoff, new spatial monitor, or change of path weights is made outside that inserted block. Since R_P differs from R by Oη_N (ec90dc2f) and K=P U₂P, L differs from the geometric soft core L_c=R U₂R by Oη_N; in particular its unstable/stable geometric estimates hold with the same Oη_N error. Crucially, replacement in the signed trace is done with L=R_P K R_P exactly, **not** by summing that raw op discrepancy over ℓ dates. This avoids an unjustified O(ℓ η_N N^{2−c_*}) trace error (the exponents c_* and 1−b_* need not have favorable ordering).

## Proof of signed short-block replacement

On ran P put C=I−R_P≥0. For x∈ran P,

    <Cx,x>=<(I−R)x,x>≤C Σ_i ||(M_i−I)x||².

This is the consecutive positive-contraction loss identity for R=g_1g_2²g_1 from ec90dc2f. Define scalar defect energies

    d_t=||C^{1/2}K^t||_F²,   d_t^*=||C^{1/2}(K*)^t||_F².

The actual squared log trajectory bound, forward and reverse, and the true HS survival (1) of a16ca120 imply

\[
  \sum_{t\in I}(d_t+d_t^*)\le C N^{2-c_*}(1+\log N)^C       \tag{2}
\]

on any central proportional interval of the relevant range of h, by taking a preceding positive proportional starting block. This is precisely (6) of that source with the positive defect C in place of its I−B; the bound follows directly from the same exact trajectory squared-log theorem. Both forward and reverse apply to physical true K powers. All histories on the rest of the clock are unchanged.

Choose a from a proportional-length interval centered between h/3 and h/2, and put b=h−ℓ−a. Since ℓ=o(N), the intervals a,…,a+ℓ+1 and b,…,b+ℓ+1 remain central. Averaging a over Θ(N) choices, each original defect date is counted at most ℓ+2 times in each sum, so some a satisfies

\[
 D:=\sum_{r=0}^{\ell+1}(d_{b+r}+d^*_{a+r})\le C(\ell+2)N^{1-c_*}(1+\log N)^C.\tag{3}
\]

We use this single placement for all telescoping terms. The exact algebra on ran P is K−L=C K+R_P K C. Since 0≤C≤I and K,R_P are contractions,

    ||(K−L)K^t||_F≤√d_{t+1}+√d_t,

and with reversed roles the same for K*−L*. Hence for any j≤ℓ,

    ||(L*)^j(K*)^a−(K*)^{a+j}||_F
         ≤Σ_{r<j}(√d^*_{a+r+1}+√d^*_{a+r})≤2√(jD).

It follows that each of the two left-side quadratic defect factors below has the uniform bounds

    ||C^{1/2}(L*)^j(K*)^a||_F≤√D+2√(jD),
    ||C^{1/2}K*R_P(L*)^j(K*)^a||_F≤2√D+2√(jD).

For the second, compare K*R_P(L*)^j(K*)^a to (K*)^{a+j+1} using the previous telescope and the extra ||(I−R_P)(K*)^{a+j}||_F≤√d^*_{a+j}. This is why a short mixed modified trajectory can be controlled without asserting it obeys exactly the original sharp projector evolution.

The exact finite trace expansion is

    Tr S K^h−Tr S K^a L^ℓ K^b
      =Σ_{j=0}^{ℓ−1} Tr(S K^a L^j (K−L) K^{b+ℓ−1−j}).

Insert C K+R_P K C. For the first term use Hilbert–Schmidt Cauchy–Schwarz on the two factors K^a L^j C^{1/2} and C^{1/2}K^{b+ℓ−j}; for the second on K^a L^j R_P K C^{1/2} and C^{1/2}K^{b+ℓ−1−j}. The unitary S costs nothing; the right squared factor ≤D and the left factors are the adjoints of the two controlled above. Thus each term has modulus ≤C(1+√j) D. Sum over j and apply (3): O(ℓ^{3/2} D)=O(ℓ^{5/2}N^{1-c_*}polylog). Cyclicity and S K=K S give Tr(S K^a L^ℓ K^b)=Tr(S L^ℓ K^{h−ℓ}), independent of the good placement, proving (1). For ℓ≤N^{c_*/4}, the power is 1−3c_*/8<1; bounded compact-weight canonical summation adds no additional loss after N^-2 normalization.

## Exact central geometric localization after the replacement, with explicit remaining error

Because ||L−L_c||=Oη_N, the soft recurrence gives ||A_u L−λ L A_u||+||A_s L−λ^-1 L A_s||≤Cη_N, with constants uniform in h. For any j≥1 the exact geometric telescope yields ||L^j A_u||+||A_s L^j||≤C(η_N+λ^-j). Take ℓ=2j with j≥C log N and let P_u(s)=1_{|A_u|≥s}, P_s(s)=1_{|A_s|≥s}. At the central cut of the inserted block, for any s>0,

    ||L^j P_u(s)||+||P_s(s)L^j||≤C η_N/s.

One may insert a true joint **small-log filter** between the two half-blocks by using smooth or sharp one-axis cutoffs: removing a term with either P_u or P_s costs at most C(η_N/s) ||K^a||_F ||K^b||_F≤C(η_N/s) N^{2-c_*}. A corner term ordered as L^j P_u(s) P_s(s) L^j gains the square C(η_N/s)^2 N^{2-c_*}. These statements use only one-sided input unstable and output stable bounds, not a fictional endpoint two-axis norm bound. The single-axis error at s≈sqrt(η_N) is still O(N^{2-c_*}sqrt(η_N)), which need not be o(N); nor does the exact chiral index boundary (ec90dc2f) give a rank bound on the central near-null sector. Thus the original signed trace genuinely admits a growing soft block, but neither a full all-date replacement nor a final parity cancellation follows yet.
