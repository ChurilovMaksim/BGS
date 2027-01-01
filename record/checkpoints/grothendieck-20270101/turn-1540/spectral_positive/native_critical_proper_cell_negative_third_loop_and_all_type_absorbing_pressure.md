# Critical proper-cell pinching creates a negative third loop and a genuinely all-relative-type absorbing pressure

**Result.** In the actual thin mesochart Fourier connector, take proper cells at the critical width c/D with c=2/5, and keep a much finer fixed-fraction micro-mask as before. Unlike either the microscopic or the coarse proper-cell regimes, this gives a strictly negative **third** relative-cycle coefficient Z3 ≤−(139/1125+o(1)) p³D, while Z2 is positive. By mixing these critical charts with coarse proper charts at a smaller retained fraction p_c=ηp and a suitable fixed dimension ratio, the total second coefficient cancels at leading extensive order, the third stays uniformly negative, and the higher entire **unrestricted proper relative-type pressure** is controlled analytically. Thus the original exact class generator of this chart mixture has a uniform strictly negative real-axis ratio pressure, also on the required complex angular patches, WITHOUT selecting one relative-cycle length such as five. This supplies an actual all-type absorbing chart reservoir for the signed duration/finite triangle compensation. It is not exhaustion of all W6 geometries or a proof of full J₂.

## 1. Critical pinched Gram law

Use the actual local connector of 1403c484, after gauge uniformly o(D^-A) Hilbert–Schmidt from the normalized flat F_D:L²[0,1]→L²[0,1], kernel sqrt D exp(2π i D xy), for every fixed A at mesochart D∼R², R=loglog N. All actual duration-independent Gibbs endpoint densities are retained exactly in the connector (their closeness merely supports the local comparison). Define M=ceil(D/c) proper cells on each axis (c=2/5), subdivide each into the same much finer number of microintervals, total M_f a multiple of M and ≥D^20. Retain centered fraction α_u,α_s of microintervals, p=α_u α_s a fixed sufficiently small positive constant. The proper condition means different **critical** cell labels, not different micro-mask labels. Retained microintervals have strict gaps of inverse-polynomial-in-R relative width, including at the critical cell boundaries, so original true return-free proper-cell cut recovery applies with T=O(log R). All estimates below equally hold for any fixed sufficiently small p; if desired shrink p=β D^-1/3, as long as all relative micro-mask approximation errors are taken to the displayed p scales (the D^20 fine subdivision and superpolynomial local error suffice).

Let G=P_u F_D P_s, C=G*G, X=GG*, A=[[0,G],[G*,0]], and let V=diag(E_u X,E_s C), with E_s,E_u block pinching to critical retained intervals. Actual connector corrections are understood in these symbols. Exactly as d44d1058 §1 (micromask mean-zero cancellation on each interval),

    ||C||,||X|| ≤ p+o(p),
    Tr C^l = p^l D(1+o1), l≥1 fixed,
    ||C²−p C||_HS+||X²−p X||_HS=o(p² sqrt D).                 (1)

The last assertion follows by expanding the squared HS norm from the fixed moments l=2,3,4 (not asserting op projection closeness). The pinched block Gram has

    ||V|| ≤ pc+o(p).                                           (2)

