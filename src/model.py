import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
import joblib
import os

# Ensure model folder exists
os.makedirs("models", exist_ok=True)

# Load dataset
df = pd.read_csv("data/employee_data.csv")

print("Dataset loaded successfully")

# Encode target
le = LabelEncoder()
df["Performance"] = le.fit_transform(df["Performance"])

# Features & target
X = df.drop("Performance", axis=1)
y = df["Performance"]

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Model training
model = RandomForestClassifier(n_estimators=200, random_state=42)
model.fit(X_train, y_train)

# Accuracy
accuracy = model.score(X_test, y_test)
print("Model Accuracy:", accuracy)

# Save model
joblib.dump(model, "models/model.pkl")
joblib.dump(le, "models/encoder.pkl")

print("✅ Model saved successfully in models/")