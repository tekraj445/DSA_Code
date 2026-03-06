import heapq
import math

def safest_path(graph, start):

    pq = []
    heapq.heappush(pq, (0, start))

    dist = {node: float('inf') for node in graph}
    dist[start] = 0

    while pq:
        current_dist, u = heapq.heappop(pq)

        for v, prob in graph[u]:

            weight = -math.log(prob)

            if dist[v] > dist[u] + weight:
                dist[v] = dist[u] + weight
                heapq.heappush(pq, (dist[v], v))

    return dist