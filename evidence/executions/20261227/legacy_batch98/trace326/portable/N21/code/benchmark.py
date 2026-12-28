if not __debug__:
    raise SystemExit("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
import conv_c as C, time
from resource import getrusage,RUSAGE_SELF
for G in (0,15,36):
    e=C.mulq(C.TYPES['odd'],C.lamp(G)); e=(e[0]+2,e[1])
    t=time.monotonic(); w=C.window(*e)
    print(G,time.monotonic()-t,'rss KiB',getrusage(RUSAGE_SELF).ru_maxrss,flush=True)
