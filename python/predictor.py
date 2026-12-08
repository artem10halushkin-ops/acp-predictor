import re
from pathlib import Path
import joblib
import pandas as pd

VALID_AA_PATTERN = re.compile(r"^[ACDEFGHIKLMNPQRSTVWY]+$")


class PeptidePredictor:
    def __init__(self, model_path: str = "models/acp_model.joblib", threshold: float = 0.6):
        path = Path(model_path)
        if not path.exists():
            raise FileNotFoundError(f"File not found: {path.resolve()}")
        self.model = joblib.load(path)
        self.threshold = threshold

    def predict_batch(self, sequences: list[str]) -> list[dict]:
        results = []
        valid_seqs = []


        for raw_seq in sequences:
            seq = str(raw_seq).strip().upper()
            if not seq or not VALID_AA_PATTERN.fullmatch(seq):
                results.append({
                    "sequence": raw_seq,
                    "valid": False,
                    "error": "Only 20 AAs are allowed",
                    "probability": None,
                    "is_active": False,
                })
            else:
                valid_seqs.append(seq)


        if valid_seqs:
            probs = self.model.predict_proba(pd.Series(valid_seqs))[:, 1]
            for seq, prob in zip(valid_seqs, probs):
                prob_rounded = round(float(prob), 4)
                results.append({
                    "sequence": seq,
                    "valid": True,
                    "error": None,
                    "probability": prob_rounded,
                    "is_active": prob_rounded >= self.threshold,
                })


        results.sort(key=lambda x: (x["valid"], x["probability"] or -1.0), reverse=True)
        return results