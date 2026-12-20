class DSU:
    def __init__(self, n: int) -> None:
        self.parent = [i for i in range(n + 1)]
        self.rank = [1] * (n + 1)
    
    def find(self, node: int) -> int:
        curr = node
        
        while curr != self.parent[curr]:
            self.parent[curr] = self.parent[self.parent[curr]]
            curr = self.parent[curr]
        
        return self.parent[curr]
    
    def union(self, u: int, v: int):
        pu, pv = self.find(u), self.find(v)
        
        if pu == pv:
            return False
        
        if self.rank[pu] < self.rank[pv]:
            pu, pv = pv, pu

        self.parent[pu] = pv
        self.rank[pv] += self.rank[pu]
        return True


class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        n = len(edges) + 1
        dsu = DSU(n)

        for u, v in edges:
            if not dsu.union(u, v):
                return [u, v]
        
        return []