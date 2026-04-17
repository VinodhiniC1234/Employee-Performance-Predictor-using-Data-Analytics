import joblib
import pandas as pd

model = joblib.load("models/model.pkl")
encoder = joblib.load("models/encoder.pkl")

print("\n🚀 Employee Performance Predictor")
print("----------------------------------")

age = int(input("Age: "))
exp = int(input("Experience: "))
salary = int(input("Salary: "))
training = int(input("Training Hours: "))
attendance = int(input("Attendance: "))
work_hours = int(input("Work Hours: "))

# ✅ IMPORTANT FIX: use DataFrame with feature names
input_data = pd.DataFrame([[
    age, exp, salary, training, attendance, work_hours
]], columns=[
    "Age", "Experience", "Salary",
    "Training_Hours", "Attendance", "Work_Hours"
])

prediction = model.predict(input_data)
result = encoder.inverse_transform(prediction)

print("\n🎯 Predicted Performance:", result[0])