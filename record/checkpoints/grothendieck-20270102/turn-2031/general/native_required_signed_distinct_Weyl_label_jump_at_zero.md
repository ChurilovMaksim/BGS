# The required discontinuous distinct-geometric profile at the named zero Weyl label

Exact antecedent e5ebd6dad3dfb0689a1acb40536c724ecb0150ab577b82717c2541e2d506a96a (actual corrected named small-label same-geometric profile). This is a necessary native signed condition, not a proof of the desired limit.

Let p_m^corr(k) be the actual corrected rooted shifted trace, with its exact same/distinct geometric decomposition
    |p_m^corr(k)|²=D_geo(m,k)+D_dist(m,k).
Both sectors are real by pair exchange symmetry; the full quantity is nonnegative. At k=0 the maintained trace comparison on the compact proportional band gives the original weighted canonical value up to negligible error. Put
    G_N(k)=N^-2 sum_m w(m/N) D_geo(m,k),
    C_N(k)=N^-2 sum_m w(m/N) D_dist(m,k),
where w(t)=16(1−4|t−3/2|)_+²≥0. The source named profile gives G_N(0)→4 (because ∫t w(t)dt=4), and uniformly on all named nonzero integer |k|≤N^kappa,
    0≤G_N(k)≤C log N/N+o(1/N),
where nonnegativity follows by grouping the full same-geometric orbit squares, and the bound follows from O(log N) per clock and O(N) clocks. Therefore the exact full-square positivity gives
    C_N(k)≥−C log N/N−o(1/N)                                  (1)
on the entire punctured polynomial-label neighborhood.

If the actual target V_N(0)→8/3 holds, then C_N(0)→−4/3. In particular
    liminf_N inf_(0<|k|≤N^kappa) [C_N(k)−C_N(0)]≥4/3.           (2)
This is a necessary uniform order-one signed jump from the zero label, including each named adjacent physical Weyl label. Any method claiming an equicontinuous ordinary-profile approximation across zero in a rescaled coordinate k/R_N with R_N→∞ (Planck, classical or slower divergent scale), with o(1) uniform error at zero and a single adjacent label, would imply liminf C_N(0)≥0 by (1), hence liminf V_N(0)≥4. Likewise a full-grid profile that is proved continuous and then evaluated at the exceptional origin cannot establish the canonical plateau.

Equation (2) is not an assumption about the behavior of the true map: it is forced by the sought plateau and by the actual named same-geometry result. It quantifies why the clean forward/opposite-clock manifold and its full Weyl norm average do not settle the exceptional scalar by smooth interpolation. The distinct sector must produce a negative singular pin at exactly zero, at least at this weighted normalization. The full squared profile itself can remain continuous after an appropriate scaling if this negative pin compensates the positive same-geometric pin; it is specifically the SIGNED separated distinct-geometric sector that cannot have the asserted equicontinuity. No bound in the opposite direction or actual target conclusion is inferred.
