export const policyNames={suspicion_binary:'Force a decision',defer_unsure:'Defer “not sure”',definite_only:'Definite answers only',always_human:'Always human',always_ai:'Always AI',defer_all:'Defer everything'};
export function calculate(cohort,policy,prevalence=.1,falseCost=5,deferCost=.1){
 if(!cohort?.policies[policy]||!Number.isFinite(prevalence)||prevalence<0||prevalence>1||!Number.isFinite(falseCost)||falseCost<0||!Number.isFinite(deferCost)||deferCost<0)throw Error('Invalid cohort, policy or accounting assumptions.');
 const[h,a]=cohort.policies[policy].counts,nh=h.reduce((x,y)=>x+y,0),na=a.reduce((x,y)=>x+y,0);if(!nh||!na)throw Error('Both observed source classes are required.');
 const portions={correctHuman:(1-prevalence)*h[0]/nh,wrongAI:(1-prevalence)*h[1]/nh,deferredHuman:(1-prevalence)*h[2]/nh,wrongHuman:prevalence*a[0]/na,correctAI:prevalence*a[1]/na,deferredAI:prevalence*a[2]/na};
 const deferred=portions.deferredHuman+portions.deferredAI,correct=portions.correctHuman+portions.correctAI,coverage=1-deferred;
 return{policy,prevalence,falseCost,deferCost,portions,coverage,acceptedAccuracy:coverage>1e-12?correct/coverage:null,loss:falseCost*portions.wrongAI+portions.wrongHuman+deferCost*deferred};
}
