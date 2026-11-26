import peptides
import pandas as pd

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
