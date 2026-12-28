import zipfile,pandas as pd,numpy as np, json, os, time
from sklearn.ensemble import RandomForestClassifier, ExtraTreesClassifier
from sklearn.impute import SimpleImputer
from sklearn.metrics import accuracy_score,balanced_accuracy_score,precision_recall_fscore_support,confusion_matrix,classification_report,roc_auc_score,average_precision_score
from sklearn.pipeline import make_pipeline
from sklearn.feature_selection import VarianceThreshold
from sklearn.preprocessing import LabelEncoder
z=zipfile.ZipFile('/mnt/data/MachineLearningCSV.zip'); files=[n for n in z.namelist() if n.endswith('.csv')]
parts={'train':[],'validation':[],'test':[]}
for n in files:
 day=n.split('/')[-1].split('-')[0]
 part='train' if day in ['Monday','Tuesday'] else ('validation' if day=='Wednesday' else 'test')
 with z.open(n) as f:
  for ch in pd.read_csv(f,chunksize=100000,low_memory=False,encoding='utf-8-sig'):
   parts[part].append(ch.sample(frac=.03,random_state=2030))
dfs={k:pd.concat(v,ignore_index=True) for k,v in parts.items()}
# normalize names and binary labels
for k,d in dfs.items():
 d.columns=d.columns.str.strip()
 d['Label']=d['Label'].astype(str).str.strip()
 d['binary_label']=(d['Label']!='BENIGN').astype(int)
# predictors: all 78 numeric columns, train-only constant screening
exclude={'Label','binary_label'}
raw=[c for c in dfs['train'].columns if c not in exclude]
Xtr=dfs['train'][raw].apply(pd.to_numeric,errors='coerce').replace([np.inf,-np.inf],np.nan)
features=[c for c in raw if Xtr[c].nunique(dropna=True)>1]
# impute median learned only on train
imp=SimpleImputer(strategy='median')
Xt=imp.fit_transform(Xtr[features])
Xs={}
for k in ['validation','test']:
 X=dfs[k][features].apply(pd.to_numeric,errors='coerce').replace([np.inf,-np.inf],np.nan)
 Xs[k]=imp.transform(X)
ytr=dfs['train'].binary_label.to_numpy(); yv=dfs['validation'].binary_label.to_numpy(); yt=dfs['test'].binary_label.to_numpy()
models={'RandomForest':RandomForestClassifier(n_estimators=55,random_state=2030,n_jobs=-1),'ExtraTrees':ExtraTreesClassifier(n_estimators=55,random_state=2030,n_jobs=-1)}
res={}; preds={}
for name,m in models.items():
 t=time.time(); m.fit(Xt,ytr); pv=m.predict_proba(Xs['validation'])[:,1]; pt=m.predict_proba(Xs['test'])[:,1]; pred=(pt>=.5).astype(int)
 p,r,f,_=precision_recall_fscore_support(yt,pred,average='binary',zero_division=0)
 res[name]={'accuracy':accuracy_score(yt,pred),'balanced_accuracy':balanced_accuracy_score(yt,pred),'precision_attack':p,'recall_attack':r,'f1_attack':f,'macro_precision':precision_recall_fscore_support(yt,pred,average='macro',zero_division=0)[0],'macro_recall':precision_recall_fscore_support(yt,pred,average='macro',zero_division=0)[1],'macro_f1':precision_recall_fscore_support(yt,pred,average='macro',zero_division=0)[2],'roc_auc':roc_auc_score(yt,pt),'pr_auc':average_precision_score(yt,pt),'predicted_attack':int(pred.sum()),'actual_attack':int(yt.sum()),'elapsed_sec':time.time()-t}
 preds[name]=pred
 print(name,res[name],confusion_matrix(yt,pred).tolist())
# val-based equal model ensemble (not validation-weighted; transparent average probabilities)
ensprob=np.mean([models[n].predict_proba(Xs['test'])[:,1] for n in models],axis=0); enspred=(ensprob>=.5).astype(int)
p,r,f,_=precision_recall_fscore_support(yt,enspred,average='binary',zero_division=0)
res['EqualProbabilityEnsemble']={'accuracy':accuracy_score(yt,enspred),'balanced_accuracy':balanced_accuracy_score(yt,enspred),'precision_attack':p,'recall_attack':r,'f1_attack':f,'macro_precision':precision_recall_fscore_support(yt,enspred,average='macro',zero_division=0)[0],'macro_recall':precision_recall_fscore_support(yt,enspred,average='macro',zero_division=0)[1],'macro_f1':precision_recall_fscore_support(yt,enspred,average='macro',zero_division=0)[2],'roc_auc':roc_auc_score(yt,ensprob),'pr_auc':average_precision_score(yt,ensprob),'predicted_attack':int(enspred.sum()),'actual_attack':int(yt.sum())}
print('FEATURES',len(features),features)
print('CLASS_COUNTS', {k:dfs[k].binary_label.value_counts().to_dict() for k in dfs})
print('LABELS', {k:dfs[k].Label.value_counts().to_dict() for k in dfs})
print('ENSEMBLE',res['EqualProbabilityEnsemble'],confusion_matrix(yt,enspred).tolist())
os.makedirs('/mnt/data/Paper2_CaptureDay_Fix',exist_ok=True)
json.dump({'seed':2030,'chunk_size':100000,'sample_fraction':.03,'feature_count':len(features),'features':features,'class_counts':{k:dfs[k].binary_label.value_counts().to_dict() for k in dfs},'label_counts':{k:dfs[k].Label.value_counts().to_dict() for k in dfs},'metrics':res,'confusion_matrices':{n:confusion_matrix(yt,p).tolist() for n,p in {**preds,'EqualProbabilityEnsemble':enspred}.items()}},open('/mnt/data/Paper2_CaptureDay_Fix/results.json','w'),indent=2)
pd.DataFrame([{'model':k,**v} for k,v in res.items()]).to_csv('/mnt/data/Paper2_CaptureDay_Fix/metrics.csv',index=False)
for n,pred in {**preds,'EqualProbabilityEnsemble':enspred}.items():
 pd.DataFrame(confusion_matrix(yt,pred),index=['Actual_BENIGN','Actual_ATTACK'],columns=['Pred_BENIGN','Pred_ATTACK']).to_csv(f'/mnt/data/Paper2_CaptureDay_Fix/confusion_{n}.csv')
 pd.DataFrame(classification_report(yt,pred,target_names=['BENIGN','ATTACK'],output_dict=True,zero_division=0)).T.to_csv(f'/mnt/data/Paper2_CaptureDay_Fix/classification_{n}.csv')
