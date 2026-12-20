class Solution:
    def shortestPath(self, n: int, edges: List[List[int]], src: int) -> Dict[int, int]:
        adj = defaultdict(list)
        q = deque()

        for node, nei, dist in edges:
            adj[node].append((nei, dist))
                
        q.append((src, 0))
        distance = {}
        for i in range(n):
            distance[i] = float('inf')
        distance[src] = 0
        
        while q:
            node, nodedist = q.popleft()

            for nei, neidist in adj[node]:
                if distance[nei] > neidist + nodedist:
                    distance[nei] = neidist + nodedist
                    q.append((nei, distance[nei]))
        
        for node in distance.keys():
            if distance[node] == float('inf'):
                distance[node] = -1
            
        return distance