Indeed the flat Gram kernel in modulus is D |sinc(π D(y−y'))|, sinc(x)=sin x/x. For C use comparison α_u P_s F_D*F_D P_s with o(p) op error. Each critical cell's retained length is exactly α_s/M, so the Schur bound of its restricted kernel is α_u D α_s/M=p D/M→pc. Pinching cannot increase perturbation op norm. Same for X. Max connector block op ρ≤C sqrt(pD)/M, hence ρ/sqrt p=O(D^-1/2)→0. All these estimates survive actual local HS perturbation.

Define

    s2=Tr V²/(2 p²D), s3=Tr V³/(2 p³D),
    t3=Tr(A V A V)/(2 p³D).

There is an exact dimensionless limiting integral

    s2 → μ(c)=(1/c)∫_0^c∫_0^c sinc²(π(a−b)) da db.           (3)

For one axis, use its pinched Gram comparison and the uniform HS error o(p sqrt D) to replace by the flat compressed Gram in the trace square. The squared kernel is α_u² D² χ_s(y)χ_s(y') sinc²(πD(y−y')). On each critical cell pair I×I, replace the two micro-mask factors by α_s² by the mean-zero Lipschitz comparison in each coordinate: derivative of the sinc² term is O(D), microinterval scale 1/M_f, error O(D/M_f)|I|² per cell (with fixed α constants). Summing M cells and multiplying D² costs O(D³/(M M_f))=o(p²D), also for p=βD^-1/3. In the exact retained main term put a=D(y−y0), b=D(y'−y0), each interval length c_D=D/M→c. The HS square divided by p²D is (1/c_D)∫_[0,c_D]^2 sinc²; same on the other axis. This proves (3). In particular

    c(1−π² c²/18) ≤ μ(c) ≤ c.

Indeed |π(a−b)|≤πc<sqrt 6, sin x/x≥1−x²/6≥0 there, hence sinc²(x)≥1−x²/3, and the uniform-square mean of (a−b)² is c²/6. Also (2) gives s3≤(c+o1)s2 and t3≤(c+o1)², since Tr(A V A V)=||V^(1/2) A V^(1/2)||_HS²≥0 and ≤||V||² Tr A². No replacement of V by αA² is made; such a scalar intermediate pinching approximation would violate the HS projection identity unless α∈{0,1}.

## 2. Exact leading Bass second and third coefficients

Use the exact original weighted nonbacktracking Bass determinant TRACE1490/1495, with Tr B^(2l)=2Z_l and z=s², as d44d1058. At any fixed l≥2, vertex matrix I−s A+s² V may replace the higher terms with error o(p^l D) in the corresponding log coefficient: after scaling Abar=A/sqrt p,Vbar=V/p, both op bounded and HS O(sqrt D); weighted higher terms T J^j S have trace norm ≤2D(ρ/sqrt p)^(j−1)=o(D), j≥2. The edge log degree≥4 similarly o(p^l D); at degree2 it cancels the vertex trace exactly, so Z1=0. This is the same cell-count-free bound as d44d1058, valid here since ρ/sqrt p→0.

The degree4 coefficient is obtained by expanding −Tr log(I−sA+s²V), using cyclic trace; it equals Tr V²/2−Tr A²V+Tr A⁴/4. Since V is the pinching of A², Tr A²V=Tr V² exactly. Multiplying by l=2 gives

    Z2=(1/2)Tr A⁴−Tr V²+o(p²D)
      = p²D (1−2 μ(c)+o1).                                  (4)

The degree6 coefficient is likewise

    −(1/3)Tr V³ + Tr A² V² + (1/2)Tr A V A V
          −Tr A⁴ V + (1/6)Tr A⁶.

The combinatorial multipliers are exact: in the fourth log power with two A and two V there are four cyclically adjacent pairs and two alternating products; fifth log power with exactly one V has five cyclic copies. All degree6 edge and higher vertex terms are o(p³D) just proved. Tr A² V²=Tr V³ exactly by block pinching, and (1) gives Tr A⁴ V=p Tr A² V+o(p³D)=p Tr V²+o(p³D), by HS Cauchy. Also Tr A⁶=2p³D(1+o1). Multiplying by l=3 proves the leading exact formula

    Z3=2 Tr V³+(3/2)Tr A V A V−3Tr A⁴ V+(1/2)Tr A⁶+o(p³D),
    Z3/(p³D)=1+4s3+3t3−6s2+o1.                              (5)

Equations (2)–(3) therefore give

    limsup Z3/(p³D) ≤ 1+3c²−(6−4c) μ(c)
                       ≤ 1+3c²−(6−4c)c(1−π² c²/18).

At c=2/5, using π²<10, the last expression is ≤−139/1125. Thus for every large actual chart

    Z2/(p²D)→ λ2=1−2 μ(2/5) ∈[1/5,1],
    Z3/(p³D)≤−139/1125+o1.                                  (6)

This negative odd length 3 is a genuine proper-cell relative-loop trace, not a phase-altered or artificially assigned coefficient. It is an even permutation cycle, so it is admitted for direct two-single-cycle target pairs as well as arbitrary full triangle permutations. Both extreme fine and coarse pinch laws have positive Z3, so the critical regime is essential. The proof only requires bounds on t3 and s3, not an unproved limit for their mixed pinching traces.

## 3. Analytic higher-coefficient envelope on the scaled disk

For each of critical and coarse proper chart constructions, on |s| sqrt p≤δ with a fixed sufficiently small δ, the exact Bass vertex matrix is I−s A+s² V plus higher terms with uniformly small operator norm. A/sqrt p and V/p have bounded op, and the exact edge J block norm divided by sqrt p tends to zero, so the convergent expansion T(I+sJ)^−1 S gives all higher trace norm terms controlled by 2D(ρ/sqrt p)^(j−1), multiplied by (|s|sqrt p)^(j+1). The edge log's first trace contributes O(D), all others likewise. For the vertex log, the term linear in A has trace zero, and linear V trace O(D) after scaling; all higher powers with two A factors use HS O(sqrt D) each, or a V/higher term in trace norm O(D) with remaining operators bounded. Summing the convergent log series gives |log H(z)|≤C D on the fixed **scaled** disk |p z|≤δ² (decrease δ slightly for uniform Cauchy). H has no zeros there by the same uniform vertex/edge inverse bounds and exact Bass identity; the analytic log is real-on-real, vanishes at zero and has Z1=0 exactly. Thus

    |Z_l|/l ≤ C D (C_0 p)^l, l≥2,                            (7)

uniformly across actual charts. This is an actual convergent all-type pressure envelope, not merely the fixed-coefficient asymptotic of (5). Coarse chart proof is identical with V/p bounded (indeed approaches A²/p in HS, d44d1058); p small affords any fixed required original z-radius, e.g. >3. At p shrinking one can keep the same scaled constants.

## 4. All-type chart mixture with negative cubic pressure

Take disjoint critical proper charts of total dimension D_*→∞, all with fixed small p, and coarse proper charts of total dimension

    D_c = λ2 η^(-2) D_* (1+o1),   p_c=η p,

where λ2 is the exact universal constant in (6) and η>0 is a sufficiently small fixed constant chosen first. Chart dimension rounding negligible when D_*≫R²; the common return-free packed group fits as before. Coarse d44d1058 gives Z2^c=−p_c²D_c+o(D_c p_c²), Z3^c=+2p_c³D_c+o(D_c p_c³); critical (6) gives cancellation of second coefficients at extensive order:

    Z2^all=o(p²D_*)=o(p³D_*) (p fixed),
    Z3^all ≤ (−139/1125+2ηλ2+o1) p³D_* ≤−c_3 p³D_*,

choosing η so 2ηλ2≤139/4500, for example. All relative types on **both** chart groups are permitted. Because every relative cycle chooses chart color independently, the exact aggregate H_A(z) is the product of their entire proper loop generators (no restriction to one length). By (7), total coefficients l≥4 satisfy |Z_l^all|/l ≤ C D_*(C_0 p)^l uniformly (coarse extra factor λ2 η^(l−2) bounded), hence on any fixed original polydisk and p small

    log[H_A(u)/H_A(−v)]
      = (Z2^all/2)(u²−v²)+(Z3^all/3)(u³+v³)+O(p^4 D_*).      (8)

All remainder constants fixed independent of D_*; choose p sufficiently small after η. On actual reflected triangle region u∈[.2,1.8], v∈[0,.6], Re(u³+v³)≥u³≥.008. The same positive lower bound up to fixed factors holds on a fixed small complex angular patch and when v lies in a fixed sufficiently small full complex disk. Therefore (8) yields uniform absorbing pressure

    |H_A(u)/H_A(−v)|≤exp(−c_p D_*), c_p>0,                   (9)

with required derivative bounds by analytic Cauchy on slightly smaller patches and global envelope exp(CD_*). The direct Beta patch u=t(1−a),v=ta also has u³+v³≥t³/4>0; rotating both by the same small angle retains a fixed positive real part. Thus this all-type mixture suppresses the complete direct signed ratio including endpoints. No positivity of individual classes or self-inversion of separately marked nonunitary determinant is used. It is the cancellation of its quadratic pressure and genuinely negative cubic pressure that makes this possible; the earlier all-type fine/coarse equal-p combination instead leaves a positive cubic pressure.

## 5. Physical corollaries and remaining boundary

The all-type negative reservoir can replace the five-only tag reservoir anywhere its preceding proof used only a global analytic envelope and a fixed negative patch margin. E.g. take an actual fixed-fraction fine positive full matched chart group of dimension D₊=ε W_min, and add disjoint all-type absorbing group with critical dimension D_* a sufficiently large fixed multiple of D₊, coarse dimension as in §4. On their total H product the negative margin of (9) dominates the original fine positive log response across the full triangle and direct regions. With total source cutoff K=A D₊, after choosing ε sufficiently small, the signed exact gamma theorem and fixed-fraction full triangle source a85773bb apply without changing their proof: c1+c2 common B multiplier preserves −1, c3 Euler kills the constant template, all cutoff/seam terms controlled, true endpoints retained. Hence combined original full triangle subtotal −8/3+o(1) (direct −4+o1); its disjoint profiles using at least one reservoir chart have exactly −W₊−8/3+o(1), with W₊≥exp(cN^(1/3)) if using the independently verified fixed-fraction positive companion. At the massive degree-truncated core scale f14d2381, replace exp(Z5(u^5+v^5)/5) by H_A ratio (9), reservoir D_*=C K log N, choose dimension ratio/ε constants as before, and use same exact total-degree counter and signed transfer. No restriction on relative permutation cycle length exists anywhere in the reservoir: only chart group and total core count specify the family. The construction is still an intentionally chosen chart mixture and not the full global primitive profile partition; at near-linear full geometry dimension and saturated source label count, physical cutoff obstructs direct global analytic pressure sum. Nonshared flights, repeated/short durations and full exterior trace remain untreated. In particular no numerical value for complete J₂ or Sine₂ is claimed.
