import math

points = {
    "p1":[2,10],
    "p2":[2,5],
    "p3":[8,4],
    "p4":[5,8],
    "p5":[7,5],
    "p6":[6,4],
    "p7":[1,2],
    "p8":[4,9]
}

#initial centroids
m1=points['p1']
m2=points['p4']
m3=points['p7']

def dist(a,b):
    return math.sqrt((a[0]-b[0])**2 + (a[1]-b[1])**2)

C1=[]
C2=[]
C3=[]

for name ,p in points.items():
    d1=dist(p,m1)
    d2=dist(p,m2)
    d3=dist(p,m3)
    
    d_min= min(d1,d2,d3)
    if d_min==d1:
        C1.append(name)
        
    elif d_min==d2:
        C2.append(name)
        
    else:
        C3.append(name)
        
print("Cluster 1:", C1)
print("Cluster 2:", C2)
print("Cluster 3:", C3)

p6_cluster= "Cluster 1" if "p6" in C1 else "Cluster 2" if "p6" in C2 else "Cluster 3"
print("P6 belongs to:", p6_cluster)

print("population of cluster 3 is: ", len(C3))

def calculate_centroid(cluster):
    x_sum=sum(points[name][0] for name in cluster)
    y_sum=sum(points[name][1] for name in cluster)
    n=len(cluster)
    return (x_sum/n , y_sum/n)

new_m1= calculate_centroid(C1)
new_m2= calculate_centroid(C2)
new_m3= calculate_centroid(C3)

print("New Centroid for Cluster 1:", new_m1)
print("New Centroid for Cluster 2:", new_m2)
print("New Centroid for Cluster 3:", new_m3)


