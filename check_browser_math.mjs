import assert from 'node:assert/strict';import fs from 'node:fs';import{calculate}from './site/model.mjs';
const s=JSON.parse(fs.readFileSync('results/summary.json')),data=JSON.parse(fs.readFileSync('site/data.json')),rows=JSON.parse(fs.readFileSync('results/scenarios.json'));assert.deepEqual(s,data);
for(const r of rows){const x=calculate(data.cohorts[r.cohort],r.policy,r.prevalence,r.false_ai_cost,r.defer_cost);assert.ok(Math.abs(x.loss-r.loss)<1e-9);assert.ok(Math.abs(Object.values(x.portions).reduce((a,b)=>a+b,0)-1)<1e-12);if(r.policy==='defer_all')assert.equal(x.acceptedAccuracy,null)}
for(const c of Object.values(s.cohorts))for(const policy of Object.keys(c.policies)){assert.ok(Number.isFinite(calculate(c,policy,0).loss));assert.ok(Number.isFinite(calculate(c,policy,1).loss))}
assert.throws(()=>calculate(data.cohorts.pooled,'definite_only',1.1));console.log('All1512browser accounting cells and full aggregate projection match; zero-coverage accuracy remains undefined.');
