import pandas as pd
import numpy as np
import random

# ------------------------------
# 1. Load IRIS dataset
# ------------------------------
df = pd.read_csv("./IRIS.csv")

# Use only numeric columns for K-means
X = df.iloc[:, 0:4].values   # SepalLength, SepalWidth, PetalLength, PetalWidth

k = 4   # Number of clusters
iterations = 10

# ------------------------------
# 2. Initialize random centroids
# ------------------------------
random_indices = random.sample(range(len(X)), k)
centroids = X[random_indices]

print("Initial Centroids:\n", centroids)

# ------------------------------
# Euclidean distance function
# ------------------------------
def euclidean(a, b):
    return np.sqrt(np.sum((a - b) ** 2))

# ------------------------------
# 3. Run K-Means for 10 iterations
# ------------------------------
for it in range(iterations):

    # Step A: Assign each point to nearest centroid
    clusters = [[] for _ in range(k)]

    for point in X:
        distances = [euclidean(point, c) for c in centroids]
        cluster_index = np.argmin(distances)
        clusters[cluster_index].append(point)

    # Step B: Update centroids (mean of each cluster)
    new_centroids = []
    for cluster in clusters:
        new_centroids.append(np.mean(cluster, axis=0))

    centroids = np.array(new_centroids)

    print(f"\nIteration {it+1} Completed")

# ------------------------------
# 4. Final cluster means
# ------------------------------
print("\nFINAL CLUSTER MEANS (Centroids):")
for i, c in enumerate(centroids):
    print(f"Cluster {i+1} Mean:", c)
