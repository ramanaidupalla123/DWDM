import random 
import math
data =[
    [1.0,2.0],
    [1.5,1.8],
    [5.0,8.0],
    [8.0,8.0],
    [1.0,0.6],
    [9.0,11.0],
    [8.5,9.5],
    [0.5,1.5],
    ]
k=2
centroids=random.sample(data,k)
def distance(a,b):
    return math.sqrt((a[0]-b[0])**2 + (a[1]-b[1])**2)
    
for _ in range(10):
    clusters = [[]for _ in range(k)]
    
    for point in data :
        distances = [distance(point,c)for c in centroids]
        near_index = distances.index(min(distances))
        clusters[near_index].append(point)
    
    new_centroid=[]
    for cluster in clusters :
        if cluster :
            x = sum(p[0] for p in cluster)/len(cluster)
            y = sum(p[1] for p in cluster)/len(cluster)
            new_centroid.append([x,y])
        else:
            new_centroid.append(random.choice(data))
    centroids = new_centroid
print("Final Cluster Centers")
for i in centroids:
    print(i)
print("\nClusters :")
for i,cluster in enumerate(clusters):
    print(f"Cluster {i+1}:{cluster}")
    
