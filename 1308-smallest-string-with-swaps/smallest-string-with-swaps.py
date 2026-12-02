class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        # TC - O(N + E + NlogN)
        # SC - O(N)

        adjList = collections.defaultdict(list)
        for u, v in pairs:
            adjList[u].append(v)
            adjList[v].append(u)

        visited = set()
        N = len(s)
        res = [""] * N

        def dfs(i):
            visited.add(i)
            chars.append(s[i])	
            idxes.append(i)
            for nbr in adjList[i]:
                if nbr not in visited:
                    dfs(nbr)

        for i in range(N):
            if i not in visited:
                # gather all the characters
                # sort them
                chars, idxes = [], []				# c, idx
                dfs(i)
                chars.sort()
                idxes.sort()
                for c, idx in zip(chars, idxes):
                    res[idx] = c

        return ''.join(res)