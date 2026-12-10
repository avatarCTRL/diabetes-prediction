import pandas as pd
import joblib
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

df =pd.read_csv("data/diabetes-data.csv").dropna()
X = df.drop("Outcome", axis=1)
y = df["Outcome"]

model = make_pipeline(StandardScaler(),LogisticRegression(max_iter=1000)).fit(X,y)

joblib.dump(model,"model.joblib")
print("Accuracy:", model.score(X, y))