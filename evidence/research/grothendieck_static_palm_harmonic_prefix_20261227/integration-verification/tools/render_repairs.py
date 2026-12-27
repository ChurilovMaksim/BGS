def repair(tex,key):
    # These are observed specific horizontal overflows only; leave every proof
    # Markdown byte and every original explicit mathematical formula intact.
    def smaller(fragment,size):
        nonlocal tex
        assert tex.count(fragment)==1, (key,fragment[:50])
        tex=tex.replace(fragment,r'\begingroup'+size+' '+fragment+r'\endgroup')
    if key=='1841':
        smaller(r'\[\operatorname{rank}(H_V-JH_WJ^*)\le2d,\quad \|H_V-JH_WJ^*\|_{\rm HS}\le C_\rho\sqrt{J_h},\quad \|H_V-JH_WJ^*\|_1+\|G_V-JG_WJ^*\|_1\le C_\rho\sqrt{d J_h}.\tag{1}\]',r'\footnotesize')
    if key=='1843-companion-recentered-holonomy-symbol-and-qe':
        smaller(r'\[D_-=D_+=1598289/80000,\quad C_{--}=C_{++}=-7/4000000,\quad C_{-,+}=-21/4000000-7\sqrt2/2000000.\]',r'\small')
        smaller(r'\[V_e^{\rm lin}=4\pi^2\left(\frac7{125000}+\frac{29967903\sqrt2}{250000}\right)=6692.543823109804\ldots,\quad V_o^{\rm lin}=4\pi^2\frac{9989301\sqrt2}{2000000}=278.8559005132674\ldots.\]',r'\scriptsize')
    if key=='1843-companion-recentered-single-ray-occupancy':
        a=r'\(V_{N,p}=\sum_{m\in I_N,p} w(m/N)|\operatorname{tr}_N U^m|^2\) and \(H_{N,j,p}=\sum_{m\in I_N,p}w(m/N)|\operatorname{tr}_N T_{j,m}|^2\).'
        assert tex.count(a)==1
        tex=tex.replace(a,r'\[V_{N,p}=\sum_{m\in I_N,p} w(m/N)|\operatorname{tr}_N U^m|^2\] and \[H_{N,j,p}=\sum_{m\in I_N,p}w(m/N)|\operatorname{tr}_N T_{j,m}|^2.\]')
    return tex
