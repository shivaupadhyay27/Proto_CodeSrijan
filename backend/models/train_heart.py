import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import os

# Get base project directory
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../"))

# Build dataset path
DATA_PATH = os.path.join(BASE_DIR, "dataset", "heart.csv")

# Load dataset
df = pd.read_csv(DATA_PATH)

features = ['age', 'chol', 'trestbps', 'thalach', 'cp']
X = df[features]
y = df['target']

# Train model
model = RandomForestClassifier(random_state=42)
model.fit(X, y)

# Save model in models folder
MODEL_PATH = os.path.join(os.path.dirname(__file__), "heart_model.pkl")
joblib.dump(model, MODEL_PATH)

print("Model trained and saved successfully!")