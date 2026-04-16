import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier

# Load dataset (adjust path if needed)
df = pd.read_csv("../../dataset/heart.csv")

features = ['age', 'chol', 'trestbps', 'thalach', 'cp']
X = df[features]
y = df['target']

# Train model
model = RandomForestClassifier()
model.fit(X, y)

# SAVE model (IMPORTANT)
MODEL_PATH = "heart_model.pkl"
joblib.dump(model, MODEL_PATH)

print("Model trained and saved successfully!")