import pandas as pd
from sklearn.ensemble import RandomForestClassifier

# Load dataset
df = pd.read_csv("student_data.csv")

# Features (inputs)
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

# Target (output)
y = df["Grade"]

# Create model
model = RandomForestClassifier(random_state=42)

# Train model
model.fit(X, y)

print("Model trained successfully!")

# Test with a new student
new_student = [[95, 85, 80, 90, 88, 82]]

prediction = model.predict(new_student)

print("Predicted Grade:", prediction[0])