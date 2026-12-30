# Paired microscopic complex-source bound and actual graph deletion (unnumbered working proof)

**Scope.** This note upgrades the actual finite-support signed and short-cycle/dense graph deletion to its **paired common-origin analytic observable** at interior positive ratio parameters. It does not evaluate the giant surviving graph sector, any individual two-hole separation profile at linear clock, or the boundary pair statistic. In particular it does not assert a global complex radial-circle bound or complex-source row-coefficient total variation.

Use the native unitary and graph identities of c88c2166…, 7ecdbb74…, 1b81e08a…, a83cd6f9…. Fix real b>a>0, A=exp(-(b+a)/N), C=exp(-(b-a)/N), and define A_+=A exp(u/N), C_+=C exp((u+v)/N) for complex scaled coordinates (u,v). For each fixed (u,v) set A_- and C_- equal to the respective conjugates. For a compression Q write F_Q^+(z)=det(I-C_+ zQ)/det(I-A_+ zQ), and likewise F_Q^-(z) with minus parameters. The paired analytic function is

\[
 \mathcal Z_N(u,v)=T(u,v)^{-N}\int_{|z|=1}F_U^+(z)\,\overline{F_U^-(z)}\,dz,
 \qquad T=C_+/A_+=C/A\,e^{v/N}.
\]

Conjugating the minus factors makes both source variables holomorphic (not conjugated) in the paired function. On real sources this is the normalized positive mean; the second variable is the usual ratio contrast, the first is simultaneous radial-clock scaling. On some fixed sufficiently small open polydisc |u|,|v|<rho about (0,0), all four radii remain strictly inside the disk at distance at least c/N and A'=|A_+|<C'=|C_+|, with scaled exponents in fixed compact sets.

## 1. Scalar paired contraction on the full polydisc

For every eigenvalue lambda=s exp(i theta) of zQ, 0<s<=1, define X_R=R s+(R s)^(-1) for R=A',C', phi_A=Im u/N, phi_C=Im(u+v)/N, and h_R=X_R-2 cos(theta) cos(phi_R). The two squared determinant factors obey the exact identity

\[
 |1-R e^{i\phi_R}\lambda|^2|1-R e^{-i\phi_R}\lambda|^2=(R s)^2[h_R^2-4\sin^2\theta\sin^2\phi_R].
\]

The difference X_A-X_C is minimized at s=1: it equals (C'-A')[(A'C's)^(-1)-s], strictly decreasing in s. Uniformly for large N in a small real-modulus neighborhood of the original sources it is at least d/N² for some fixed d>0, since N²(A'+A'^(-1)-C'-C'^(-1)) tends to the strictly positive difference of squared scaled exponents. Shrink rho so (phi_A²+phi_C²)<=d/(2N²) and 4phi_A²<=d/(4N²), using |1-cos x|<=x²/2. Then

\[
 h_A-h_C\ge d/(2N^2),\qquad
 \sin^2\theta\le h_A.
\]

For the latter, if cos(theta)>=0 then h_A>=2(1-cos theta)>=sin²theta; otherwise cos(phi_A)>=0 and h_A>=2. Thus the bracket for A minus the bracket for C is at least d(h_A+h_C)/(2N²)-4phi_A² h_A>=0. For s=0 all original factors are 1. Taking nonnegative square roots gives for every contraction Q

\[
 \boxed{|F_Q^+(z)\overline{F_Q^-(z)}|\le(C'/A')^{\dim Q}\le e^{2a+\Re v}.}\tag{P}
\]

This uses only the eigenvalues inside the closed unit disk, including nonnormal principal compressions. It applies also at |z|<=1. No bound of this size is asserted for either unpaired complex factor. The domain is a *microscopic source polydisc*, not a complete complex t-circle of an ordinary radial parameter t=e^(u/N).

## 2. Uniform rank deletion, with nonnormal compressions

Let Q be any contraction, |w|<1, G=(I-wQ)^(-1), and let P_I denote compression to a fixed coordinate subset I. Then G+G*−I=G*(I−|w|²Q*Q)G and also =G(I−|w|²QQ*)G*. Consequently both G*G and GG* are bounded above in Loewner order by 2 Re G/(1−|w|²). Define M=P_I G P_I restricted to I, H=Re M, so H>=I/2. Since dG/dw=G Q G,

\[
 \|H^{-1/2}M' H^{-1/2}\|\le 2/(1-|w|^2),\qquad
 \|H^{1/2}M^{-1}H^{1/2}\|\le1.
\]

For the first inequality apply the two Loewner bounds separately to the left operator H^(-1/2) P_I G and the right GP_I H^(-1/2); ||Q||<=1. The second follows because H^(-1/2)MH^(-1/2) has real part I, hence least singular value at least one (by Cauchy applied to its quadratic form). Cyclic trace therefore gives

