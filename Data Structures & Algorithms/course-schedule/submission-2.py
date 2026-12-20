class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj = defaultdict(list)

        for sub, pre in prerequisites:
            adj[sub].append(pre)
        
        vis = defaultdict(int)

        def dfs(crs: int) -> bool:
            if crs in vis:
                if vis[crs] == 1:
                    return False
                if vis[crs] == 2:
                    return True
                
            vis[crs] = 1
            for pre in adj[crs]:
                if not dfs(pre):
                    return False
            
            vis[crs] = 2
            return True
                    
        
        for crs in range(numCourses):
            if crs not in vis:
                if not dfs(crs):
                    return False

        return True
                    