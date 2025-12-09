import numpy as np

def generate_uniform_instance(n, scale=1000):
    coords = np.random.uniform(0, scale, size=(n, 2))
    return coords

def generate_clustered_instance(n, k=3, scale=1000, sigma=40):
    centers = np.random.uniform(0, scale, size=(k, 2))
    coords = []
    for _ in range(n):
        c = centers[np.random.randint(0, k)]
        point = np.random.normal(c, sigma, size=2)
        coords.append(point)
    return np.array(coords)

def euclidean_distance_matrix(coords):
    n = len(coords)
    dist = np.zeros((n, n))
    for i in range(n):
        for j in range(i+1, n):
            d = np.linalg.norm(coords[i]-coords[j])
            dist[i, j] = dist[j, i] = d
    return dist
