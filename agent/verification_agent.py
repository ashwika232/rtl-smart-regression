import pandas as pd
import sys
import os

# Add parent directory to path to enable imports from backend modules
script_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(script_dir)
sys.path.insert(0, project_root)

from backend.predict_failure import predict_failure
from backend.similarity_search import find_similar_runs
from backend.regression_planner import smart_regression_plan

df = pd.read_csv(os.path.join(project_root, "data", "rtl_verification_dataset.csv"))

def verification_agent(index):

    print("===== AI Verification Assistant =====")

    row = df.iloc[[index]]

    prob = predict_failure(row)[0]

    print("\nFailure Probability:", round(prob,3))

    print("\nSimilar Failures")

    print(find_similar_runs(index)[["module","test_name"]])

    print("\nSuggested Regression Tests")

    tests,_ = smart_regression_plan(df,200)

    print(tests[:5])
    
   