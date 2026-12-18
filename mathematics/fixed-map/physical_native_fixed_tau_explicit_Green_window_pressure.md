# Radius-three fixed Green-window class: explicit near-full exponent on every clock

This is a fixed explicit integer-coded application of the [near-full weighted register theorem](physical_native_fixed_tau_near_full_weighted_pressure_register.md). Its finite arithmetic check uses no physical matrix. Unlike the general weighted construction, this explicit lower pressure bound holds at every sufficiently large clock, both parities.

Use digit alphabet \(d\in\{-1,0,\ldots,5\}\) and centered \(u=d-2\). Put \(r=3-2\sqrt2\), \(c_0=(4\sqrt2)^{-1}\). A bounded true trajectory has
\[
 q_i-\tfrac12=c_0\sum_{j\in\mathbb Z} r^{|j|}u_{i+j}+O(10^{-54})
\]
by the positive Green inverse and the tiny uniformly bounded actual phase-derivative correction. Select an exact finite cylinder subshift: each radius-K window, \(K=2\) or 3, satisfies
\[
 \left|\sum_{j=-K}^{K} W_{|j|}u_{i+j}\right|\le T_K,\quad
 W=(10^{10},\,1715728753,\,294372515,\,50506339),\quad
 T_2=27900000000,\quad T_3=28200000000 .
\]
Here \(|W_s/10^{10}-r^s|<10^{-10}\) for \(0\le s\le3\), by squaring rational enclosure of \(\sqrt2\). The possible absolute Green tail before \(c_0\) is \(6r^{K+1}/(1-r)\), less than .03659 for K2 or .00628 for K3. With \(2\sqrt2>2.82842\), the total centered sum in either case stays \(<2\sqrt2-.0018\) despite rounding and the actual tiny phase perturbation. Consequently all reconstructed q stay at least .0003 from the seam. This is a hard seven-digit cylinder condition independent of action. Unique mod-four image and exact original winding deck reduction, large plateau, proper compact trap, local sampling and original-torus FUP all apply as in the general audited register proof.

For the finite count let A be the sliding \(2K\)-digit window adjacency; restrict to the directed component of the seed with all digits d=2. The standalone exact arithmetic replay [finite replay guide](../../evidence/research/native_near_full_register/README.md) validates a positive integer vector \(v\) and compares \(Av\) **entrywise with integers**:
- K2: 1611 states, return distance at most 6, \(10000Av\ge57400v\).
- K3: 57757 states, return distance at most 9, \(10000Av\ge58130v\).

Vector construction may be rounded; the certificate is its final integer comparison, with every product checked below \(2^{53}\). Thus at least \(c\,(5.813)^n\) valid K3 prefixes of length \(n\) start at the seed in the core. Append a deterministic return path of at most 9 dates, pad with digit 2 to length 9, then append \(a,b\in\{1,2,3\}\) and \(2K\) more twos. The latter windows are always accepted because centered digits are all in \([-1,1]\). The two chosen middle digits reset any incoming \(j\) to zero (\(j\mapsto-j+d\), so after them \(j\mapsto j-a+b\)), and the even number of final twos preserves it, fixing the register closure. The last \(2K\) twos restore the seed state. Starting with \(j=0\), for every sufficiently large \(m=n+9+2+2K\) this produces distinct closed rooted words, and the exact bounded reconstruction identifies distinct physical periodic roots. No parity restriction remains.

Therefore the K3 signed-deletable geometric class has absolute exponent at least \(\log(5.813)-\tfrac12\log\lambda-\text{tiny}>.87872\), versus the unconstrained absolute pressure \(<.8814\): explicitly more than 99.6% of the exponent at each canonical-band clock. The K2 variant gives \(>.86608\), with fewer internal states. These percentages are not proportions of absolute mass. The signed exponential conclusion uses the already checked folded-register proof (this note's independent small arithmetic audit/replay only certifies the raw entropy floor and seam margin, not a new standalone FUP).
