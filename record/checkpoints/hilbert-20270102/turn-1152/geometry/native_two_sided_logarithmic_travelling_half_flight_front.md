# The full once-counted cold flight front travels at one half, on BOTH sides of the critical clock

**Theorem.** For the original unheated primitive distinctly orbiting W6 pair sum \(\beta_m(X)\overline{\beta_m(Y)}\), let \(U(m,l)\) be its unweighted once-counted part with **any** genuine all-relative maximal nonzero mutual zero-carry flight of length at least \(l\), using one common radical convention throughout. The literal map, \(N=41^n\), the canonical band \(5N/4\le m\le7N/4\) and full original pin are unchanged. Fix \(C_0<\infty\). Throughout the TWO-SIDED window
\[
                 |n|=|2l-m|\le C_0\log(3N)
\]
define for each such signed integer \(n\), of either parity, one arbitrary physical calibration \(m_n\) in the band of the same parity, and \(p_N(n)=U(m_n,(m_n+n)/2)/m_n^2\). Then for every \(M\),
\[
             \frac{U(m,l)}{m^2}=p_N(2l-m)+O_{C_0,M}(N^{-M}).                   \tag{1}
\]
Uniformly every eligible \((m,l)\) and \((m+2,l+1)\), even when their thresholds are strictly BELOW half, have the same normalized true response to that precision. More generally (1) compares arbitrarily distant pair clocks at the same front coordinate. Values at different \(n\) are not declared equal. Unlike a law just at \(l=\lceil m/2\rceil\), below threshold two disjoint qualifying flags at ONE and the same offset can genuinely occur. We retain them in the signed one-offset register; they must not be subtracted as a two-offset interaction.

The intrinsic native signed endpoint functions \(a_{N,d}(r)\) are those in 45f85decb1aa37660399422e488d7684a57a1a2b1c0eafd71b1451ff920d7e07. For a common \(R=\lceil C_{C_0,M}\log(3N)\rceil\), independent of \(m,l,n\) within this window, one has
\[
 p_N(n)=-\sum_{d=1}^{R}\sum_{|r|,|s|\le R}
           (r+s-d-n+1)_+\,a_{N,d}(r)\overline{a_{N,d}(s)}
            +O_{C_0,M}(N^{-M}).                                                   \tag{2}
\]
In particular the discrete curvature ACROSS the physical threshold front obeys
\[
 p_N(n)-2p_N(n+1)+p_N(n+2)
       =-\sum_{d=1}^{R}\sum_{\substack{|r|,|s|\le R\\r+s=d+n}}
              a_{N,d}(r)\overline{a_{N,d}(s)}+O_{C_0,M}(N^{-M})                   \tag{3}
\]
when all three arguments are in the window. The intermediate normal derivative bridges the two physical clock parities; it is a reflected convolution, not an absolute square of an unrestricted sum. Earlier 494ebb8d and 45f85dec/800e38cd obtained the critical slice \(n=0,1\) (and the latter gives its underlying near-half **individual two-flag** Gram factors). They do not assert (1) for the *unmarked union* strictly below the half clock. The following three steps are required to reach that full observable.

## 1. Count occupied offsets before counting flags

At one fixed clock and threshold \(l\), let \(q_a\) be the indicator that relative offset \(a\in\mathbb Z/m\) has any qualifying maximal flag; its value is either zero or one even when two separate almost-halves occupy that offset. By the actual one-offset quantum cancellation 31188025 §§1(III),2,
\[
              \sum_{X,Y}\beta_m(X)\overline{\beta_m(Y)}\sum_a q_a=O_M(N^{-M})
\]
also with each stated rooted/all-reroot nonradical and same-geometric deletion. This is simply the bounded test of the single-offset full register with \(u=l\gg\log m\), uniform in \(a\) before summing its \(m\) placements. Keep \(l\ge.49m\) by choosing \(N\) large for the fixed \(C_0\).

On pairs with at most TWO qualifying flags the elementary identity
\[
  {\bf1}_{\cup_a\{q_a=1\}}
     =\sum_a q_a-
       \sum_{\{f,f'\}\ \mathrm{qualifying},\ a(f)\ne a(f')}1
\]
is exact, including the case of two flags at the same offset. On configurations with at least three, its error has polynomial absolute bound \(O(m^6)\). It is a bounded-after-division function of the full macroscopic record at the FIXED cutoff \(\lceil .48m\rceil\), since that record determines the whole \(l\)-register. Its support has total length at least \(3l\ge1.47m\). The earlier complete native macroscopic overbooking theorem d2cb7525 (native_all_scale_macroscopic_overbooking_by_joint_template_arrangements.md), with e.g. fixed excess .4, makes this polynomial times \(e^{-c m}\); its hypotheses count *flag durations*, whether the three have repeated lags or not. This use of signed overbooking is made on the actual mark, rather than reducing a signed estimate to an arbitrary subset. It follows that \(U(m,l)\) is minus the signed sum of actual two-flag products at distinct offsets, to arbitrary inverse-power accuracy. No extra multiplicity correction for two flags at one offset is allowed. No zero/full-circle flag has an entering edge.

