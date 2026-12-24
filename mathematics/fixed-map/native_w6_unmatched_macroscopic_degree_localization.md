# Exact localization of the actual unmatched ratio error to macroscopic coefficient wedges

**Stable claim:** BGS-TRACE-1212

**Independently audited scoped theorem.** Literal physical determinant and exact W6 matched germ from independently audited native_exact_w6_primitive_matched_determinant_ratio.md. Use the now audited triangular self-inverse representation and exact monomial form-factor response (D) of native_w6_projected_matched_full_canonical_plateau.md §6, independently derived in the triangular Abel work. For the full actual minus represented matched clock coefficient, all *renormalized* unmatched ratio-error shells of clock degree p<=min(m−N, floor((N−1)/2)) cancel **identically** for m>N. In particular the canonical high window m/N∈[5/4,7/4] receives no contribution from any p<=floor(N/4). Moreover all remaining shells admit an exact two-wedge + seam formula below, including coefficients straddling the numerator cutoff. No smallness or asymptotic cancellation of native unmatched coefficients assumed; no total BGS inference.

## 1. Actual formal ratio error and exact shell cancellations

Write D_U(z)=Σ c_j z^j, and at fixed numerator ratio positive formal parameter u,
 D_U(uT)/D_U(u)=Σ_(p>=0) u^p F_p(T).
Since numerator degree≤N and inverse denominator has nonnegative degrees, F_p polynomial deg≤min(p,N), F_0=1. Exact F_p(1)=0 for p>0. Negative ratio coefficients conjugate with T' independent. The exact center average selects equal total degrees p, hence
 Z_actual(x,T,T')=Σ_(p>=0) x^p F_p(T) overline(F_p)(T'),    x=AB,T=C/A,T'=D/B.
Bar conjugates coefficients only. Support r,s<=p in every monomial x^p T^r T'^s; Z_actual(x,1,T')=Z_actual(x,T,1)=1. All identities are formal power series in x with polynomial coefficients in T,T', or analytic germs. The independently verified primitive marker selection Z_match has the same support and exact one-source identities by its factor construction, no physical independent phase averaging.

The rational reference R=(1−xT)(1−xT')/[(1−x)(1−xTT')] has constant x^0=1, same support (see exact expansion) and one-source identities. Its formal inverse exists and same support: expand 1/(1+(R−1)) in nonnegative x-degree, since R−1 divisible by x; the semigroup {p>=max(r,s)} closed under multiplication. Define the **renormalized unmatched ratio error**
                 E=(Z_actual−Z_match)/R=Σ e_(p,r,s) x^p T^r T'^s .
Then e=0 at p=0 and unless r,s>=0 with r,s<=p. Also E(x,1,T')=E(x,T,1)=0, hence for each p and each r/s
                 Σ_s e_(p,r,s)=0,   Σ_r e_(p,r,s)=0.        (1)
In particular Σ e_(p,r,s)=0 and Σ(r+s)e_(p,r,s)=0 in each p-shell. These are exact formal identities for the full actual-minus-matched error divided by R; not assumptions about phase cancellations or approximate Gaussianity.

## 2. Exact represented unmatched clock linear functional

The triangular direct/reflect-both representation H_N is exact on the full center-averaged ratio: direct numerator r+s<=N, reflected from preimage r+s<N via x^p T^r T'^s→x^(p+N−r−s) T^(N−s) T'^(N−r). This follows from c_j=c_N bar c_(N−j), |c_N|=1, both reflection phases cancel, denominator unchanged (prior proof §1). Applying H_N to Z_actual yields the exact physical center average, and to Z_match yields the selected represented matched part. Therefore H_N(Z_actual−Z_match)=H_N(RE) precisely its represented unmatched remainder. The R convolution explicitly retained here is important: raw ratio terms of low p by themselves cannot reach high clock without convolution, whereas cancellation below holds AFTER multiplication by R.

Let K_un(m)=[x^m](T∂_T T'∂_(T') H_N(RE)) at T=T'=1. For m>=1, exact coefficient response (D) audited prior result says monomial x^p T^r T'^s R contributes, with L=r+s,D_0=N−L,
        rs 1_(m=p)+min((m−p)_+,D_0)       if D_0>=1,
        rs 1_(m>=p)                       if D_0=0,
        0                                if D_0<0.        (2)
Every term with p>m vanishes; finite coefficient extraction legitimate regardless convergence at |x|=1. Thus exact K_un(m)=sum_(p=1)^m sum_(r,s<=p) e_(p,r,s) times (2). In particular physical |Tr U^m|² = K_match(m)+K_un(m) exactly. All trace phases of actual U retained; E may be large.

## 3. Two-wedge and seam identity, and unconditional low-shell cancellation

Fix p<=m, put a=m−p>=0. The min term in (2) can be written for ALL L>=0 as
  min(a,(N−L)_+) = (N−L)+(L−N)_+ −(N−L−a)_+.
This includes L>=N (min zero). The linear term N−L vanishes after summing against the p-shell by (1). The remaining seam and isolated m=p terms are as in (2). We get exact identity for every m>=1:
 K_un(m) = Σ_(p=1)^m Σ_(r,s<=p) e_(p,r,s) [
       (r+s−N)_+ − (N+p−r−s−m)_+
       + rs (1_(r+s=N) + 1_(p=m, r+s<N))
                                                   ].      (3)
When p=m the first two terms together equal L−N, again sum zero (since min zero), and the delta pieces combine rs·1_(L<=N), consistent. Thus no double-counting at seam N or p=m. For p<m, surviving expression has support only upper numerator wedge L>N, seam L=N, or lower wedge p−L>m−N. The original unshifted min coefficients for middle region have been canceled by exact shell row/column sums; (3) is an additive reformulation, not claiming each original individual term vanishes.

If 1<=p<=n=floor((N−1)/2) and m>N, then L<=2p<=N−1 and p<m. Upper wedge, seam, isolated delta vanish identically. Consequently the p-shell contribution is exactly
          −Σ_(r,s<=p) e_(p,r,s)(p−r−s−(m−N))_+ .         (4)
For p<=m−N this is zero termwise. More generally even for p in this range with p>m−N, only denominator-dominant wedge L<p−(m−N) can contribute. For odd N=41^n, n=(N−1)/2 exactly. Canonical m with nonzero w satisfies 5N/4<m<7N/4 (endpoints zero). Therefore EVERY p<=floor(N/4) shell of E contributes zero to EVERY canonical clock coefficient, despite arbitrary-size unmatched coefficients. Remaining p<=n require p−L>m−N>N/4; p>n may contribute through lower wedge, upper wedge L>N, seam L=N and p=m delta. There is no universal assertion that these macroscopic coefficients are negligible.

Normalize and sum with canonical w to obtain exact additive decomposition V_N=8/3+O(N^−1)+N^−2 Σ_m w(m/N) RHS(3), using independently established selected matched K_match=min(m,N)+O(1). The low p<=floor(N/4) part of this renormalized unmatched sum is exactly zero. This is a genuine exact coefficient-localization of the actual missing signed contribution, not a claim that all raw unmatched orbit pairs of period below N/4 are individually small; their renormalization by R and exact one-source sums are essential.
