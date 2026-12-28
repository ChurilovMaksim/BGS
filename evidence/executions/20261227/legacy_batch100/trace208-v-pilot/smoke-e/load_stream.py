if not __debug__:raise RuntimeError('optimized forbidden')
import sys,runpy,importlib.util
from pathlib import Path
here=Path(__file__).resolve().parent
for mod in ('ghat_arb','lawlib'):
 sp=importlib.util.spec_from_file_location(mod,here/(mod+'.py'));m=importlib.util.module_from_spec(sp);sys.modules[mod]=m;sp.loader.exec_module(m)
sys.argv=[str(here/'cert49_build_streamed.py'),*sys.argv[1:]]
runpy.run_path(sys.argv[0],run_name='__main__')
