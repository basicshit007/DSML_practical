import math

points = {
    "P1": (0.1, 0.6),
    "P2": (0.15, 0.71),
    "P3": (0.08, 0.9),
    "P4": (0.16, 0.85),
    "P5": (0.2, 0.3),
    "P6": (0.25, 0.5),
    "P7": (0.24, 0.1),
    "P8": (0.3, 0.2)
}

#initial centroids
m1=points["P1"]
m2=points["P8"]

def euclidean_distance(a,b):
    return math.sqrt((a[0]-b[0])**2+ (a[1]-b[1])**2)

C1=[]
C2=[]

for name ,p in points.items():
    d1=euclidean_distance(p,m1)
    d2=euclidean_distance(p,m2)
    
    if d1<d2:
        C1.append(name)
        
    else:
        C2.append(name)
        
print("Cluster 1:", C1)
print("Cluster 2:", C2)

p6_cluster= "Cluster 1" if "P6" in C1 else "Cluster 2"
print("P6 belongs to:", p6_cluster)
print('\n')
print("population around cluster 2 is:", len(C2))



# Calculate new centroids


def calculate_centroid(cluster):
    x_sum= sum(points[name][0] for name in cluster)
    y_sum= sum(points[name][1] for name in cluster)
    
    n= len(cluster)
    return (x_sum/n, y_sum/n)

new_m1= calculate_centroid(C1)
new_m2= calculate_centroid(C2)

print("New Centroid for Cluster 1:", new_m1)
print("New Centroid for Cluster 2:", new_m2)
