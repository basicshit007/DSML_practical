import pandas as pd
import math

df = pd.read_csv('./Lipstick.csv')

# Remove ID column ONLY if it exists
df=df.drop(columns=['Id'])

print("Columns after removing ID (if present):")
print(df.columns)

# ---------------- ENTROPY FUNCTION ----------------
def entropy(column):
    values = column.unique()
    ent = 0
    for v in values:
        p = len(column[column == v]) / len(column)
        ent += -p * math.log2(p)
    return ent

# ---------------- INFORMATION GAIN ----------------
def information_gain(data, attribute, target):
    total_entropy = entropy(data[target])
    values = data[attribute].unique()
    weighted_entropy = 0
    
    for v in values:
        subset = data[data[attribute] == v]
        p = len(subset) / len(data)
        weighted_entropy += p * entropy(subset[target])
    
    return total_entropy - weighted_entropy

target = "Buys"
attributes = [col for col in df.columns if col != target]

ig_values = {}

print("\nInformation Gain for each attribute:")
for attr in attributes:
    ig = information_gain(df, attr, target)
    ig_values[attr] = ig
    print(f"{attr}: {ig}")

root_node = max(ig_values, key=ig_values.get)
print("\nRoot Node of Decision Tree:", root_node)
