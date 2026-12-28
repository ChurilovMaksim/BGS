"""Reproduce historical frozen-text hash checks against exact integration snapshot."""
import hashlib,re,subprocess
base='234f7e59f'
repo='/tmp/bgs-audit-integrate'
pins={
'circular_beta2_residual_vacuum_tilt_selection.md':'3c6fd1521dba66983bb0a17a63aece99d05705affc3712de0990f206bb7f89db',
'circular_beta2_jensen_green_density_domination.md':'956ba50fc0977e5e64c3be2b67c6d9ba58bdc256fabce152d06e50ef7950eff7',
'nonnative_hard_arc_circular_dlr_sharpness_exact_prefix.md':'dcca639a954b7b8115368caab05f608c82d451be7652333154f3cc44db468921',
'circular_beta2_complete_green_phase_realization.md':'22df27e552407f5026d83138cc72c6499503419af4071d95f9cb2f9bcd093ec0',
'circular_beta2_one_void_neighbor_harnack_selection.md':'de59d1d10989ae24a5d7c756ffa3e12aaafd37b728fc8c52b54de8fc52633969',
'circular_beta2_log_convolution_phase_stability.md':'8cf3fb69e8f9680335d64d0b9d536f47eea293621e01ad508079e8e40199463c'}
for path,pin in pins.items():
 b=subprocess.check_output(['git','-C',repo,'show',base+':mathematics/fixed-map/'+path])
 stripped=re.sub(rb'\*\*Registry:\*\* BGS-TRACE-\d+\.\n\n\n',b'',b,count=1)
 exact=hashlib.sha256(b).hexdigest()
 raw=hashlib.sha256(stripped).hexdigest()
 print(path,'pin',pin,'snapshot',exact,'stripped',raw,'match',raw==pin or exact==pin)
