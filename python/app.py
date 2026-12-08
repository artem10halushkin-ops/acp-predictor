import os
import requests
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from predictor import PeptidePredictor

app = FastAPI(title="ACP Peptide Predictor")
predictor = PeptidePredictor(model_path="models/acp_model.joblib", threshold=0.6)

JAVA_BACKEND_URL = os.getenv("JAVA_BACKEND_URL", "http://localhost:8080")


class PredictRequest(BaseModel):
    sequences: list[str] = Field(..., min_length=1, examples=[["AAWKWAWAKKWAKAK", "FLAKFLK"]])
    sync_with_java: bool = False


	@app.get("/health")
	def health():
		return {"status": "ok"}


	@app.post("/predict")
	def predict(req: PredictRequest):
		predictions = predictor.predict_batch(req.sequences)
		active_only = [item["sequence"] for item in predictions if item["is_active"]]


		if req.sync_with_java and active_only:
			try:
				resp = requests.post(
					f"{JAVA_BACKEND_URL}/api/results/upload",
					json=active_only,
					timeout=5,
				)
				resp.raise_for_status()
			except requests.RequestException as e:
				raise HTTPException(status_code=502, detail=f"Backend failure: {e}")

		return {
			"total": len(predictions),
			"active_count": len(active_only),
			"results": predictions,
		}