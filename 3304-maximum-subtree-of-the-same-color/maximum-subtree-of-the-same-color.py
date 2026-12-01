class Solution:
    def maximumSubtreeSize(self, edges: List[List[int]], colors: List[int]) -> int:
        adjList = collections.defaultdict(list)
        for u, v in edges:
            adjList[u].append(v)
            adjList[v].append(u)
        max_size = 1
        visited = set()

        def dfs(node):
            nonlocal max_size
            count = 1
            visited.add(node)
            parent_color = colors[node]
            for nbr in adjList[node]:
                if nbr in visited:
                    continue
                c, color = dfs(nbr)
                if color != parent_color:
                    count = -inf
                count += c
            max_size = max(max_size, count)
            return count, parent_color

        dfs(0)
        return max_size