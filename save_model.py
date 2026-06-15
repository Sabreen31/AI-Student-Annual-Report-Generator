import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib

df = pd.read_csv("student_data.csv")

X = df[
    [
        "Attendance",
        "Tamil",
        "English",
        "Maths",
        "Science",
        "Social"
    ]
]

y = df["Grade"]

model = RandomForestClassifier(random_state=42)

model.fit(X, y)

joblib.dump(model, "student_model.pkl")

print("Model saved successfully!")