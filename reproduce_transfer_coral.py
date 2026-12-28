#!/usr/bin/env python3
"""
Independent reconstruction of XH-Cyber CIC-IDS2017 -> UNSW-NB15 transfer
and CORAL evaluation. This is NOT the unavailable original experiment script.

Run:
  python reproduce_transfer_coral.py --cic MachineLearningCSV.zip \
      --unsw-dir . --out transfer_coral_results
"""
import argparse, hashlib, json, os, platform, zipfile
from pathlib import Path
import numpy as np
import pandas as pd
import sklearn
from scipy.stats import ks_2samp
from sklearn.model_selection import train_test_split
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier, ExtraTreesClassifier
from sklearn.metrics import (accuracy_score, balanced_accuracy_score, f1_score,
    precision_score, recall_score, roc_auc_score, confusion_matrix,
    classification_report, roc_curve)

SEED=2031
FRAC=.005
CHUNK=100_000
FEATURES=["dur","dsport","Spkts","Dpkts","sbytes","dbytes"]
UNSW_COLUMNS=[
"srcip","sport","dstip","dsport","proto","state","dur","sbytes","dbytes",
"sttl","dttl","sloss","dloss","service","Sload","Dload","Spkts","Dpkts",
"swin","dwin","stcpb","dtcpb","smeansz","dmeansz","trans_depth","res_bdy_len",
"Sjit","Djit","Stime","Ltime","Sintpkt","Dintpkt","tcprtt","synack","ackdat",
"is_sm_ips_ports","ct_state_ttl","ct_flw_http_mthd","is_ftp_login","ct_ftp_cmd",
"ct_srv_src","ct_srv_dst","ct_dst_ltm","ct_src_ltm","ct_src_dport_ltm",
"ct_dst_sport_ltm","ct_dst_src_ltm","attack_cat","label"]

def sha256(path):
    h=hashlib.sha256()
    with open(path,"rb") as f:
        for b in iter(lambda:f.read(8*1024*1024),b""): h.update(b)
    return {"bytes":os.path.getsize(path),"sha256":h.hexdigest()}

def log_clean(frame):
    x=frame[FEATURES].astype(float).replace([np.inf,-np.inf],np.nan)
    return np.log1p(x.clip(lower=0))

def sym_power(matrix,power,eps=1e-5):
    vals,vecs=np.linalg.eigh((matrix+matrix.T)/2)
    vals=np.maximum(vals,eps)
    return (vecs*(vals**power))@vecs.T

