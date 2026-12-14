from pathlib import Path
import csv,json,math,itertools,collections
from fractions import Fraction as Q
import numpy as np
ROOT=Path(__file__).resolve().parent
LABELS=['Definitelyhuman','Probablyhuman','Notsure','ProbablyA.I.','DefinitelyA.I.']
RULES={'suspicion_binary':lambda k:1 if k>=2 else 0,'defer_unsure':lambda k:2 if k==2 else int(k>2),'definite_only':lambda k:0 if k==0 else 1 if k==4 else 2,'always_human':lambda k:0,'always_ai':lambda k:1,'defer_all':lambda k:2}
FILES=[('hospitality','main_study_1_airbnb.csv'),('dating','main_study_2_okcupid.csv'),('professional','main_study_3_guru.csv')]

def read():
 rows=[]
 for context,filename in FILES:
  with(ROOT/'sources/released'/filename).open(newline='')as f:
   for r in csv.DictReader(f):
    try:t=float(r['rating_time'])
    except ValueError:continue
    if not math.isfinite(t)or t<=4:continue
    if r['profile_type']not in ['human','ai']or r['rating']not in LABELS:continue
    rows.append((context,context+'|'+r['id'],context+'|'+r['profile_id'],['human','ai'].index(r['profile_type']),LABELS.index(r['rating'])))
 return rows

def main():
 s=json.loads((ROOT/'results/summary.json').read_text());sc=json.loads((ROOT/'results/scenarios.json').read_text());bs=json.loads((ROOT/'results/bootstrap.json').read_text());rows=read();tables={}
 for index,context in enumerate(['hospitality','dating','professional','pooled']):
  selected=[r for r in rows if context=='pooled'or r[0]==context];c=s['cohorts'][context];bins=[[sum(r[3]==t and r[4]==k for r in selected)for k in range(5)]for t in range(2)];assert bins==c['bins'];assert len(selected)==c['n'];assert len({r[1]for r in selected})==c['respondent_groups'];assert len({r[2]for r in selected})==c['profile_groups']
  nc=sum(bins[0][:2])+sum(bins[1][3:]);unc=sum(bins[t][2]for t in [0,1]);assert abs(float(Q(2*nc+unc,2*len(selected)))-c['source_halfcredit_accuracy'])<1e-9
  for policy,rule in RULES.items():
   tab=[[sum(bins[t][k]for k in range(5)if rule(k)==a)for a in range(3)]for t in range(2)];p=c['policies'][policy];assert tab==p['counts'];accepted=sum(tab[t][a]for t in range(2)for a in range(2));correct=tab[0][0]+tab[1][1];assert accepted==p['accepted'] and correct==p['correct'] and len(selected)-accepted==p['deferred'];assert abs(accepted/len(selected)-p['coverage'])<1e-9;assert p['accepted_accuracy'] is None if not accepted else abs(correct/accepted-p['accepted_accuracy'])<1e-9;tables[context,policy]=tab
  # Independently accumulate first five product-weight replicates through sparse pair groups.
  uids=sorted({r[1]for r in selected});pids=sorted({r[2]for r in selected});ui={k:i for i,k in enumerate(uids)};pi={k:i for i,k in enumerate(pids)};rng=np.random.default_rng(20261214+index)
  for rep in range(5):
   uw=rng.multinomial(len(uids),np.ones(len(uids))/len(uids));pw=rng.multinomial(len(pids),np.ones(len(pids))/len(pids));tot=[0,0];loss=[Q(0),Q(0)];score=Q(0);nw=0
   for r in selected:
    w=int(uw[ui[r[1]]])*int(pw[pi[r[2]]]);t=r[3];a=RULES['definite_only'](r[4]);tot[t]+=w;loss[t]+=w*(Q(1,10)if a==2 else 5 if t==0 and a==1 else 1 if t==1 and a==0 else 0);score+=w*(Q(1,2)if r[4]==2 else int((r[4]>2)==bool(t)));nw+=w
   delta=Q(9,10)*loss[0]/tot[0]+Q(1,10)*loss[1]/tot[1]-Q(1,10);assert abs(float(delta)-bs[context]['primary_delta'][rep])<1e-9;assert abs(float(score/nw)-bs[context]['halfcredit_accuracy'][rep])<1e-9
  for field,key in [('primary_delta','primary_interval'),('halfcredit_accuracy','halfcredit_interval')]:
   values=bs[context][field];assert len(values)==2000 and all(math.isfinite(v)for v in values);q=np.percentile(values,[2.5,97.5]);assert max(abs(q[i]-c[key][i])for i in range(2))<1e-9
 assert len(sc)==1512 and s['scenario_cells']==1512
 for r in sc:
  h,a=tables[r['cohort'],r['policy']];p=Q(str(r['prevalence']));F=Q(str(r['false_ai_cost']));D=Q(str(r['defer_cost']));v=(1-p)*(F*h[1]+D*h[2])/sum(h)+p*(a[0]+D*a[2])/sum(a);assert abs(float(v)-r['loss'])<1e-9
 print('Independent integer/rational policy checker passes all1512cells;20crossed-weight bootstrap replicates independently checked and all percentile summaries verified.')
if __name__=='__main__':main()
