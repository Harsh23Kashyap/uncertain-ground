from pathlib import Path
import itertools,json,subprocess
from fractions import Fraction as Q
root=Path(__file__).resolve().parent;data=json.loads((root/'site/data.json').read_text());rows=[]
for context,c in data['cohorts'].items():
 for policy,p in c['policies'].items():
  h,a=p['counts'];nh=sum(h);na=sum(a)
  for share,F,d in itertools.product(range(1,91),[1,5,10],[Q(1,20),Q(1,10),Q(1,4)]):
   pi=Q(share,100);defer=(1-pi)*Q(h[2],nh)+pi*Q(a[2],na);coverage=1-defer;correct=(1-pi)*Q(h[0],nh)+pi*Q(a[1],na);loss=(1-pi)*(F*h[1]+d*h[2])/nh+pi*(a[0]+d*a[2])/na
   rows.append([context,policy,float(pi),F,float(d),float(loss),float(coverage),float(correct/coverage)if coverage else None])
code="""import fs from 'node:fs';import assert from 'node:assert/strict';import{calculate}from './site/model.mjs';const d=JSON.parse(fs.readFileSync('site/data.json'));const rows=JSON.parse(fs.readFileSync(0,'utf8'));for(const[c,k,p,F,D,loss,coverage,acc]of rows){const x=calculate(d.cohorts[c],k,p,F,D);assert.ok(Math.abs(x.loss-loss)<1e-9);assert.ok(Math.abs(x.coverage-coverage)<1e-9);if(acc===null)assert.equal(x.acceptedAccuracy,null);else assert.ok(Math.abs(x.acceptedAccuracy-acc)<1e-9)}console.log(`${rows.length} supported browser slider/cost/policy combinations match rational arithmetic.`);"""
subprocess.run(['node','--input-type=module','-e',code],input=json.dumps(rows),text=True,cwd=root,check=True)
