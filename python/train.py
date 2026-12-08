import peptides
import pandas as pd
import joblib
import re
from sklearn.impute import KNNImputer
from features import extract_biophysical_features


def load_and_clean(source:str)-> pd.DataFrame:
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
	return df


def build_pipeline() -> Pipeline:
	biophysics = Pipeline( [ ("extract", FunctionTransformer(extract_biophysical_features) ),
	 						("imputer", SimpleImputer(strategy="median") )])

	if __name__ = "main":


		url = "http://localhost:8080/api/data/download/"
		db = load_and_clean(url)
		if db == NULL:
			break

		X = df["Sequence"]
		y = df["target"]

		pipeline = build_pipeline()
        cv = StratifiedKFold(n_splits=4, shuffle=True, random_state=42)
        y_probs = cross_val_predict(pipeline, X, y, cv=cv, method="predict_proba")[:, 1]
        y_preds = (y_probs >= 0.6).astype(int)


