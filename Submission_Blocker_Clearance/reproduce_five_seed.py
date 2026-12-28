#!/usr/bin/env python3
"""
Independent reconstruction of the XH-Cyber five-seed CIC-IDS2017 protocol.
The supplied MachineLearningCSV.zip must be placed beside this script or supplied
with --archive. This is a reconstruction, not the unavailable original run script.
"""
import argparse, zipfile, hashlib, json, os, platform, time
from pathlib import Path
import numpy as np
import pandas as pd
import sklearn
from sklearn.model_selection import train_test_split
from sklearn.impute import SimpleImputer
from sklearn.ensemble import RandomForestClassifier, ExtraTreesClassifier
from sklearn.metrics import (accuracy_score, balanced_accuracy_score, f1_score,
    classification_report, confusion_matrix)

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--archive",default="MachineLearningCSV.zip")
    ap.add_argument("--out",default="xh_cyber_five_seed_results")
    args=ap.parse_args()
    archive=Path(args.archive); out=Path(args.out); out.mkdir(parents=True,exist_ok=True)
    seeds=[2026,2027,2028,2029,2030]
    zf=zipfile.ZipFile(archive)
    csvs=[n for n in zf.namelist() if n.lower().endswith(".csv")]
    samples={s:[] for s in seeds}; chunk_index=0
    for name in csvs:
        with zf.open(name) as stream:
            for chunk in pd.read_csv(stream,chunksize=250000,low_memory=False):
                chunk.columns=[str(c).strip() for c in chunk.columns]
                if "Label" not in chunk.columns: raise ValueError(f"Missing Label in {name}")
                chunk["Label"]=chunk["Label"].astype(str).str.strip()
                for seed in seeds:
                    samples[seed].append(chunk.sample(frac=.015,random_state=seed+1009*chunk_index))
                chunk_index+=1
    frames={s:pd.concat(samples[s],ignore_index=True) for s in seeds}
    eligible=[]
    for s,fr in frames.items():
        counts=fr["Label"].value_counts()
        eligible.append(set(counts[counts>=10].index))
    common=sorted(set.intersection(*eligible))
    if not common: raise RuntimeError("No common eligible labels")
    metrics=[]; per_class=[]
    for seed,fr in frames.items():
        y=fr["Label"].astype(str).str.strip()
        X=fr.drop(columns=[c for c in ["Label","Flow ID","Source IP","Destination IP","Timestamp"] if c in fr.columns])
        X=X.select_dtypes(include=[np.number]).replace([np.inf,-np.inf],np.nan)
        X=X.loc[:,X.notna().any()]
        X=X.loc[:,X.nunique(dropna=True)>1]
        mask=y.isin(common); X=X.loc[mask].reset_index(drop=True); y=y.loc[mask].reset_index(drop=True)
        X_train,X_temp,y_train,y_temp=train_test_split(X,y,test_size=.4,random_state=seed,stratify=y)
        X_val,X_test,y_val,y_test=train_test_split(X_temp,y_temp,test_size=.5,random_state=seed+1,stratify=y_temp)
        imputer=SimpleImputer(strategy="median")
        X_train=imputer.fit_transform(X_train); X_val=imputer.transform(X_val); X_test=imputer.transform(X_test)
        models=[
            ("RandomForest",RandomForestClassifier(n_estimators=55,random_state=seed,n_jobs=1)),
            ("ExtraTrees",ExtraTreesClassifier(n_estimators=55,random_state=seed,n_jobs=1))]
        fitted=[]; val_scores=[]
        for name,model in models:
            model_start=time.perf_counter()
            model.fit(X_train,y_train); fitted.append((name,model))
            val_pred=model.predict(X_val)
            val_scores.append(f1_score(y_val,val_pred,average="macro",labels=common,zero_division=0))
            test_pred=model.predict(X_test)
            fit_seconds=time.perf_counter()-model_start
            metrics.append(dict(seed=seed,model=name,accuracy=accuracy_score(y_test,test_pred),
                balanced_accuracy=balanced_accuracy_score(y_test,test_pred),
                macro_f1=f1_score(y_test,test_pred,average="macro",labels=common,zero_division=0),
                weighted_f1=f1_score(y_test,test_pred,average="weighted",labels=common,zero_division=0),
                test_rows=len(y_test),features=X.shape[1],classes=len(common),
                fit_seconds=fit_seconds,weights=""))
            report=classification_report(y_test,test_pred,labels=common,output_dict=True,zero_division=0)
            for label in common: per_class.append(dict(seed=seed,model=name,**{"class":label},**report[label]))
            pd.DataFrame(confusion_matrix(y_test,test_pred,labels=common),index=common,columns=common).to_csv(out/f"confusion_matrix_{name}_seed_{seed}.csv")
        weights=np.asarray(val_scores,dtype=float); weights=weights/weights.sum()
        probabilities=sum(w*m.predict_proba(X_test) for w,(_,m) in zip(weights,fitted))
        ensemble_pred=fitted[0][1].classes_[np.argmax(probabilities,axis=1)]
        metrics.append(dict(seed=seed,model="ValidationWeightedSoftVoting",
            accuracy=accuracy_score(y_test,ensemble_pred),balanced_accuracy=balanced_accuracy_score(y_test,ensemble_pred),
            macro_f1=f1_score(y_test,ensemble_pred,average="macro",labels=common,zero_division=0),
            weighted_f1=f1_score(y_test,ensemble_pred,average="weighted",labels=common,zero_division=0),
            test_rows=len(y_test),features=X.shape[1],classes=len(common),fit_seconds=np.nan,
            weights=json.dumps(weights.tolist())))
        report=classification_report(y_test,ensemble_pred,labels=common,output_dict=True,zero_division=0)
        for label in common: per_class.append(dict(seed=seed,model="ValidationWeightedSoftVoting",**{"class":label},**report[label]))
        pd.DataFrame(confusion_matrix(y_test,ensemble_pred,labels=common),index=common,columns=common).to_csv(out/f"confusion_matrix_voting_seed_{seed}.csv")
        print(f"seed {seed} complete; test rows={len(y_test)}; features={X.shape[1]}",flush=True)
    metrics_df=pd.DataFrame(metrics); metrics_df.to_csv(out/"per_seed_metrics.csv",index=False)
    summary=metrics_df.groupby("model")[["accuracy","balanced_accuracy","macro_f1","weighted_f1"]].agg(["mean","std"])
    summary.to_csv(out/"five_seed_summary.csv")
    pc=pd.DataFrame(per_class); pc.to_csv(out/"per_class_metrics_all_models.csv",index=False)
    pc[pc.model=="RandomForest"].groupby("class")[["precision","recall","f1-score","support"]].agg(["mean","std"]).to_csv(out/"random_forest_per_class_summary.csv")
    h=hashlib.sha256(archive.read_bytes()).hexdigest()
    metadata=dict(archive=archive.name,archive_bytes=archive.stat().st_size,archive_sha256=h,
        seeds=seeds,csv_members=csvs,chunk_size=250000,sample_fraction=.015,
        sampling_random_state="seed + 1009 * zero-based global chunk index (continuous across CSV members)",
        chunks=chunk_index,common_eligible_labels=common,
        split="stratified random flow-level 60/20/20; first train_test_split test_size=.4 random_state=seed; second test_size=.5 random_state=seed+1",
        models="RandomForestClassifier and ExtraTreesClassifier, n_estimators=55, random_state=seed, n_jobs=1",
        voting="soft voting; normalized validation macro-F1 weights; test labels not used for weighting",
        predictors="numeric only; exclude Label, Flow ID, Source IP, Destination IP, Timestamp; remove all-missing and constant; infinities to missing",
        imputation="median fitted on training partition only",
        python=platform.python_version(),pandas=pd.__version__,scikit_learn=sklearn.__version__,numpy=np.__version__,
        limitation="The exact original split/model RNG settings and executable original script were not recovered. This is a transparent independent reconstruction using explicit split/model seeds, not bit-for-bit reproduction of the original reported runs.")
    (out/"run_metadata.json").write_text(json.dumps(metadata,indent=2),encoding="utf-8")
    print(summary.to_string())
if __name__=="__main__": main()
