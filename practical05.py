import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.tree import DecisionTreeClassifier

# -----------------------
# 1. Load and clean data
# -----------------------
df = pd.read_csv('./Lipstick.csv')

# Drop ID column safely
df = df.drop(columns=[col for col in df.columns if col.lower() == "id"])

print(df.head(), "\n\n")

# -----------------------
# 2. Split into X and y
# -----------------------
X = df.drop(columns=['Buys'])
y = df['Buys']

# -----------------------------------------------
# 3. Encode all categorical columns using 
#    SEPARATE encoders for each column
# -----------------------------------------------
encoders = {}

for col in X.columns:
    le = LabelEncoder()
    X[col] = le.fit_transform(X[col])
    encoders[col] = le   # store encoder for each column

# Encode target
target_encoder = LabelEncoder()
y = target_encoder.fit_transform(y)

# -----------------------
# 4. Train Decision Tree
# -----------------------
model = DecisionTreeClassifier()
model.fit(X, y)

# -----------------------
# 5. Prepare Test Data
# -----------------------
test_data = pd.DataFrame({
    "Age": ["<21"],
    "Income": ["Low"],
    "Gender": ["Female"],
    "Ms": ["Married"]
})

# Encode using SAME encoders
for col in test_data.columns:
    test_data[col] = encoders[col].transform(test_data[col])

# -----------------------
# 6. Predict
# -----------------------
prediction = model.predict(test_data)
result = target_encoder.inverse_transform(prediction)[0]

print("Prediction for test data:", result)
