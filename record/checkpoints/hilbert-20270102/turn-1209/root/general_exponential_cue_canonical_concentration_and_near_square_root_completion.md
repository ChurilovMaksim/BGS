# Exponential CUE concentration of the genuine canonical band and near-square-root missing-rank certification

For the project's actual nonnegative piecewise quadratic compact clock weight \(w\) on \([5/4,7/4]\), define
\(V_N(U)=N^{-2}\sum_m w(m/N)|\operatorname{Tr}U^m|^2\)
and \(v_N=\mathbb E_{\rm CUE}V_N\). We prove a fixed-deviation **exponential-in-\(N\)** reference bound:
\[
      \forall\epsilon>0,\quad
      \Pr_{\rm CUE}(|V_N-v_N|>\epsilon)\le C_\epsilon e^{-c_\epsilon N}.
\tag{1}
\]
It is true uniformly in dimension, not just a finite-moment estimate or a CLT. The same proof holds for any compact supported real \(w\) of bounded derivative variation (continuous and zero off support). Combining this with exact higher-rank matrix completion fibres gives simultaneous cold certification across **every** completion even for missing dimensions
\[
                        r_N^2\log(2N)=o(N).
\tag{2}
\]
This almost reaches the independent square-root barrier of the same-calibrated-block two-completion theorem; no claim of the original fixed BGS target or its changed observation law is made. Unlike the preceding high-moment/Sobolev growing-rank approach, the present mechanism first clips rare dense local bins using a true determinantal negative-association exponential budget. Clipping is only in the proof of the reference concentration; the certified \(V_N\) and actual observable are unmodified.

## 1. Uniform finite CUE unit-bin overcrowding and exponential square tails

Use unfolded length \(N\) and the true projection kernel
\[
 K_N(x,y)=\frac1N\sum_{j=0}^{N-1}e^{2\pi i j(x-y)/N}.
\]
On a unit interval, the feature \(N^{-1/2}(e^{2\pi i j x/N})_{j=0}^{N-1}\) and all \(k\)-th derivatives have Euclidean norm at most \((2\pi)^k\). Taylor polynomial approximation about its midpoint by the first \(k\) vector coefficients is a rank-\(k\) approximation of the corresponding Fourier observation operator, with Hilbert–Schmidt error at most \(e^\pi\pi^k/k!\). Thus the decreasing eigenvalues \(\lambda_j\) of the restricted kernel satisfy
\[
         \lambda_{k+1}\le e^{2\pi}\pi^{2k}/(k!)^2 ,
\]
uniformly even as \(N\) varies. Shorter bins are covered by an enclosing unit interval. The determinantal count is the sum of independent Bernoulli variables with these parameters, by its Fredholm probability generating function. For large integer \(q\), having at least \(q\) points requires at least \(\lfloor q/2\rfloor\) successes among indices beyond its first \(\lfloor q/2\rfloor\). Their total mean is at most \(\exp(-c q\log q)\); for independent Bernoulli variables the \(a\)-success event has probability at most the \(a\)-th elementary symmetric sum, bounded by the \(a\)-th power of the mean divided by \(a!\). Hence
\[
          \Pr(C_{\rm bin}\ge q)\le C\exp(-c q^2\log(2q)).
\tag{3}
\]
This is a finite uniform counterpart of the prior compact-band overcrowding estimates TRACE1885/jacobi_overcrowding_halo.md and bandlimited_dpp_count_profile.md, not an extrapolation from their limiting Sine law.

Partition the exact length-\(N\) circle into its \(N\) half-open unit bins and let \(n_i\) be their occupancies. For every fixed \(t>0\), (3) and tail summation give
\[
       \sup_{N,i}\mathbb E \exp(t n_i^2{\bf1}_{n_i>K})\longrightarrow1
                   \quad(K\to\infty).
\tag{4}
\]
Furthermore the disjoint bin occupancies of CUE are negatively associated for increasing tests on separate bins. One can use the projection determinantal negative association theorem of R. Lyons, *Determinantal probability measures*, Publ. Math. IHES 98 (2003), 167–212, in its finite discrete form: approximate the continuous rank-\(N\) Fourier projection by the discrete Fourier projection on equally spaced \(L\)-point grids, \(L\ge N\). For each fixed \(N\) their \(N\)-point Vandermonde probabilities converge by Riemann sums to the genuine CUE probabilities, and the bin endpoints have no atoms. Apply discrete negative association to the increasing bounded functions of counts in disjoint grid subsets (all counts bounded by the fixed \(N\)), then pass to continuous bins. Products of positive increasing functions on disjoint groups are increasing, so repeated negative association yields
\[
 \mathbb E\exp[t\textstyle\sum_i n_i^2{\bf1}_{n_i>K}]
       \le \prod_i \mathbb E\exp(t n_i^2{\bf1}_{n_i>K}).
\]
Choose \(K=K(\eta,t)\) so the logarithm in (4) is at most \(t\eta/2\). Chernoff gives the actual dense-bin budget
\[
              \Pr[N^{-1}\textstyle\sum_i n_i^2{\bf1}_{n_i>K}>\eta]
                        \le \exp(-t\eta N/2).
\tag{5}
\]
This controls the sum, not a simultaneous maximum-count bound.

