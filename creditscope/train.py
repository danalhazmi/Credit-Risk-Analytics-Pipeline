"""Reproducible, entirely synthetic credit-risk experimentation; no real lending decisions."""
from pathlib import Path
import json
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier, HistGradientBoostingClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.metrics import (roc_auc_score, roc_curve, accuracy_score, precision_score,
                             recall_score, f1_score, brier_score_loss, confusion_matrix)
from sklearn.pipeline import make_pipeline

ROOT=Path(__file__).resolve().parent
SEED=42
FEATURES=['loan_to_income','dti','credit_score','term_months','prior_late_payments']
FEATURE_LABELS=['Loan / annual income','Total monthly debt / income','Credit score','Loan term','Prior late payments']
def payment(principal, annual_rate, term):
    r=np.asarray(annual_rate)/1200
    return np.asarray(principal)*np.where(r==0,1/np.asarray(term),r/(1-(1+r)**(-np.asarray(term))))
def make_data(n=5000):
    rng=np.random.default_rng(SEED)
    income=np.clip(np.round(rng.lognormal(np.log(125000),.47,n)/1000)*1000,35000,450000)
    principal=np.clip(np.round(income*rng.lognormal(np.log(.45),.63,n)/1000)*1000,5000,300000)
    obligations=np.round(income/12*rng.beta(2,6,n)/10)*10
    term=rng.choice([12,24,36,48,60],n,p=[.09,.19,.31,.23,.18])
    rate=np.round(rng.uniform(4,12,n),2)
    score=np.clip(np.round(rng.normal(690,58,n)),480,850)
    late=np.minimum(rng.poisson(0.60,n),5)
    lti=principal/income
    dti=(obligations+payment(principal,rate,term))/(income/12)
    logit=-2.25+2.7*(dti-.30)+.85*(lti-.5)+(690-score)*.016+.50*late+.006*(term-36)+.6*np.maximum(dti-.55,0)
    prob=1/(1+np.exp(-logit)); target=rng.binomial(1,prob)
    return pd.DataFrame({'case_id':[f'CS-{i+1:05d}' for i in range(n)],
        'annual_income':income,'principal':principal,'monthly_obligations':obligations,'apr':rate,
        'term_months':term,'credit_score':score,'prior_late_payments':late,
        'loan_to_income':lti,'dti':dti,'event':target})
def risk_band(p):
    return 'Lower' if p<.10 else 'Moderate' if p<.25 else 'Elevated' if p<.40 else 'Higher'
def metrics(y,p):
    pred=(p>=.5).astype(int)
    fpr,tpr,_=roc_curve(y,p)
    # Uniformly subsample ROC points only for compact visual rendering.
    inds=np.unique(np.linspace(0,len(fpr)-1,min(120,len(fpr))).astype(int))
    return dict(auc=round(roc_auc_score(y,p),5),accuracy=round(accuracy_score(y,pred),5),
        precision=round(precision_score(y,pred,zero_division=0),5),
        recall=round(recall_score(y,pred,zero_division=0),5),
        f1=round(f1_score(y,pred,zero_division=0),5),
        brier=round(brier_score_loss(y,p),5),
        confusion=confusion_matrix(y,pred,labels=[0,1]).tolist(),
        roc=[[round(float(fpr[i]),5),round(float(tpr[i]),5)] for i in inds])
def score_case(model,raw):
    income=float(raw['annual_income']); principal=float(raw['principal'])
    obligations=float(raw['monthly_obligations']); apr=float(raw['apr']); term=int(raw['term_months'])
    r=apr/1200
    sched=principal/term if not r else principal*r/(1-(1+r)**(-term))
    x=[principal/income,(obligations+sched)/(income/12),float(raw['credit_score']),term,int(raw['prior_late_payments'])]
    contributions=[(v-m)/s*w for v,m,s,w in zip(x,model['mean'],model['scale'],model['coef'])]
    logodds=model['intercept']+sum(contributions)
    return {'probability':float(1/(1+np.exp(-logodds))), 'payment':float(sched),'loan_to_income':x[0],
        'dti':x[1],'base_log_odds':model['intercept'],'contributions':contributions,'log_odds':logodds}
def build():
    df=make_data()
    train,test=train_test_split(df,test_size=.25,random_state=SEED,stratify=df.event)
    models={
        'Logistic regression':make_pipeline(StandardScaler(),LogisticRegression(max_iter=1000,random_state=SEED)),
        'Random forest':RandomForestClassifier(n_estimators=180,max_depth=7,min_samples_leaf=14,random_state=SEED,n_jobs=2),
        'Histogram gradient boosting':HistGradientBoostingClassifier(max_iter=100,max_leaf_nodes=12,l2_regularization=1.5,random_state=SEED)}
    results=[]; holdout_probs={}
    for title,model in models.items():
        model.fit(train[FEATURES],train.event)
        p=model.predict_proba(test[FEATURES])[:,1]
        holdout_probs[title]=p
        results.append({'name':title,**metrics(test.event.to_numpy(),p)})
    pipeline=models['Logistic regression']; scaler=pipeline.named_steps['standardscaler']; lr=pipeline.named_steps['logisticregression']
    model=dict(name='Logistic regression',features=FEATURES,labels=FEATURE_LABELS,mean=scaler.mean_.tolist(),scale=scaler.scale_.tolist(),coef=lr.coef_[0].tolist(),intercept=float(lr.intercept_[0]))
    prob=holdout_probs['Logistic regression']
    calibration=[]
    for lo in np.arange(0,1,.1):
        ix=(prob>=lo)&(prob<lo+.1)
        if ix.any(): calibration.append([round(float(prob[ix].mean()),5),round(float(test.event.to_numpy()[ix].mean()),5),int(ix.sum())])
    test=test.copy(); test['probability']=prob;test['band']=[risk_band(v) for v in prob]
    fields=['case_id','annual_income','principal','monthly_obligations','apr','term_months','credit_score','prior_late_payments','loan_to_income','dti','event','probability','band']
    rows=[]
    for rec in test.sort_values('case_id')[fields].itertuples(index=False,name=None):
        rows.append([v if isinstance(v,str) else round(float(v),6) for v in rec])
    data={'dataset':{'seed':SEED,'total':len(df),'train':len(train),'holdout':len(test),'event_definition':'Simulated adverse credit event in a 12-month observation horizon','currency':'SAR (synthetic illustrative units)','source':'Entirely synthetic; original 15-record CSV excluded from training','event_rate':float(test.event.mean())},'model':model,'results':results,'calibration':calibration,'fields':fields,'rows':rows}
    # Independent export formula must reproduce fitted pipeline.
    example=test.iloc[0].to_dict()
    assert abs(score_case(model,example)['probability']-example['probability'])<1e-10
    (ROOT/'static'/'research.json').write_text(json.dumps(data,separators=(',',':'),allow_nan=False))
    print(json.dumps({'dataset':data['dataset'],'metrics':[{k:r[k] for k in ['name','auc','accuracy','brier','recall']} for r in results]},indent=2))
if __name__=='__main__': build()
