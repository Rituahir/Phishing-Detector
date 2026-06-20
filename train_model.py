import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import joblib

# Load dataset
data = pd.read_csv("dataset/dataset.csv")

# Remove id column
data = data.drop(['id'], axis=1)

# Features and label
X = data.drop('Result', axis=1)
y = data['Result']

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = RandomForestClassifier(n_estimators=100)

model.fit(X_train, y_train)

# Save model
joblib.dump(model, "model/phishing_model.pkl")

print("Model trained successfully")