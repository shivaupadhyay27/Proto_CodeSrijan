import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import joblib

# Load dataset
df = pd.read_csv("diabetes.csv")

# Replace 0 with NaN (important for medical data)
cols = ['Glucose','BloodPressure','SkinThickness','Insulin','BMI']
df[cols] = df[cols].replace(0, pd.NA)

# Fill missing with mean
df.fillna(df.mean(), inplace=True)

# Features & Target (FULL DATA)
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

# Save everything
joblib.dump((model, X.columns.tolist(), feature_means), "model.pkl")

print("✅ Model ready!")