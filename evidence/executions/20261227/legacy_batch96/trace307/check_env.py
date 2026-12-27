import os,sys,platform
import numpy, scipy, flint
if not __debug__:raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
assert platform.system()=='Linux' and platform.machine()=='x86_64' and sys.byteorder=='little'
assert sys.version_info[:2]==(3,12) and numpy.__version__=='2.3.5' and scipy.__version__=='1.17.0' and flint.__version__=='0.8.0' and flint.__FLINT_VERSION__=='3.3.1'
assert os.environ.get('OPENBLAS_NUM_THREADS')=='1' and os.environ.get('OMP_NUM_THREADS')=='1'
for mod in [numpy,scipy]:
 d=mod.__config__.CONFIG['Build Dependencies']['blas']; assert d['name']=='scipy-openblas' and d['version']=='0.3.30'; print(mod.__name__,d['openblas configuration'])
print(sys.version, 'numpy',numpy.__version__,'scipy',scipy.__version__,'python-flint',flint.__version__,'FLINT',flint.__FLINT_VERSION__)
