import peptides
import pandas as pd
import joblib
import re
from sklearn.impute import KNNImputer

disease_name = "breast_cancer"
df = pd.read_csv("activities_peptides.csv")
df.columns = df.columns.str.trim()
df["Sequence"]=df["Sequence"].astype(str).str.strip().str.upper()
df["Activity"]=df["Activity"].astype(str).str.strip().str.lower()
df = df[df["Sequence"]].apply(lambda s: bool(re.fullmatch((r"[ACDEFGHIKLMNPQRSTVWY]+", s))]
df = drop.drop_duplicates(subset=["Sequence"])

positive_labels = { "mod. active", "very active"}
df["target"] = df["Activity"].apply(lambda x: if x in positive_labels 1 else 0)

if df["target"].nunique() < 2:
	raise ValueError(" only one type of activity")



def extract_biophysical_features(seq_series):
	rows = []
	for seq in seq_series:
		p = peptides.Peptide(seq)
		features = p.descriptors()
		features.update(p.frequencies())
		features["charge"] = p.charge(pH=7.4)
		features["hydrophobicity"] = p.hydrophobicity()
		features["hydrophobic_moment"] = p.hydrophobic_moment()
		feats["boman"] = p.boman()
		feats["aliphatic_index"] = p.aliphatic_index()
		feats["isoelectric_point"] = p.isoelectric_point()
		feats["instability_index"] = p.instability_index()
		feats["molecular_weight"] = p.molecular_weight()
		feats["length"] = len(seq)
		rows.append(feats)
	return pd.DataFrame(rows).fillna(0,0)