def metrics(y,pred,prob):
    return {
      "accuracy":accuracy_score(y,pred),
      "balanced_accuracy":balanced_accuracy_score(y,pred),
      "macro_f1":f1_score(y,pred,average="macro"),
      "attack_precision":precision_score(y,pred,zero_division=0),
      "attack_recall":recall_score(y,pred,zero_division=0),
      "attack_f1":f1_score(y,pred,zero_division=0),
      "roc_auc":roc_auc_score(y,prob)
    }

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--cic",default="MachineLearningCSV.zip")
    ap.add_argument("--unsw-dir",default=".")
    ap.add_argument("--out",default="transfer_coral_results")
    a=ap.parse_args()
    out=Path(a.out); out.mkdir(parents=True,exist_ok=True)

    # CIC source: uniform 0.5% sample from every 100k-row chunk.
    cic_parts=[]; cic_chunks=0
    cic_keep=["Flow Duration","Destination Port","Total Fwd Packets",
      "Total Backward Packets","Total Length of Fwd Packets",
      "Total Length of Bwd Packets","Label"]
    with zipfile.ZipFile(a.cic) as z:
      csvs=[n for n in z.namelist() if n.lower().endswith(".csv")]
      for name in csvs:
        with z.open(name) as stream:
          for ch in pd.read_csv(stream,chunksize=CHUNK,low_memory=False):
            ch.columns=[str(c).strip() for c in ch.columns]
            ch=ch[cic_keep].sample(frac=FRAC,random_state=SEED)
            cic_parts.append(ch); cic_chunks+=1
    cic=pd.concat(cic_parts,ignore_index=True)
    cic["Label"]=cic["Label"].astype(str).str.strip().str.upper().ne("BENIGN").astype(int)
    cic=cic.rename(columns={"Flow Duration":"dur","Destination Port":"dsport",
      "Total Fwd Packets":"Spkts","Total Backward Packets":"Dpkts",
      "Total Length of Fwd Packets":"sbytes","Total Length of Bwd Packets":"dbytes"})
    cic["dur"]=pd.to_numeric(cic["dur"],errors="coerce")/1_000_000
    for f in FEATURES: cic[f]=pd.to_numeric(cic[f],errors="coerce")
    cic=cic.replace([np.inf,-np.inf],np.nan)

    # UNSW: official 49-field positional layout; direct 0.5% uniform row sample.
    unsw_parts=[]; unsw_chunks=0
    for i in range(1,5):
      p=Path(a.unsw_dir)/f"UNSW-NB15_{i}.csv"
      for ch in pd.read_csv(p,header=None,names=UNSW_COLUMNS,
                            chunksize=CHUNK,low_memory=False):
        unsw_parts.append(ch.sample(frac=FRAC,random_state=SEED)); unsw_chunks+=1
    unsw=pd.concat(unsw_parts,ignore_index=True)
    unsw=unsw[FEATURES+["label"]].copy()
    unsw["label"]=pd.to_numeric(unsw["label"],errors="coerce")
    for f in FEATURES: unsw[f]=pd.to_numeric(unsw[f],errors="coerce")
    unsw=unsw.dropna(subset=["label"])
    unsw=unsw[unsw["label"].isin([0,1])].replace([np.inf,-np.inf],np.nan)
    y_target=unsw["label"].astype(int).to_numpy()

    # Source-only split and preprocessing.
    X_source=cic[FEATURES]; y_source=cic["Label"].astype(int).to_numpy()
    X_train,X_val,y_train,y_val=train_test_split(
      X_source,y_source,test_size=.20,random_state=SEED,stratify=y_source)
    Xtr0=log_clean(X_train); Xval0=log_clean(X_val); Xtgt0=log_clean(unsw)
    imp=SimpleImputer(strategy="median")
    Xtr=imp.fit_transform(Xtr0); Xval=imp.transform(Xval0); Xtgt=imp.transform(Xtgt0)
    scaler=StandardScaler()
    Xtr=scaler.fit_transform(Xtr); Xval=scaler.transform(Xval); Xtgt=scaler.transform(Xtgt)

    # CORAL target-to-source alignment uses only unlabeled target features.
    mu_s=Xtr.mean(axis=0); mu_t=Xtgt.mean(axis=0)
    Cs=np.cov(Xtr,rowvar=False)+1e-5*np.eye(Xtr.shape[1])
    Ct=np.cov(Xtgt,rowvar=False)+1e-5*np.eye(Xtgt.shape[1])
    Xtgt_coral=(Xtgt-mu_t)@sym_power(Ct,-.5)@sym_power(Cs,.5)+mu_s

    models={
      "RandomForest":RandomForestClassifier(n_estimators=100,min_samples_leaf=2,
        class_weight="balanced_subsample",n_jobs=-1,random_state=SEED),
      "ExtraTrees":ExtraTreesClassifier(n_estimators=100,min_samples_leaf=2,
        class_weight="balanced",n_jobs=-1,random_state=SEED)}
    rows=[]; thresholds={}; threshold_rows=[]; ks_rows=[]
    for f in FEATURES:
      s=log_clean(X_train)[f].dropna(); t=log_clean(unsw)[f].dropna()
      ks_rows.append({"feature":f,"source_median_log1p":s.median(),
        "target_median_log1p":t.median(),"ks_statistic":ks_2samp(s,t).statistic})
    pd.DataFrame(ks_rows).to_csv(out/"feature_shift_KS.csv",index=False)

    for name,model in models.items():
      model.fit(Xtr,y_train)
      pval=model.predict_proba(Xval)[:,1]
      fpr,tpr,th=roc_curve(y_val,pval); ba=(tpr+1-fpr)/2
      best=np.nanmax(ba); threshold=float(np.max(th[np.isclose(ba,best)]))
      thresholds[name]=threshold
      for treatment,Xtest in [("SourceOnly",Xtgt),("CORAL",Xtgt_coral)]:
        prob=model.predict_proba(Xtest)[:,1]
        pred=(prob>=threshold).astype(int)
        rows.append({"model":name,"treatment":treatment,"source_validation_threshold":threshold,
          **metrics(y_target,pred,prob),"target_rows":len(y_target)})
        pd.DataFrame(classification_report(y_target,pred,labels=[0,1],
          target_names=["BENIGN","ATTACK"],output_dict=True,zero_division=0)).T.to_csv(
          out/f"{name}_{treatment}_classification_report.csv")
        pd.DataFrame(confusion_matrix(y_target,pred,labels=[0,1]),
          index=["actual_BENIGN","actual_ATTACK"],
          columns=["pred_BENIGN","pred_ATTACK"]).to_csv(
          out/f"{name}_{treatment}_confusion_matrix.csv")
        pd.DataFrame({"actual":y_target,"predicted":pred,"attack_probability":prob}).to_csv(
          out/f"{name}_{treatment}_predictions.csv",index=False)
      prob=model.predict_proba(Xtgt)[:,1]
      for threshold in [0.10,0.25,0.50,0.75,0.90,threshold]:
        pred=(prob>=threshold).astype(int)
        threshold_rows.append({"model":name,"threshold":threshold,**metrics(y_target,pred,prob)})
    pd.DataFrame(rows).to_csv(out/"source_only_vs_CORAL_metrics.csv",index=False)
    pd.DataFrame(threshold_rows).to_csv(out/"source_only_threshold_sensitivity.csv",index=False)

    input_paths=[Path(a.cic)]+[Path(a.unsw_dir)/f"UNSW-NB15_{i}.csv" for i in range(1,5)]
    metadata={
      "seed":SEED,"sample_fraction_per_100k_chunk":FRAC,"chunk_size":CHUNK,
      "cic_rows":len(cic),"cic_chunks":cic_chunks,"unsw_rows":len(unsw),
      "unsw_chunks":unsw_chunks,"unsw_label_counts":pd.Series(y_target).value_counts().to_dict(),
      "source_train_rows":len(X_train),"source_validation_rows":len(X_val),
      "features":FEATURES,"unsw_schema_columns":len(UNSW_COLUMNS),
      "preprocessing":"clip negatives to zero; log1p; median imputation and StandardScaler fitted on CIC training only",
      "split":"CIC stratified 80/20; random_state=2031",
      "models":"RF 100 trees, min_samples_leaf=2, class_weight=balanced_subsample; ET 100 trees, min_samples_leaf=2, class_weight=balanced; random_state=2031",
      "threshold":"maximize balanced accuracy on CIC validation only; unchanged on UNSW",
      "coral":"unlabeled target centered and whitened by regularized target covariance inverse square root, then recolored by source-training covariance square root and shifted to source mean",
      "thresholds":thresholds,"input_hashes":{p.name:sha256(p) for p in input_paths},
      "caveat":"Independent reconstruction, not bit-for-bit reproduction. Original CORAL code and original estimator configuration were not recovered. Feature correspondences are approximate; single sample/seed only.",
      "python":platform.python_version(),"numpy":np.__version__,"pandas":pd.__version__,"scikit_learn":sklearn.__version__}
    (out/"run_metadata.json").write_text(json.dumps(metadata,indent=2))
    print(pd.DataFrame(rows).to_string(index=False))
if __name__=="__main__": main()
