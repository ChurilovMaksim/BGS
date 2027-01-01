# Reciprocal center-side UNI and exact scalar sparse-Fourier projection leakage

Literal scalar quantum all-time A_(2h,N) of relay §79, h~N, tau=10^-80; exact affine center/anti decomposition and UNI in SHA1491964264a2e40c13efc42487623cb3298ed9ff7b5c5d0e1356319a44f4425c, exact balanced complex periodic representative SHA0f0c830ff759bd1798ca4a873265ad9d92bbe20506f13c76f37e414720be70c8, localized weighted block method of micro SHA8dba6362814ffe6b82365721462cd55b82aa3ba81d9c3525b1a0347d18c0d2fc and root's weighted rectangle lemma.

This switches the roles of the actual center and anti-periodic drive. It yields an actual OPERATOR inequality for the center-constant projection (equivalently the sparse Fourier subgroup). The remaining gap is to propagate this leakage to a bound on the actual coherent projection of A, whose complement can replenish the sparse modes. No identification of scalar root translations with physical twist holonomies is made.

## 1. Reciprocal UNI: the center detects anti-drive differences modulo reflection

For an affine plus center z and compatible affine anti-drives w,w', define the real phase difference

```
phi_N^rec(z;w,w')=
 psi_N(z+w')+psi_N(z-w')-psi_N(z+w)-psi_N(z-w).
```

This function is exactly invariant under w'->-w' and w->-w separately at a fixed z (compatible fibers handled below). We take the temporal stable/unstable rectangle in the CENTER z:

```
U_N^rec(z;w,w';a,b)=sum_{t∈Z} D_{S^t a}D_{S^t b}
               phi_N^rec(S^t z;S^t w,S^t w').
```

Absolute uniform convergence is the same contracting-leaf Holder argument as the original anti-drive UNI. The exact Fourier coefficient in z is now

```
hat U^rec_N(k) = 2 C_{k,N} (e(k a)-1)(e(k b)-1)
                         [cos(2pi k·w')-cos(2pi k·w)],         (1)
```

with the true quantum orbit coefficient C_{k,N}=sum_t psi_hat_N(R^t k). This is immediate by Fourier expansion and the paired ± drive arguments; time boost cancels the Fourier phase at the unchanged Fourier index k.

Use the three anchors k=Z ell, ell=e1,e2,e1+e2, Z=diag(-1,1). First two orbit coefficients have single literal leading modes of nonzero modulus .050249...,.005. The e1+e2 orbit has exactly the two supported modes (1,1),(1,-1): R^-1(1,1)=(1,-1), next backward and forward second coordinates ±7 and grow. The sum of the leading coefficients is -(e^{i alpha0}+e^{-i alpha0})/400=.003 (cos alpha0=-3/5). Consequently actual |C_k|>=c tau on all three by the same uniform quantum Wiener bound (10^6 tau/N+10^10 tau²) and fixed literal tau.

The three real cosine features cos(2pi q), cos(2pi p), cos(2pi(q+p)) distinguish every torus point modulo simultaneous inversion. More quantitatively put

```
d_pm(w,w')=min(dist(w,w'), dist(w,-w')).
```

