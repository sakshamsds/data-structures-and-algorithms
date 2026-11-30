class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [1] * n

    def find(self, node):
        if node != self.parent[node]:
            self.parent[node] = self.find(self.parent[node])
        return self.parent[node]

    def union(self, n1, n2):
        p1, p2 = self.find(n1), self.find(n2)
        if p1 == p2:
            return 

        if self.rank[p1] > self.rank[p2]:
            p1, p2 = p2, p1

        self.parent[p1] = p2
        self.rank[p2] += self.rank[p1]


class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        uf = UnionFind(n)
        res = []
        for u, v in requests:       # O(E * R)
            pu, pv = uf.find(u), uf.find(v)
            canMerge = True
            for ru, rv in restrictions:
                # if ru in one component, rv shouldn't be another component
                pru, prv = uf.find(ru), uf.find(rv)
                if pru in (pu, pv) and prv in (pu, pv):
                    canMerge = False
                    break

            if canMerge:
                uf.union(u, v)
                res.append(True)
            else:
                res.append(False)
        return res         
