class UnionFind:
    def __init__(self, value):
        self.parent = list(range(value))
        self.size = [1] * value #Size o
        self.components = value
    
    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union (self, g1, g2):
        root_g1 = self.find(g1)
        root_g2 = self.find(g2)

        if root_g1 == root_g2:
            return False #g2 and g1 are already connected

        bigger = None
        smaller = None

        if self.size[root_g1] < self.size[root_g2]:
            bigger = root_g1
            smaller = root_g2
        else:
            bigger = root_g2
            smaller = root_g1
        
        # Set smaller's parent to be bigger
        self.parent[smaller] = bigger
        self.size[bigger] += self.size[smaller] # Absorb the smaller - including its size
        self.components -= 1 # They are now connected and one component

        return True

        

class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:

        uf = UnionFind(n)

        for x, y in edges:
            uf.union(x, y)
        
        return uf.components
        