Their maximum feature difference E obeys E>=c d_pm². To see the sharper quantitative quotient bound, write q,p in radian angles and a=(sin q,sin p), a'=(sin q',sin p'). The two coordinate cosine differences give diagonal outer-product errors |sin² q−sin² q'|,|sin² p−sin² p'|<=2E; the mixed cosine and identity sin q sin p=cos q cos p−cos(q+p) give off-diagonal error <=3E. Hence ||aa^T−a'a'^T||_F<=C E. Align the sign of a' so a·a'>=0 (if either zero the following bound is immediate). If r=|a|,s=|a'|, cos θ=(a·a')/(rs)∈[0,1], then
```
||a−a'||²=(r−s)²+2rs(1−cos θ),
||aa^T−a'a'^T||_F²=(r²−s²)²+2r²s²(1−cos² θ).
```
Since (r−s)²<=|r²−s²| and 1−cos θ<=sqrt(1−cos² θ), the first square is at most (1+sqrt2) times the second norm. Thus min_±||a±a'||<=C sqrt E. Combining the actual cosine-coordinate errors <=E with the common signed sine errors gives chordal distances of both unit circle points to one common sign <=C sqrt E, hence d_pm<=C' sqrt E. Conjugation by Z preserves this quotient metric (up to the fixed equivalent torus norm).

Fix small stable a and unstable b whose rectangle multipliers in (1) are nonzero on the three anchors. Then

```
||U_N^rec(·;w,w';a,b)||_(L²_z) >= c tau d_pm(w,w')^2.        (2)
```

Unlike a mere qualitative asymmetric symbol assertion, (2) retains the unavoidable mirror w'=-w exactly, and gives a polynomial separation bound down to small distances. This quadratic quotient lower bound retains the inversion-fixed degeneracy and is explicitly proved by the real rank-one outer product identity.

As in the micro scaled-rectangle lemma, both shifts may be scaled by epsilon=(c0/(N tau))^(1/s), s=1.99. The balanced orbit coefficient bound controls the full rectangle sup by C tau epsilon^s, so N sup |U|<=1/4. The three Fourier anchors retain factors proportional to epsilon², hence

```
E_z |exp(iN U_N^rec(z;w,w';epsilon a,epsilon b))−1|²
  >= c d_pm(w,w')^4 (N tau)^−gamma, gamma=2(2/s−1)<.011.     (3)
```

The exact Holder/quadrature argument for the original UNI applies verbatim; only the anchor lower power changed.

## 2. Legitimate center shifts and allowed affine fibers

Use the periodic homogeneous lattice G_h^+=ker(S^h-I) instead of the anti-root lattice when translating z. The appropriate localized homoclinic approximation is (S^h-I)^−1 d for an integer polynomial-height d. Its stable component approaches -P_s d; the alternate lift +d has unstable component P_u d up to O(lambda^-h). Thus the identical quadratic irrational bounded-denominator approximation and two-sided localized torus tails O(min(1,Q lambda^-dist_h(t,0))) hold after choosing target projection signs appropriately. All grid and small rectangle translations are genuine members of G_h^+, preserving the affine center coset.

At the affine seam, z_t advances after h to z_t+eta_t while w_t,w'_t advance to -w_t-eta_t and -w'_t-eta_t, with 2eta_t=0 in the torus. Thus the two arguments of each sum interchange mod lattice, and homogeneous center shifts repeat. All exact h-period phase identities, bare quadratic-character rectangle cancellation and localized block factorization remain valid, now in center instead of anti variable. The compatible affine coset has the same balanced grid geometry and uniform root counting as the homogeneous one.

Therefore the same weighted rectangle method applies to the actual complex **ratio**

```
R_u(z,w)=A_(2h,N)(z+w+u)/A_(2h,N)(z+w),   u∈G_h^-,
Rtilde_u=R_u/|R_u|.
```

Writing w'=w+u, its phase is the h-time reciprocal paired phase plus a bare center character. The bare scalar factor under center translation has exact mixed rectangle one. For the ratio modulus, N Im psi has uniformly tiny Holder norm by the eta derivative tree bound; changing z by any localized center shift changes the four-argument ratio log amplitude by O(tau logN), irrespective of how large the original ratio is. Thus relative local amplitude comparability holds even for global u. No flat-Haar replacement of amplitude is used in the weighted contraction.

If at least c h dates have d_pm(S^t w,S^t(w+u))>=N^-rho, with rho<.245, select separated centers as in the direct UNI application. With power4 replacing 2 in the local mismatch, set Γ=4rho+.02<1, β=(1−Γ)/2 and choose spacing L=N^β. The fixed polynomial approximations in each local gap are absorbed before multiplication; the uniform factorization error is exp(-c L). Both the phase-only (weights one) and actual ratio-weighted cases therefore satisfy

```
|E_z Rtilde_u(z,w)| <= C exp(-c N^β),
|E_z R_u(z,w)| <= C exp(-c N^β) E_z |R_u(z,w)|.             (4)
```

All averages over the actual affine plus fiber. This is not a bound forcing the absolute ratio sum to be small when u is global; its log amplitude can vary over order h dates, so the positive normalization matters.

## 3. Projection operator interpretation: exact leakage (phase normalization and weighted ratio)

On the finite root group of length 2h use the standard Euclidean Hilbert space (any common normalization is immaterial). Let P be orthogonal projection onto functions constant on center translates G_h^+. In full Fourier b-space this is exactly the projection onto the annihilator of G_h^+, the sparse anti-twist node subgroup appearing in Half. Projection in any affine decomposition is averaging over z at fixed w, with common fourfold overcount canceled. For diagonal multiplication by Rtilde_u, a unitary, its P compression is

```
(P M_Rtilde_u P f)(w) = [E_z Rtilde_u(z,w)] (P f)(w).
```

Let u be uniformly distributed on the true homogeneous anti-root group. For every fixed affine w, w'=w+u is uniform on the compatible affine anti-root coset. At each t the same holds after S^t (possibly permuting affine cosets). For any threshold r=N^-rho with rho>0 fixed, the proportion of u with d_pm(S^t w,S^t w')<r is at most C r²+O(exp(-c h)) by balanced anti-lattice cell diameter bound and the area of two r-balls. This is uniform in t,w. Average over h dates and Markov bound: the proportion of u with fewer than h/2 mirror-separated dates is <=C N^-2rho. For all other u use (4). Thus, uniformly in w,

