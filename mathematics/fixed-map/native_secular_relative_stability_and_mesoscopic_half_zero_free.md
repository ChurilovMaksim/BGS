# Native secular stability and a zero-free logarithmic collar for the half polynomial

**Claim:** BGS-TRACE-1144.

Read-only at the literal pin on N=41^n. Let D_U(z)=det(I-zU_N), c(U)=(c_0,...,c_N), and B_N the TRACE-765 conditioned rank-N corrected band with ||B_N-U_N||<= C/N² under its actual finite-dimensional identification (B_N need not be normal). These are size, relative-secular and zero-free results, not a balance bound at Heisenberg clocks.

## 1. Short prefix and a direct one-sided Jackson estimate
Take H=floor(c log N) with c small and fixed. TRACE-113 gives |Tr U_N^j|<= C a_0^j hence max_{1<=j<=2H}|q_j|<= C N^-δ, q_j=Tr U_N^j/N. Fejér of order H has peak >=cH on a width 1/H arc and sum ≤N(1+2Σ_{j<=H}|q_j|), giving the empirical normalized angular arc cap μ(I)<=C(|I|+1/H), including multiplicities.

Put ℓ(t)=log|1-e^{it}| (mean 0, Fourier coefficients −1/(2|j|) for j≠0), d(t)=dist(t,2πZ), J_H even positive Haar-mean-one Jackson kernel, the square of the H-Fejér kernel renormalized. Its degree ≤2H, envelope C H/(1+Hd(u))^4, and second centered moment O(H^-2) give
\[
 \ell(t)-(J_H*\ell)(t)\le C(1+H d(t))^{-2}. \tag{1}
\]
For d(t)<=2/H, ℓ(t)<=−log H+C, and (J_H*ℓ)(t)>=−log H−C uniformly: use ℓ(v)>=log d(v)−C and J_H<=CH to bound the subtracted average of log_+(1/(H d(v))) by CH times its O(1/H) integral. This includes t=0 in the extended-real sense. For d=d(t)>2/H and d(u)<=d/2 use evenness and |ℓ''|<=C/d² on the symmetric lifted segments; this costs C∫u²J_H(u)/d². On d(u)>d/2, ℓ(t)−ℓ(t-u)<=log_+(C d/d(t-u)). The portion d(t-u)>=d costs a fixed constant times tail O((Hd)^-3); on d(t-u)<d use J_H<=C/(H³d⁴) and ∫_{d(v)<d}log(Cd/d(v))dv=O(d) for the same bound.

Summing (1) at t=θ+θ_j, each shell of angular width 1/H has O(N/H) eigenangles and the weights are summable. J_H*ℓ has degree ≤2H and mean zero, so its sum over the actual phases is O(N^{1−δ}log H). Thus
\[
 \sup_{|z|\le1}\log|D_U(z)|\le C N/H. \tag{2}
\]
The boundary version proves the whole-disk version by maximum modulus for D_U, not for a logarithm through its zeros. Therefore ||c(U)||_2<=exp(C N/H) by boundary Parseval.

## 2. Two-sided control and inverse half polynomial at mesoscopic radius
For fixed A>=1 and r_A=e^{−A/H}, let ℓ_r(t)=log|1-r e^{it}| and L_r(θ)=Σ_j ℓ_r(θ+θ_j). At r=r_A, |ℓ_r''(t)|<=C/[(1-r)²+d(t)²], by two derivatives of log(1-r e^{it}). Bin in arcs of size 1-r, comparable to A/H at large N and >=c/H, each with O(N(1-r)) angles. The (1+j²)^−1 sum gives ||L_r''||_∞<=CN/(1-r)<=C NH/A, with C independent of fixed A for sufficiently large N. Even Jackson differs from L_r by at most half this times its O(H^-2) second moment. Its smoothed value has mean 0 and short Fourier coefficients with the same bound as above, additionally damped by r^j. Hence
\[
 \sup_\theta |\log|D_U(r_A e^{i\theta})||\le C N/(A H)+O(N^{1-\delta}\log H). \tag{3}
\]
This handles both signs of the real logarithm, but the arc-cap argument requires 1-r>=c/H.

