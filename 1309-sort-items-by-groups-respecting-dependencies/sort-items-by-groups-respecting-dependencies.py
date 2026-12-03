class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        # order items by items themselves
        # order items by groups
        # run two topological sorts

        # make unique groups for -1
        newId = m
        for item, val in enumerate(group):
            if val == -1:
                group[item] = m
                m += 1

        itemsGraph = collections.defaultdict(list)
        itemsIndegree = [0] * n

        groupsGraph = collections.defaultdict(list)
        groupsIndegree = [0] * m

        for nxt in range(n):
            for prev in beforeItems[nxt]:
                itemsGraph[prev].append(nxt)
                itemsIndegree[nxt] += 1
            
                if group[prev] != group[nxt]:# this helps us with group ordering
                    groupsGraph[group[prev]].append(group[nxt])
                    groupsIndegree[group[nxt]] += 1

        def topologicalSort(graph, indegree):
            q = deque()
            for node, val in enumerate(indegree):
                if val == 0:
                    q.append(node)
            order = []
            while q:
                cur = q.popleft()
                order.append(cur)
                for nbr in graph[cur]:
                    indegree[nbr] -= 1
                    if indegree[nbr] == 0:
                        q.append(nbr)
            return order if len(order) == len(indegree) else []

        itemsOrder = topologicalSort(itemsGraph, itemsIndegree)
        groupsOrder = topologicalSort(groupsGraph, groupsIndegree)

        if not itemsOrder or not groupsOrder:
            return []


        groupsOrdered = collections.defaultdict(list)
        for item in itemsOrder:
            groupsOrdered[group[item]].append(item)

        res = []
        for g in groupsOrder:
            res.extend(groupsOrdered[g])
        return res