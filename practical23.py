import pandas as pd
import math

# Creating the dataset manually (copied from the image)
data = {
    "Age": ["Young","Young","Middle","Old","Old","Old","Middle","Young","Young","Old","Young","Middle","Middle","Old"],
    "Income": ["High","High","High","Medium","Low","Low","Low","Medium","Low","Medium","Medium","Medium","High","Medium"],
    "Married": ["No","No","No","No","Yes","Yes","Yes","No","Yes","Yes","Yes","No","Yes","No"],
    "Health": ["Fair","Good","Fair","Fair","Fair","Good","Good","Fair","Fair","Fair","Good","Good","Fair","Good"],
    "Class": ["No","No","Yes","Yes","No","No","Yes","No","Yes","Yes","Yes","Yes","Yes","No"]
}

df = pd.DataFrame(data)

# Standardize case (Young and young in image)
df["Age"] = df["Age"].str.capitalize()
df.head()
print("\n\n")

freq_Age = df['Age'].value_counts()
print("--- Frequency Distribution for Age ---")
print(freq_Age)

def entropy(column):
    values=column.unique()
    entr=0
    
    for v in values:
        p=len(column[column==v])/len(column)
        entr+= -p*math.log2(p)
        
    return entr

def information_gain(data, attribute, target):
    total_entropy = entropy(data[target])
    values = data[attribute].unique()
    weighted_entropy = 0
    
    for v in values:
        subset = data[data[attribute] == v]
        p = len(subset) / len(data)
        weighted_entropy += p * entropy(subset[target])
    
    return total_entropy - weighted_entropy

IG_Age= information_gain(df,'Age','Class')
print("Information Gain when splitting on Age:", IG_Age)