## 2. Localize every two-offset correction with its full multiplicity

Set \(D=\lceil A_{C_0,M}\log(3N)\rceil\), large enough below. In a prescribed two-flag product let \(A,B\) be the TOTAL numbers of common source and target calendar edges respectively. A cyclic intersection of two proper arcs has at most two connected components. Thus if \(\max(A,B)\ge 2D\), their two labels appear together in the actual \(D\)-overbooking register. A prescribed geometric cutoff on these flags, or the sum of all the relevant unordered pairs of flags in the original calendar with such a cutoff, is a bounded (or polynomially bounded) function of the full macro-list and of the \(D\)-overbooking/self data, zero when the latter is empty. Apply 2292b08ab59223723feb1b3ba0caafdd76884fa3d55d0234a3f40119b65e2eb4 (1), at \(l\ge.49m\), with \(K=\lfloor m/(l-D)\rfloor=O(1)\). The excluded signed subtotal is \(O_M(N^{-M})\) even if an extra remote isolated macroscopic flag coexists and affects the cutoff. The distinct/nonzero-radical pruning on this original bounded observable costs \(\mathrm{poly}(m)e^{-c'D}+\mathrm{poly}(m)e^{-c_\tau m/\log(2N)}\). Increase \(D\)'s constant first to absorb every polynomial. For this particular pair sum one can alternatively count the offending labeled pairs directly from d224f2b7, since an offending pair already reports both labels; neither method bounds absolute mass of individually resolved root pairs.

Now \(A,B<2D\) implies each length \(u_j=m/2+O(D+C_0\log N+1)\). Indeed their sum is ≤\(m+A\), while each is ≥\(m/2-C_0\log N\). On the source circle replace each arc by its initial length \(\lfloor m/2\rfloor\) arc; the new total overlap is at most \(A+2(C_0\log N+1)\). Two such half-arcs with start difference \(k\) have overlap at least \(\mathrm{dist}(k,m/2)-1\), in ordinary cyclic distance. Thus each source and target start difference lies within \(O(D+C_0\log N+1)\) of the antipodal position. Their difference in turn is a unique signed slip of that order, nonzero at distinct offsets, and for large \(N\) far below \(m/2\). Naming the flags so the signed slip is \(d>0\) gives ONE orientation. Reroot the first flag to start at zero on both shores; the second then starts at \(k,k+d\). Necessarily all of
\[
                  d,\quad |r|=|u_1-k|,\quad |s|=|k+u_2-m+d|
\]
are bounded by one \(R=\lceil C_{C_0,M}\log(3N)\rceil\) uniformly in the whole stated window. Conversely in this box any qualifying schedule still has both lengths near half, and any newly included high-overlap pair among these polynomially many schedules is negligible by the same COMPLETE-label overbooking argument. We may therefore sum unrestricted two-flag products in this common box; no exact-root cutoff depending on the unobserved rotor is used.

## 3. Read the TWO-SIDED wedge without extending a critical-slice formula by fiat

For fixed \(d,r,s\) in the common box, the qualifying inequalities \(k+r\ge l,\ m-k+s-d\ge l\) allow exactly
\[
                       (r+s-d-(2l-m)+1)_+
\]
integer values of \(k\). All allowed \(k\) and \(k+d\) lie strictly between 0 and \(m\), within \(O(R+C_0\log N)\) of its midpoint. This remains true for negative \(2l-m\); the number of placements can then be positive even when \(r+s<d\). There are exactly \(m^2\) independent common root placements. Indeed rerooting a physical pair and both flag labels at the first endpoints is bijective, preserves its individual coefficients, and keeps any all-reroot/geometric exclusion; for a root-only nonzero-radical convention first remove that exceptional positive-weight set at polynomial cost as above, not by claiming that the root test is separately invariant. On these prescribed products the original two-flag Gram estimate 45f85dec (1) holds even for \(u_j=m/2-O(\log N)\); the original-root/proper-root corrections there have superpolynomial cost and number of possible schedules is polynomial. The true tilted pressure in that identity is exactly 0 by TRACE1249. This gives (2) at every \(m,l\) with the same right side, implies calibrator independence (1), and the elementary integer second difference of the wedge gives (3).

This theorem neither continues the profile outside the stated logarithmic layer nor demonstrates that the profile or its curvature is small at any specified negative coordinate. No positivity is asserted for the reflected derivatives, nor any inference about the remaining general cold no-flight sector or Sine₂.
