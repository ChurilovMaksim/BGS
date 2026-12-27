def repair(tex,key):
    # Exact presentation-only scaling for observed long full-prefix cutoff formula.
    if key=='1862-companion-native_full_prefix_sparse_and_dense_sphere_cancellation':
        import re
        pat=r'\\\[N\^2\(8R\).*?\\tag\{3\}\\\]'
        matches=list(re.finditer(pat,tex,re.S))
        assert len(matches)==1,key
        q=matches[0].group();tex=tex.replace(q,r'\begingroup\footnotesize '+q+r'\endgroup')
    if key=='1863':
        a=r'**at most \(q\) disjoint cyclic zero intervals**'
        assert tex.count(a)==1
        tex=tex.replace(a,r'\textbf{at most \(q\) disjoint cyclic zero intervals}')
    return tex
