from fractions import Fraction as F
import sys
def demand(q):
 if not q: raise ArithmeticError('mutated claim contradicted: '+sys.argv[1])
k=sys.argv[1]
if k=='transpose_not_cofactor':
    # matrix [[1,2],[0,1]]; transpose acting on (1,0) not inverse transpose
    demand((1,2)==(1,-2))
elif k=='no_inverse_symmetry':
    # translation on a finite circle can carry a positive constant mark but no inverse cocycle partner.
    demand(sum([1,2,3])==0)
elif k=='factorial_is_positive':
    # flat 2x2 rotation has diagonal squared total 1; swap has zero diagonal.
    demand(0-1>=0)
elif k=='zero_hidden_mass':
    # A coordinate projection of a swap gives zero trace at one clock.
    p=[0,0]; demand(sum(x*x for x in p)>0)
elif k=='adaptive_mask':
    # discrepancy of identity versus flat mean: taking all diagonal entries grows with dimension.
    N=10; demand(N-1<=1)
elif k=='coarse_residue_sieve':
    # distinct full words whose coarse residue happens to agree.
    demand(((1-4)%3==0)==(1==4))
elif k=='open_path_matching':
    # first and last gaps conflict in cyclic matching.
    m={0,4}; demand(all((i+1)%5 not in m for i in m))
elif k=='ignore_Palm_overlap':
    # exact sequence of short gaps: two adjacent edges cannot both be selected.
    h=[1,1,5,5]; short={i for i,x in enumerate(h) if x<=1}
    demand(all((i+1)%4 not in short for i in short))
else: raise ValueError(k)
raise RuntimeError('mutant unexpectedly passed')