Let h_N=(N−1)/2 and A_N(z)=Σ_{k<=h_N}c_k(U)z^k (polynomial, distinct from A). By (2) and Cauchy, |c_k(U)|<=exp(C_1N/H). On |z|=r_A,
\[
 |D_U-A_N|\le (1-r_A)^{-1}
       \exp\big(C_1 N/H - A(h_N+1)/H\big).
\]
Choose fixed A so large that A/2>C_1+C/A+1. Divide by the lower bound (3) for relative error O(e^{-c_A N/H}). D_U is zero-free in the open unit disk; Rouché gives that A_N is zero-free on |z|<=r_A, and maximum modulus applied to A_N/D_U−1 extends the same relative bound to the disk. In particular
\[
 \sup_{|z|\le r_A}|A_N(z)^{-1}|
     \le \exp\big(CN/(AH)+o(N/H)\big),\quad
 |[z^j]A_N^{-1}|\le\exp\big(CN/(AH)+Aj/H+o(N/H)\big).
\]
This is a logarithmic collar, not the physical radius e^{-a/N}: truncation r^{N/2} there supplies only a constant, and extracting a Heisenberg coefficient on r_A costs exp(A m/H), overwhelming tail gain when m>N/2. For N=2h_N+1 the exact split is D_U=A_N+χ z^{h_N+1} A_N^rev, χ=c_N(U), A_N^rev(z)=z^{h_N}overline{A_N(1/bar z)}. Thus m<4(h_N+1) needs at most three reflected terms in the Taylor logarithm, but their inverse-half-polynomial Gram is not evaluated here.

## 3. Relative secular stability of the corrected band at fixed microscopic radius
Put r=e^{-a/N} with fixed a>0. For |z|<=r, normality and the actual arc cap give
\[
 \|(I-zU_N)^{-1}\|_1 \le C N\{N/(aH)+\log(2H)\}. \tag{4}
\]
For |z|>=1/2 bound each eigenvalue inverse by C/(1-r+d(θ+θ_j)). The nearest arc of width 1/H has mass O(1/H), use (1-r)^−1 there; exterior dyadic shells of scale t=2^j/H have mass O(t) and integrand O(1/t), so each costs O(1) with O(log H) shells. For |z|<=1/2 use the trivial bound.

Set K=z(I-zU_N)^−1(B_N-U_N), ε=||B_N-U_N||<=CN^-2. We have ||K||<=ε/(1-r)=O_a(N^-1). The principal power-series trace log is valid and |Tr log(I-K)|<=2||K||_1<=2ε||(I-zU_N)^−1||_1. Factor I-zB_N=(I-zU_N)(I-K). Thus, with D_B(z)=det(I-zB_N),
\[
 \sup_{|z|\le e^{-a/N}}\left|\frac{D_B(z)}{D_U(z)}-1\right|
       \le C_a/H. \tag{5}
\]
RHS can be O(1/(aH)+log H/N) if a=a_N<=1 and a_NH→∞. At fixed a, Parseval and e^{-a}<=r^k<=1 on 0<=k<=N give ||c(B)−c(U)||₂≤(C_a/H)||c(U)||₂. Define v^#=(overline{v_N},...,overline{v_0}); exact c(U)=χ c(U)^#, |χ|=1, imply
\[
 \|c(B)-χ c(B)^#\|_{\ell^2}
       \le (C_a/H)\|c(B)\|_{\ell^2},\qquad χ=c_N(U).
\]
The primitive-only corrected orbit determinant is a nonvanishing analytic factor times D_B by signed repeat/stability removal. It is the zero-free-normalized polynomial D_B, not that analytic product before normalizing, to which (5) and the coefficient bound apply. Relative ℓ² with an unknown secular norm does not bound an inverse Gram or the full balanced form factor.

## Provenance and scope
[the prior secular parity surrogate](physical_secular_parity_surrogate_20261202.md) §§2–3 already derives the native O(N/log N) discrepancy, a magnitude anti-concentration bound, and two-sided |log D| estimate on e^{-1/H} by a smooth high-frequency cutoff. Its Cauchy estimate on the full polynomial also implies the order in (2). Formula (1) is a direct one-sided boundary argument, not a claim that the order was missing. The Rouché half-polynomial conclusion is an explicit mesoscopic corollary (it can also use those earlier interior bounds), distinct from the parity surrogate. Searches found no stated relative conditioned-band determinant comparison (5) or its ℓ² near-reciprocity; TRACE-765 Poisson comparison and the corrected zero matching have different observables. The old exact determinant from implicit W6 coefficients has the exact physical polynomial times its own zero-free factor and is not the corrected B_N. The secular-route attempt and TRACE-1048 already identify the need for the balanced hook/coherent Gram; these estimates do not supply it. No historical priority claim.
