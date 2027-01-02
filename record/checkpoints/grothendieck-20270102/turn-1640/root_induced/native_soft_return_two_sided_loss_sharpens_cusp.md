# Two-sided loss sharpens the soft return cusp by a full observation-window factor

Companion to fa1479c6, same actual soft aperture C, transition plateau and B. Let W_w=(I−B)D_w U and G_w=D_w U, |w|≤1 (uniform deep moving-hole estimate ||W_w^J||≤1/4 as there). Write p(w)=(1−|w|²)+|1−w|². The exact soft loss
    I−D_w*D_w=(1−|w|²)C+|1−w|² C(I−C)≥c p(w) P_mid.
For a unit v and E=1−||G_w^J v||², sum of squared P_mid U G_w^j v is ≤E/(c p), for p>0. As before ||B Q_mid||≤ε_N=N^−1+o(1), so ||B^(1/2)Q_mid||²≤ε_N. Since D_w commutes with P_mid and has norm ≤1,
    Σ_{j<J} ||B^(1/2)G_w^{j+1}v||² ≤ C E/p + 2J ε_N.
On the other side W_w*=U*D_w*(I−B), so backwards squared-norm loss is at least ||w'||²−||(I−B)w'||²≥⟨w',Bw'⟩ at every backward iterate. For every unit u, therefore
    Σ_{j<J} ||B^(1/2)(W_w*)^{J−1−j}u||²≤1.
The exact ordered telescope and two-sided Cauchy–Schwarz now give
    |⟨(G_w^J−W_w^J)v,u⟩| ≤ sqrt(C E/p + 2J ε_N).
This is uniform in p including arbitrarily small positive p, as J ε_N→0 independently. If ||G_w^J v||≥1/2, then choosing u along G_w^Jv gives the left side≥1/4. Otherwise E≥3/4. Thus
    1−||G_w^J||²≥c p(w),        ||G_w^m||≤C exp[−c m p(w)/J].
At w=1 the bound is trivial, as required. No h-sized loss threshold. Substituting this bound into the exterior-w telescope in fa1479c6 gives for every eigenvalue ξ of the soft return at |z|=1
    1−|ξ|≥c sin²(arg ξ/2)/J.
The full observation-window loss factor has been removed. This is the actual physical soft occupation matrix (not a corrected graph or substituted polynomial), using a simple spectral plateau P_mid and two-sided damping. The proof does not estimate scalar phase interference within the microscopic cusp.
