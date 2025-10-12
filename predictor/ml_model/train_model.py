import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, accuracy_score
import joblib

# Load dataset
df = pd.read_csv(r"C:\Users\msi vishnu\Downloads\Sleep_health_and_lifestyle_dataset.csv")

# Data preprocessing
df = df.drop(columns=["Person ID", "Occupation", "Blood Pressure"])

# Handle missing values
df["Gender"] = df["Gender"].map({"Male": 0, "Female": 1})

# Map categorical variables to numerical values
bmi_map = {"Normal": 0, "Overweight": 1, "Obese": 2}
df["BMI Category"] = df["BMI Category"].map(bmi_map)

# Features (X) and Target (y)
X = df[[
    "Sleep Duration",
    "Physical Activity Level",
    "Stress Level",
    "BMI Category",
    "Heart Rate",
    "Daily Steps",
    "Age",
    "Gender"
]]
y = df["Quality of Sleep"]

# Train/test split
X_train, X_test, y_train, y_test = train_test_split(X, y,test_size=0.2,random_state=42)

# Train model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Evaluate model
y_pred = model.predict(X_test)

# Print evaluation metrics
print("Accuracy:", accuracy_score(y_test, y_pred))
print(classification_report(y_test, y_pred))

# Save the trained model
joblib.dump(model, "sleep_model.pkl")