import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.tree import DecisionTreeClassifier

# Load dataset
df = pd.read_csv('./Lipstick.csv')

# Drop ID column if exists
df=df.drop(columns=['Id'])

print(df.head(), "\n\n")

# Split data
X = df.drop(columns=['Buys'])
y = df['Buys']

# Create label encoders for each column
encoders = {}
for col in X.columns:
    encoders[col] = LabelEncoder()
    X[col] = encoders[col].fit_transform(X[col])

# Encode target
target_encoder = LabelEncoder()
y = target_encoder.fit_transform(y)

# Train model
model = DecisionTreeClassifier()
model.fit(X, y)

# --- Test Data ---
test_data = pd.DataFrame({
    "Age": [">35"],
    "Income": ["Medium"],
    "Gender": ["Female"],
    "Ms": ["Married"]
})

# Apply SAME encoders to test data
for col in test_data.columns:
    test_data[col] = encoders[col].transform(test_data[col])

# Predict
prediction = model.predict(test_data)[0]
result = target_encoder.inverse_transform([prediction])[0]

print("Decision for test data:", result)
