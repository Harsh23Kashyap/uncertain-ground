from pathlib import Path
from fractions import Fraction as Q
import json
root=Path(__file__).resolve().parent;s=json.loads((root/'results/summary.json').read_text())
for name,c in s['cohorts'].items():
 h,a=c['policies']['definite_only']['counts'];v=Q(9,10)*(5*h[1]+Q(1,10)*h[2])/sum(h)+Q(1,10)*(a[0]+Q(1,10)*a[2])/sum(a)-Q(1,10)
 assert abs(float(v)-c['primary_delta'])<1e-9
 assert abs(c['policies']['always_human']['coverage']-1)<1e-12 and c['policies']['defer_all']['accepted_accuracy']is None
print('All four primary points agree with independent rational accounting; zero-coverage accuracy stays undefined.')
