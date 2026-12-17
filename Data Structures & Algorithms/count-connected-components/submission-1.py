class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        def find(node):
            res = node
            while res != parent[res]:
                parent[res] = parent[parent[res]]
                res = parent[res]
            return res
        
        def union(v1, v2):
            p1, p2 = find(v1), find(v2)
            if p1 == p2:
                return 0
            
            if rank[p2] > rank[p1]:
                parent[p1] = p2
                rank[p1] += rank[p1]
            else:
                parent[p1] = p2
                rank[p1] += rank[p2]
            return 1
        
        parent = [i for i in range(n)]
        rank = [1] * (n)
        res = n
        for v1, v2 in edges:
            res -= union(v1, v2)
        return res
            