## 2. Clip bins for the proof, and transfer back exactly

The finite kernel of the prescribed canonical statistic is
\[
 J_N(x)=N^{-1}\sum_{m\in\mathbb Z} w(m/N)e^{2\pi i m x/N},\qquad
 V_N=N^{-1}\sum_{i,j}J_N(x_i-x_j).
\]
For a real weight the oriented pair sum is real; one may equivalently use the real part of the kernel. Its modulus obeys
\[
                   |J_N(x)|\le C_w/(1+\operatorname{dist}_N(x,0)^2).
\tag{6}
\]
The trivial bound is \(O_w(1)\). Twice summing by parts in \(m\) gives the second bound because \(\sum_m|\Delta^2 w(m/N)|\le \operatorname{TV}(w')/N\), by the integral of the differences of its derivative and variation across the grid, and \(|1-e^{2\pi i x/N}|\ge c\,\operatorname{dist}_N(x,0)/N\). The actual tent-square satisfies all these assumptions, including the cusp at its center.

Define \(V_{N,K}\) by the same kernel and normalization but omit all labels on bins with \(n_i>K\). For a configuration with multiplicities let \(a_{i-j}=C/(1+\operatorname{dist}_N(i-j,0)^2)\) with a large enough absolute multiple to bound all pairs of positions in those bins by (6). Its row sums are uniformly bounded. Each removed pair has a high-count endpoint. For a high-low bin pair \(n_i>K,n_j\le K\) one has \(n_i n_j\le n_i^2\); for a high-high pair use \(n_i n_j\le(n_i^2+n_j^2)/2\). Summing those inequalities with the positive \(a\) gives the deterministic bound
\[
         |V_N-V_{N,K}|\le C_w' N^{-1}\sum_i n_i^2{\bf1}_{n_i>K}.
\tag{7}
\]
No positivity of the original signed spatial kernel is needed. The expectation of the right side tends uniformly to zero as \(K\to\infty\), by (3), and its fixed-deviation tail is exponential by (5).

The clipped functional on all configurations of \(N\) points has Lipschitz constant \(C_w K^2/N\) for replacing a single point (or proportional to total variation of the counting measure). One replacement changes occupancies in at most two bins. At a threshold crossing it can change at most \(2K+2\) retained labels in total, since a bin retained both before or after contains at most \(K+1\) relevant labels. Each removed or added retained label sees total absolute interaction at most \(C_w K\) with the other retained points, by the summable bin kernel. Therefore the stated uniform bound follows by a telescoping removal/addition (or separately summing all pairs whose endpoint changes); no good event is required for this Lipschitz estimate. The continuous rank-\(N\) determinantal bounded-difference concentration of Pemantle–Peres, *Concentration of Lipschitz functionals of determinantal and other strong Rayleigh measures*, Comb. Probab. Comput. 23 (2014), 140–160, Theorem 3.4/3.5 and Proposition 6.2 (https://arxiv.org/abs/1108.0687), then gives, for fixed \(\epsilon,K\),
\[
   \Pr(|V_{N,K}-\mathbb EV_{N,K}|>\epsilon/3)
                       \le C\exp(-c_{w,\epsilon,K}N).
\]
Indeed scale the functional to Lipschitz one; the deviation then grows linearly with \(N\). Equivalently first apply the finite homogeneous determinantal inequality to the discrete Fourier projection above and pass to CUE (discontinuities of clipping only at null bin endpoints). Take \(K\) large at the fixed \(\epsilon\), so the mean error in (7) is below \(\epsilon/3\), then use (5) with \(\eta=\epsilon/(3C_w')\). This proves (1).

## 3. Complete matrix completion certificate almost to the square-root barrier

Under reference Haar \(U\), observe the actual matrix of a compression with missing rank \(r=r_N\), in fixed coordinates or an independent Haar frame. By the exact full-matrix fibre theorem d21ac37d, all compatible closed spectra are those of \(h_W U\), \(h_W=\operatorname{diag}(W,I)\), \(W\in U(r)\). If the determinant is calibrated the compatible group is a subset, hence any upper envelope below remains valid. Form the nonnegative observable from this block
\[
 S_{N,r}(D)=\sup_{W\in U(r)}
      \{D_N(h_W U)+(V_N(h_W U)-v_N)^2\},
\tag{8}
\]
where \(D_N\) is the original common-origin Laplace distance of the cold omnibus theorem. It is independent of the selected unitary completion, since the entire spectral fibre is used. It bounds the true original defect for every deterministic source and every actual port, not merely a Haar reference.

For the local \(f_{\phi,N}\) of (6) in the cold omnibus theorem, replacing a point costs at most \(2\|\phi\|_1/N\), by integrating the nonnegative exponential difference against the one common origin. The same determinantal bounded-difference inequality therefore gives
\(\Pr_{\rm CUE}(|f_{\phi,N}-m_{\phi,N}|>\epsilon)\le C_{\phi,\epsilon}e^{-c_{\phi,\epsilon}N}\).
For the completion net, the deterministic trace-norm perturbation bound
\[
       |\sqrt{V_N(U_1)}-\sqrt{V_N(U_2)}|
                        \le C_w\sqrt N\,\|U_1-U_2\|_1
\]
holds for the actual **nonnegative** clock weight: \(|\operatorname{Tr}(U_1^m-U_2^m)|\le m\|U_1-U_2\|_1\) by telescoping, and apply Euclidean vector norm to the weighted trace row. The total relative eigenangle movement can be bounded by \(C\|U_1-U_2\|_1\) by factoring their relative unitary into shortest rank-one phases (monotone eigenangle motion with total movement at most each phase). Inserting the per-angle bound of the cold Laplace proof gives a uniform \(C_\phi\|U_1-U_2\|_1\) bound for its difference. These comparisons do not assume separated eigenvalues.

Cover \(U(r)\) in operator norm by a deterministic \(N^{-3}\) net of size \(\le(C r N^3)^{2r^2}\) (for example Euclidean covering in the ambient matrix coordinates; the net can be chosen inside the compact unitary group). Since \(\|h_W-h_{W'}\|_1\le r\|W-W'\|_{\rm op}\), replacing by a net point changes \(\sqrt V\) by \(o(1)\) uniformly for \(r\le N\), and changes each fixed Laplace test by \(o(1)\). At each net point the matrix \(h_W U\) has exactly Haar law, even conditionally on a fixed independent frame. By (1) and the local concentration inequality, (2) makes the union-bound error at every fixed deviation \(\epsilon\) at most \(C_{\phi,\epsilon}e^{-c_{\phi,\epsilon}N+o(N)}\). Thus almost surely under **any coupling across distinct dimensions** of these genuine reference Haar inputs, the sup over all completions of each fixed Laplace deviation tends to zero and the sup band deviation also tends to zero. A countable intersection and the deterministic summable tail of the weights defining \(D_N\) give \(S_{N,r}(D)\to0\) almost surely. Even its reference expectation tends to zero: for a fixed band deviation use the uniform bound \(V_N\le C_w N\) on the exponentially rare bad event; for \(D_N\) use the bound \(\sum u_j\le1\) and a finite-test truncation. No independence across \(N\) is assumed.

Hence with almost \(\sqrt N\) missing full matrix directions every reference completion has the actual cold joint target, up to convergence; any real native block observation for which (8) tends to zero gives the original cold target without determinant identification, phase choice, count-square UI, or a perturbation of the native dynamics. There is a separate exact same-calibrated-block square-root obstruction from the companion: at \(r\asymp\sqrt N\) a genuine CUE block can have completions with different limiting canonical variance even though both weak laws are Sine. The new positive bound nearly matches that scale (a logarithmic covering gap remains). It is not a classification of higher-rank eigenvalue-only individual fibres; the preceding eigenvalue **law** theorem has different information requirements. No native success premise for (8) is established.
