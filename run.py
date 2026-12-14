from pathlib import Path
import csv,hashlib,itertools,json,math
import numpy as np
ROOT=Path(__file__).resolve().parent
FILES={'hospitality':'main_study_1_airbnb.csv','dating':'main_study_2_okcupid.csv','professional':'main_study_3_guru.csv'}
LABELS=['Definitelyhuman','Probablyhuman','Notsure','ProbablyA.I.','DefinitelyA.I.']
POLICIES={'suspicion_binary':[0,0,1,1,1],'defer_unsure':[0,0,2,1,1],'definite_only':[0,2,2,2,1],'always_human':[0]*5,'always_ai':[1]*5,'defer_all':[2]*5}
COHORTS=['hospitality','dating','professional','pooled'];SEED=20261214;REPLICATES=2000

def read():
 ledger=json.loads((ROOT/'SOURCE_LEDGER.json').read_text())
 for name,meta in ledger['files'].items():assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==meta['sha256'],name
 rows=[];overview={}
 for context,filename in FILES.items():
  info={'raw_rows':0,'excluded_time':0,'excluded_missing_time':0,'excluded_label':0};before=set()
  with (ROOT/'sources/released'/filename).open(newline='')as f:
   for r in csv.DictReader(f):
    info['raw_rows']+=1;before.add(r['id']);
    try:t=float(r['rating_time'])
    except ValueError:t=float('nan')
    if not math.isfinite(t):info['excluded_missing_time']+=1;continue
    if t<=4:info['excluded_time']+=1;continue
    if r['rating']not in LABELS or r['profile_type']not in ['human','ai']:info['excluded_label']+=1;continue
    assert r['id'] and r['profile_id']
    rows.append((context,context+'|'+r['id'],context+'|'+r['profile_id'],int(r['profile_type']=='ai'),LABELS.index(r['rating'])))
  info['raw_respondent_groups']=len(before);overview[context]=info
 return rows,overview

def counts(rows):
 bins=np.zeros((2,5),dtype=np.int64)
 for r in rows:bins[r[3],r[4]]+=1
 return bins

def table(bins,policy):
 out=np.zeros((2,3),dtype=np.int64)
 for truth in range(2):
  for rating,n in enumerate(bins[truth]):out[truth,POLICIES[policy][rating]]+=n
 n=int(out.sum());accepted=int(out[:,:2].sum());correct=int(out[0,0]+out[1,1])
 return {'counts':out.tolist(),'total':n,'accepted':accepted,'deferred':n-accepted,'correct':correct,'coverage':accepted/n,'accepted_accuracy':correct/accepted if accepted else None}

def loss(tab,pi,F,D):
 h,a=tab['counts'];nh=sum(h);na=sum(a)
 return (1-pi)*(F*h[1]/nh+D*h[2]/nh)+pi*(a[0]/na+D*a[2]/na)

def bootstrap(rows,index):
 truth=np.array([r[3]for r in rows]);rating=np.array([r[4]for r in rows]);_,u=np.unique([r[1]for r in rows],return_inverse=True);_,p=np.unique([r[2]for r in rows],return_inverse=True);nu=int(u.max()+1);npf=int(p.max()+1)
 action=np.array(POLICIES['definite_only'])[rating];half=np.where(rating==2,.5,(np.where(rating>=3,1,0)==truth).astype(float));rng=np.random.default_rng(SEED+index);deltas=[];acc=[]
 for _ in range(REPLICATES):
  uw=rng.multinomial(nu,np.full(nu,1/nu));pw=rng.multinomial(npf,np.full(npf,1/npf));w=uw[u]*pw[p];den=np.bincount(truth,weights=w,minlength=2);assert np.all(den>0)
  h=(truth==0);a=~h
  modeled=.9*(5*w[h&(action==1)].sum()+.1*w[h&(action==2)].sum())/den[0]+.1*(w[a&(action==0)].sum()+.1*w[a&(action==2)].sum())/den[1]
  deltas.append(float(modeled-.1));acc.append(float(np.dot(w,half)/w.sum()))
 return {'seed':SEED+index,'replicates':REPLICATES,'respondent_groups':nu,'profile_groups':npf,'primary_delta':deltas,'halfcredit_accuracy':acc}

def rounded(x):
 if isinstance(x,float):return round(x,10)
 if isinstance(x,dict):return{k:rounded(v)for k,v in x.items()}
 if isinstance(x,list):return[rounded(v)for v in x]
 return x

def main():
 rows,overview=read();cohorts={};scenarios=[];samples={}
 for index,context in enumerate(COHORTS):
  selected=rows if context=='pooled' else[r for r in rows if r[0]==context];bins=counts(selected);n=int(bins.sum());correct=int(bins[0,:2].sum()+bins[1,3:].sum());unsure=int(bins[:,2].sum());policies={p:table(bins,p)for p in POLICIES};bs=bootstrap(selected,index);samples[context]=bs
  primary=loss(policies['definite_only'],.1,5,.1)-min(loss(policies['always_human'],.1,5,.1),loss(policies['defer_all'],.1,5,.1))
  cohorts[context]={'bins':bins.tolist(),'n':n,'respondent_groups':len({r[1]for r in selected}),'profile_groups':len({r[2]for r in selected}),'source_halfcredit_accuracy':(correct+.5*unsure)/n,'policies':policies,'primary_delta':primary,'primary_interval':np.percentile(bs['primary_delta'],[2.5,97.5]).tolist(),'halfcredit_interval':np.percentile(bs['halfcredit_accuracy'],[2.5,97.5]).tolist()}
  for pi,F,D,policy in itertools.product([.01,.05,.1,.25,.5,.75,.9],[1,5,10],[.05,.1,.25],POLICIES):scenarios.append({'cohort':context,'prevalence':pi,'false_ai_cost':F,'defer_cost':D,'policy':policy,'loss':loss(policies[policy],pi,F,D)})
 summary={'cohorts':cohorts,'source_filter':overview,'policies':POLICIES,'rating_labels':LABELS,'scenario_cells':len(scenarios),'primary_scenario':{'prevalence':.1,'false_ai_cost':5,'missed_ai_cost':1,'defer_cost':.1,'comparison':'definite_only minus min(always_human,defer_all)'},'scope':'Historical released main-study judgments; authored prevalence/cost assumptions; no current detector or deployment certification.'}
 out=ROOT/'results';out.mkdir(exist_ok=True)
 for name,body in [('summary.json',summary),('scenarios.json',scenarios),('bootstrap.json',samples)]: (out/name).write_text(json.dumps(rounded(body),separators=(',',':'))+'\n')
 print(json.dumps({'judgments':len(rows),'scenario_cells':len(scenarios),'pooled_primary_delta':primary if context=='pooled'else None,'pooled':cohorts['pooled']},indent=2))
if __name__=='__main__':main()