```
E_u |E_z Rtilde_u(z,w)|² <= C N^-2rho+C exp(-c N^β).
```

Consequently we have the exact physical-scalar projection statement

```
E_u ||P M_Rtilde_u P f||²
    <= [C N^-2rho+C exp(-c N^β)] ||Pf||²,   0<rho<.245.       (5)
```

In particular the averaged unitary **phase** multipliers send asymptotically all of the energy of any center-constant vector out of that subspace.

### 3.1 Exact averaged rotated-frame norm

There is a stronger useful finite frame identity. Put Q_w=E_{u∈G^-}|v_{u,w}><v_{u,w}| on the center-coordinate Hilbert space with uniform center inner product, v_{u,w}(z)=conj(Rtilde_u(z,w)). These are unit vectors, each corresponding to the rank-one rotated projection M_Rtilde_u^* P M_Rtilde_u at fixed w. Their pair inner product magnitude is exactly the reciprocal phase-ratio average between w+u and w+u' (common base phase cancels). For each fixed u, the preceding uniform mirror-density estimate and (4) bound the normalized row integral over u' of this Gram kernel's absolute value by C N^-2rho+C exp(-c N^beta). The operator Q_w has the same nonzero spectrum as the Gram on anti-label space with **probability normalization**: let analysis/synthesis maps use E_u, not unnormalized sum. Schur's test on this normalized kernel therefore gives

    || E_u M_Rtilde_u^* P M_Rtilde_u || <= C N^-2rho+C exp(-c N^beta).       (5b)

This is a genuine averaged frame-norm estimate on the whole scalar root Hilbert, not just leakage restricted to P. The normalization is what avoids an exponential label-count factor; however its polynomial bound remains enormously larger than the needed entropy-scale N/|G_h^+|. For the flat phase vector F=A/|A|, exact anti translation gives ||P M_Rtilde_u F||=||P F||, so (5b) bounds its sparse Fourier projection as a fraction of full norm by the displayed polynomial. This does not transfer directly to actual A's global nonflat amplitude, and cannot by itself reach the Heisenberg scale. This is an operator norm inequality uniform over arbitrary f, not just pointwise Fourier coefficients of phases. It uses global anti shifts u; their moduli cannot be uniformly ignored in the actual R_u.

For the actual weighted ratios there is also a localized **relative** leakage. At one fixed time j let u range over the polynomial-height homogeneous anti shifts approximating a regular full torus grid as in the previous local lemma. Uniformly w, a definite fraction of grid labels gives fixed-size mirror separation of w_j and w'_j. (The fine grid and exponentially dense affine lattice cannot all lie in two fixed small balls.) For such choices, the one-block weighted reciprocal contraction applied in center z yields

```
|E_z R_u(z,w)|² <= (1−g_N) E_z |R_u(z,w)|²,
g_N>=c N^(-(gamma+C tau_loss)). 
```

Use Cauchy--Schwarz to replace squared mean modulus by the mean square; with tau_loss a fixed tiny positive exponent from polynomial-height ratios. This is the actual energy loss for projection of the ratio vector, with no phase-only replacement. For localized u, the ratio modulus lies in [N^-delta_a,N^delta_a] uniformly by the exact localized log-amplitude estimate. Hence the good grid labels retain at least c N^-4delta_a of the total mean-square weight. Averaging this inequality gives

```
E_u ||P M_R_u P f||²
    <= (1−c N^-(gamma+C'tau_loss)) E_u ||M_R_u P f||².        (6)
```

Again the assertion is an arbitrary-vector relative operator leakage on the actual scalar root space, not a pressure estimate obtained by discarding amplitudes.

## 4. Remaining spike-propagation boundary

The scalar translation identity is exactly T_u A = M_R_u A, where T_u permutes roots. P commutes with T_u, so

```
P T_u A = P M_R_u P A + P M_R_u (I-P) A.
```

Although (5)/(6) control the first term, the second is genuine replenishment from the noncenter-constant component. The full A norm is O(1), whereas the target ||P A||² must be o(N/|G_h^+|), exponentially small. A crude bound on replenishment by full complement norm cannot work. For localized u its Fourier support is approximately polynomial in the integer b-coordinate, and the known local smoothing bounds local Fourier energy, but to date not its covariance with the exact ratio kernel at the scale needed to improve the N² trace cap to o(N). Global u gives much stronger phase leakage (5), but the global modulus ratio is not controlled by polynomial factors. This precisely separates the proved reciprocal operator effect and the missing pressure-normalized physical spike transfer. It is not a proof of the complete coherent Half trace or of J2.
