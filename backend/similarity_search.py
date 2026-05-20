from sklearn.neighbors import NearestNeighbors
import pandas as pd
import os

# Get the directory of the current script
script_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(script_dir)

df = pd.read_csv(os.path.join(project_root, "data", "rtl_verification_dataset.csv"))

features = df.select_dtypes(include=["int64","float64"])

nn = NearestNeighbors(n_neighbors=5)

nn.fit(features)

def find_similar_runs(index):

    query = features.iloc[[index]]

    distances,indices = nn.kneighbors(query)

    return df.iloc[indices[0]]