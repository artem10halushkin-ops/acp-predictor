import peptides
import pandas as pd
import joblib
import re
from sklearn.impute import KNNImputer
from features import extract_biophysical_features
from sklearn.pipeline import Pipeline


def load_and_clean(source:str)-> pd.DataFrame:
	disease_name = "breast_cancer"
	df = pd.read_csv("activities_peptides.csv")
	df.columns = df.columns.str.trim()
	df["Sequence"]=df["Sequence"].astype(str).str.strip().str.upper()
	df["Activity"]=df["Activity"].astype(str).str.strip().str.lower()
	df = df[ df["Sequence"]].apply(lambda s: bool(re.fullmatch((r"[ACDEFGHIKLMNPQRSTVWY]+", s))))
	df = drop.drop_duplicates(subset=["Sequence"])

	positive_labels = { "mod. active", "very active"}
	df["target"] = df["Activity"].apply(lambda x: 1 if x in positive_labels else 0 )

	if df["target"].nunique() < 2:
		raise ValueError(" only one type of activity")
	return df


def build_pipeline() -> Pipeline:
	return Pipeline( [ ("extract", FunctionTransformer(extract_biophysical_features) ),
	 						("imputer", SimpleImputer(strategy="median") ),
	 						 ("scaler", StandardScaler()),
	 						 ("clf", RandomForestClassifier(n_estimators=300, class_weight="balanced", random_state=42))])

if __name__ == "__main__":


	url = "http://localhost:8080/api/data/download/"
	db = load_and_clean(url)
	if db == None:
		raise ValueError("Database session is None")

	X = df["Sequence"]
	y = df["target"]

	pipeline = build_pipeline()
	cv = StratifiedKFold(n_splits=4, shuffle=True, random_state=42)
	y_probs = cross_val_predict(pipeline, X, y, cv=cv, method="predict_proba")[:, 1]
	y_preds = (y_probs >= 0.6).astype(int)

	pipeline.fit(X, y)
	joblib.dump(pipeline, "models/acp_model.joblib")


