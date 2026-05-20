import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from xgboost import XGBClassifier
import os

# Get the directory of the current script
script_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(script_dir)

df = pd.read_csv(os.path.join(project_root, "data", "rtl_verification_dataset.csv"))

df["risk_score"] = (
    df["lines_modified"]*0.3 +
    df["prior_failures"]*2 +
    df["assertions_failed"]*3
)

# Store the target variable before preprocessing
y = df["result"]

# Apply one-hot encoding to all object dtype columns except result
df_model = df.copy()
object_cols = df_model.select_dtypes(include=['object']).columns.tolist()
if "result" in object_cols:
    object_cols.remove("result")

df_model = pd.get_dummies(df_model, columns=object_cols, drop_first=True)

X = df_model.drop("result", axis=1)

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = XGBClassifier()

model.fit(X_train,y_train)

joblib.dump({
    "model": model,
    "features": X.columns
}, os.path.join(project_root, "models", "rtl_failure_prediction_model.pkl"))

print("Model saved")