\[
 |\partial_w\log\det M|=|\operatorname{Tr}(M^{-1}M')|\le 2|I|/(1-|w|^2).
\]

This is a logarithmic derivative, so no choice of a global logarithm is needed. Integrate along the line segment from A_+ z to C_+ z, which has length O(1/N) and stays at distance >=c/N from the unit circle, and likewise on the minus shore. Exact Jacobi gives

\[
 F_{Q_{\hat I}}^+(z)/F_Q^+(z)=\det G(C_+z)[I,I]/\det G(A_+z)[I,I],
\]

and the analogous ratio on the minus shore; no vanishing occurs. Both relative moduli are at most e^(D |I|), with uniform D. Combining with (P), for arbitrary, possibly different, subsets I,J,

\[
 \boxed{|F_{Q_{\hat I}}^+(z)\overline{F_{Q_{\hat J}}^-(z)}|\le e^{2a+\Re v+D(|I|+|J|)}.}\tag{R}
\]

This resolves the paired completion issue without any lower bound on the unpaired ratio, or commutation of compressed matrices.

## 3. Actual paired graph deletion at analytic interior sources

The complete resummed graph coefficients on either shore remain analytic in u,v after conjugating the minus shore. Their pointwise absolute majorants on the chosen polydisc are the ones in the original graph proof: |T−1|<=C/N, |T|<=exp(C/N), |A_+|<=exp(−c/N), and |1−T^m| |A_+|^m=|A_+^m−C_+^m|<=C m/N (by the finite geometric factor or a path between A_+,C_+). Thus the dense small-support cycle majorants are unchanged except for constants, and fixed critical graphs retain the raw bound C N^(−k) per k-tuple. The factor e^(Dk) from (R) is absorbed into the absolute activity majorants; dense logarithmic exclusion (k<=kappa log N/loglog N, kappa<1/2, m>=2k−1) still has o(1) total weighted activity. Both-shore inclusion-exclusion has uniform factorial tails for fixed critical cutoff K, even when supports on opposite shores intersect: each family is internally disjoint and the total tail bound can be taken from the product of the separate factorial majorants. The completing paired kernels on each fixed list of critical graphs have uniform modulus by (R). Consequently every finite row of the previous fixed-critical proof extends after the following explicit kernel modification.

Discard repeated labels **within** shores and also discard overlap between the distinct label sets across shores; the additional overlaps, for fixed total d labels, cost O(N^-1) by counting O(N^(d−1)) tuples with raw O(N^-d) and the bounded paired kernel (R). Then Jacobi expresses the completing pair as the original full paired product (bounded by (P)) times two determinant quotients in the four shifted resolvents of U. The finite-feature approximation of 7ecdbb74…/1b81e08a… applies to these jointly: each resolvent is at radius exp(−c'/N) with c' in a compact positive interval, and its origin is a fixed microscopic shift, so the exact diagonal fractional Herglotz bound and offdiagonal far-spectral HS-square estimate hold with uniform constants. Use the union of the four local spectral windows; the count truncation still follows from exact origin intensity, and eigenvector-coordinate truncation from their exact average squares. The inverse determinant denominators are stable since Re G>=I/2. The quotient products are bounded by e^(Dd) by the rank-deletion argument; clip the full approximate kernel to its fixed bound from (R) before tensor polynomial approximation. For any fixed tuple size and desired mean error do the finite-feature argument at each fixed complex source. The resulting bounded separated factors permit the identical degree-one UD_fU or native transpose-product B=U○U^T contractions on the plus shore, and their complex conjugates on the minus. Any term with at least one removed critical component is o(1) after the same ordered fixed cutoff/error/factorial-tail limits. This proves pointwise paired mean convergence for dense and fixed-critical deletion. The paired analytic functions are locally uniformly bounded by (R) and the absolute factorial majorants, so subsequence compactness and pointwise convergence to zero give local uniform convergence of their differences. All source derivatives of each fixed order now transfer by the usual interior Cauchy formula.

There is an even simpler direct extension for the altered log-trim representation. For H=floor(c log N) in the actual TRACE113 short corridor, remove on each shore all logarithmic cycles d<=H. The actual removed logarithms have uniform sup norm O(beta^H/N)=o(1), so the paired mean changes by o(1) by (P). For arbitrary completions their crude log norms are at most C H each, yielding e^(2a+Re v+D(|I|+|J|)+C H) as the bound (R) for the log-trimmed completions. All surviving graph coefficients in the altered representation have m>=H+1 on each connected support. The preceding dense activity bound weighted by e^(Dk), for k<=floor(H/(2+eta)), remains exp(−c' log²N). Paired compression inclusion-exclusion therefore costs o(1), uniformly in the source polydisc even with e^(C H). The actual normalized paired mean is thus approximated locally uniformly by this altered representation with only logarithmically giant support components on each shore; the approximation transfers every fixed source derivative by Cauchy. It is not a deletion of all small sparse components in the original untrimmed graph representation.

## 4. Limits of the analytic upgrade

The exact finite two-hole identity from the full positive ratio character expansion gives the corresponding joint two-clock transform also on this polydisc by analytic continuation; hence deleting the indicated graph sectors is legitimate even after fixed derivatives in scaled radial and contrast parameters. However, the surviving giant-support contribution is unevaluated. A holomorphic local bound gives no coefficient total variation from complex sources along the full radial circle, which is not contained in this polydisc. At zero contrast (a=0), the scalar paired buffer d vanishes, and interior Cauchy estimates here do not imply convergence of derivatives at that boundary, nor uniform integrability of the pair statistic. No individual linear-clock h-profile, signed J2, or full ratio limit has been obtained.
