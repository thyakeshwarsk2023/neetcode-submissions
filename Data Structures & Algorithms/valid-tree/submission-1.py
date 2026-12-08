class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges) != n - 1:
            return False

        parent = list(range(n))
        size = [1] * n
        components = n
        def find(x:int)-> int:
            if parent[x] != x:
                parent[x] = find(parent[x])

            return parent[x]

        def union(a: int , b: int) -> bool:
            roota = find(a)
            rootb = find(b)
            if roota ==  rootb:
                return False
            if size[rootb] > size[roota]:
                roota,rootb = rootb,roota

            parent[rootb] = roota
            size[roota] += size[rootb]
            return True

        for (u,v) in edges:
            if not union(u,v):
                return False
            components -= 1

        return components == 1                            
