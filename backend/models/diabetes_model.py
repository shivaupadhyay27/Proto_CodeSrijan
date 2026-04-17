import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import joblib
import os

# Base directory (project root)
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../"))

# Dataset path
DATA_PATH = os.path.join(BASE_DIR, "dataset", "diabetes.csv")

# Load dataset
df = pd.read_csv(DATA_PATH)

# Replace 0 with NaN
cols = ['Glucose','BloodPressure','SkinThickness','Insulin','BMI']
df[cols] = df[cols].replace(0, pd.NA)

# Fill missing values
df.fillna(df.mean(), inplace=True)

# Features & Target
X = df.drop('Outcome', axis=1)
y = df['Outcome']

# Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Accuracy
print("Accuracy:", model.score(X_test, y_test))

# Save feature means
feature_means = X.mean().to_dict()

# Save model inside models folder
MODEL_PATH = os.path.join(os.path.dirname(__file__), "diabetes_model.pkl")

joblib.dump((model, X.columns.tolist(), feature_means), MODEL_PATH)

print("✅ Model ready at:", MODEL_PATH)