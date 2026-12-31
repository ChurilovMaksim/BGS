# Actual growing common flux escapes all slow structural characters after HS normalization

This companion extends the actual singular Gibbs no-current common-generator theorem (source SHA4103ab36e8ff9f729cfc6f952e47086d3a8141d20780f5eebb13bc9afadf73c1) from constant flux to general tests. Keep exactly its literal map, the same growing label l at |l|~N^alpha, alpha=.8 (or its stated open range), common Hermitians Y_i=(Z_i+Z_i^-)/2, M_N=(sum_i||Y_i||²_{2,N})^{1/2}, trace normalization, and slow polynomial Gram/divergence window R=N^eta. No new asymptotic regularity of h is assumed. The earlier theorem proved M_N>=cN^beta0, fixed beta0>0, while scalar flux means are O(1). We show there exist fixed positive sigma,beta' such that
\[
 \max_{|a|_\infty\le N^\sigma}\max_i
 \left|\operatorname{tr}_N\left({Y_i\over M_N}H_a\right)\right|
 \le C N^{-\beta'}.\tag{1}
\]
Also for any fixed smooth test p, with the original truncated quantization Q_N of that theorem, |tr_N(Y_i Q_N(p))/M_N|<=C_p N^{-beta'}. The same degree-window attenuation holds for Y_i centered by its scalar mean. This is a true UV character escape of the actual noncentral common generators; it does not assert an isotropic covariance or a full pair gap, nor a uniform estimate on arbitrary ill-conditioned linear combinations of deformed characters.

## 1. Generalized compact primitive

Use the exact notation and previous bounds (3)–(8) of the cited theorem: both coordinate projection typical sets I_n in each stable/unstable chart have support length <=C exp(-g n), complement mass <=C exp(-c_G n); cutoff zeta_n supported on comparable length and equal one on I_n has derivatives through any fixed order K bounded by C_K exp(K H n). The actual Fourier divergence and Gram estimates are, writing L_i(p)=tr_N(Y_i Q_N(p)),
\[
 |\sum_i L_i(\partial_i\phi)|\le C N^{-c_1/2}\|\phi\|_\infty,\qquad
 |L_i(p)|\le M_N\left(\|p\|_{L²(\mu)}+\|p-\Pi_Rp\|_\infty +N^{-c_2/2}\sum_{|b|\le R}|\hat p(b)|\right).\tag{2}
\]
In each fixed chart use a partition bump chi compactly supported there; for any smooth global test p replace chi in the earlier compact primitive by q=chi p. Complex tests are allowed by linearity (or applying real/imaginary separately). Define b_n(u)=int q(s,u) zeta_n(s) ds and phi_n(s,u)=int_{s_left}^s[q(t,u)zeta_n(t)-b_n(u)rho(t)]dt, where rho(s) is the same fixed compact unit integral density. This primitive is supported compactly in the chart since its total s integral vanishes, and its u support stays inside chi's compact u projection.

Write C_k(p)=max_{|j|<=k}||partial^j p||_infty in global smooth coordinates. Chart derivatives only change fixed constants. Directly from the support length and the bad Gibbs mass,
\[
 \|\phi_n\|_\infty\le C C_0(p)e^{-g n},\quad
 \|\partial_u\phi_n\|_\infty\le C C_1(p)e^{-g n},\quad
 \|q-\partial_s\phi_n\|_{L²(\mu)}\le C C_0(p)(e^{-c_G n/2}+e^{-g n}).\tag{3}
\]
In each case the integral correction b_n rho is pointwise small because its integrand is supported on the short typical union, while q(1-zeta_n) is supported on the exceptional marginal mass. For all three test functions phi_n, partial_u phi_n, q-partial_s phi_n, the derivatives through a fixed order K are bounded by C_K C_{K+1}(p)e^{C'_K n}; this follows by differentiating the primitive, with at most K+1 derivatives of the cutoff or q. Their sup norms are <=C C_1(p), using the integrand formula for partial_s phi_n. Hence Fourier truncation R and the first Gram inequality in (2) give for the two error tests the additional error bound
\[
 C C_{K+1}(p) R^{2-K}e^{C'_K n}+ C C_1(p)N^{-c_2/2+2\eta}.\tag{4}
\]
The Fourier integration-by-parts bound in (4) uses total number O(R²) and derivative order K>2; the second term just uses sup norms to bound each retained Fourier coefficient. The divergence error for phi_n in (2) is at most C C_0(p)N^{-c_1/2} (and could retain the extra short length).

The coordinate-transformed functionals L_s,L_u of the original proof obey (2) up to fixed constants. Thus exactly as in its (11),
\[
 \begin{split}
 |L_s(\chi p)| \le {}& C M_N\{C_1(p)(e^{-g n}+e^{-c_G n/2}+N^{-c_2/2+2\eta})\\
 &+ C_{K+1}(p)N^{-(K-2)\eta}e^{C'_K n}\}+ C C_0(p)N^{-c_1/2} .\end{split}\tag{5}
\]
Both coordinate directions admit the same inequality (using their respective Gibbs projection concentration); sum the finite chart partition and invert the fixed metric coordinate transforms to bound each L_i(p). The argument is linear in the vector functionals and therefore also applies to any linear combination of a bounded number of generators whose divergence defects and HS norms have the same bounds; it does not require the mean flux vector to be nonzero for the unnormalized inequality (5).

## 2. Uniform slow characters and normalization

Choose the original fixed eta small with c_2/2>2 eta; choose fixed K>2 and then n=floor(kappa log N) with kappa>0 so small that C'_K kappa<(K-2)eta/2. Define
\[
 b_0=\min\{g\kappa,c_G\kappa/2,c_2/2-2\eta,(K-2)\eta/2,c_1/2\}>0.
\]
After adjusting floors and fixed chart constants, (5) gives for every smooth p
\[
 |L_i(p)|\le C M_N C_{K+1}(p) N^{-b_0}+C C_0(p)N^{-c_1/2}.\tag{6}
\]
The earlier genuine Bott flux theorem gives M_N>=cN^beta0; in particular 1/M_N is bounded. Dividing (6) by M_N establishes the fixed smooth test assertion. For p=e(a dot x), C_{K+1}(p)<=C_K(1+|a|)^{K+1}. Choose fixed sigma>0 smaller than eta and b_0/[2(K+1)]. Then for all |a|_infty<=N^sigma, p is exactly retained in Q_N, so Q_N(p)=H_a. Equation (6) proves (1), with any sufficiently small beta'<=b_0/2. Uniform phase changes of H_a only multiply the character pairing by a unit scalar, so the modulus result is unchanged by the dual physical coordinate dictionary. For the centered Y_i^0 subtract tr_N Y_i I; the scalar means are bounded by the exact growing Bott formula, while M_N>=cN^beta0 and |tr_N H_a|<=1. Thus (1) holds with beta' decreased if needed, even with denominator (sum_i||Y_i^0||²_{2,N})^{1/2} which is asymptotic to M_N.

The result also bounds any slow-character linear combination with coefficient l1 norm <=N^{beta'/2}: its pairing with Y_i/M_N is O(N^{-beta'/2}) by triangle inequality. A claim about the full orthogonal projection onto their span would require a lower Gram eigenvalue estimate absent here (the true structural measure is singular); no such claim follows from coordinatewise attenuation. In particular removing a fixed coherent trace anchor may be asymptotically negligible in normalized generator HS norm, but subtracting it does not automatically control the Frobenius covariance over an ensemble of distinct l. The covariance ratio and actual high-rank four-endpoint gap remain open.
