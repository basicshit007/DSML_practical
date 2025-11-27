import pandas as pd
import numpy as np

# -------------------------------
# 1. Load IRIS Dataset
# -------------------------------
df = pd.read_csv("./IRIS.csv")

# Use only numeric columns (first 4 columns)
data = df.iloc[:, :4].values

# -------------------------------
# 2. K-Means Parameters
# -------------------------------
k = 3
iterations = 10

# Randomly choose 3 data points as initial centroids
np.random.seed(42)  # for same result every time
random_indices = np.random.choice(len(data), k, replace=False)
centroids = data[random_indices]

print("Initial Centroids:\n", centroids, "\n")
# -------------------------------
# 3. Euclidean Distance Function
# -------------------------------
def euclidean(a, b):
    return np.sqrt(np.sum((a - b)**2))

# -------------------------------
# 4. Run K-Means for 10 iterations
# -------------------------------
for it in range(iterations):
    clusters = [[] for _ in range(k)]
    
    # Assign each point to nearest centroid
    for point in data:
        distances = [euclidean(point, c) for c in centroids]
        cluster_index = np.argmin(distances)
        clusters[cluster_index].append(point)
    
    # Update centroids (mean of each cluster)
    new_centroids = []
    for cluster in clusters:
        cluster = np.array(cluster)
        if len(cluster) > 0:
            new_centroids.append(cluster.mean(axis=0))
        else:
            new_centroids.append(np.zeros(data.shape[1]))
    
    centroids = np.array(new_centroids)

# -------------------------------
# 5. Print Final Centers
# -------------------------------
print("Final Cluster Means after 10 Iterations:\n")
for i, c in enumerate(centroids):
    print(f"Cluster {i+1} Mean:", c)
