class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adj = [[] for _ in range(n)]
        for u,v in edges:
            adj[u].append(v)
            adj[v].append(u)

        visited = [False] * n
        count = 0

        def dfs(node):
            visited[node] =  True

            for neighbors in adj[node]:
                if not visited[neighbors]:
                    dfs(neighbors)


        for i in range(n):
            if not visited[i]:
                count+=1
                dfs(i)

        return count        




