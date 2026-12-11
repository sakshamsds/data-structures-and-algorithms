'''
    at most 2 children
    same depth, same color

    Color sequence = R -> B -> W -> R

    each node is root and then expand
    TC - n ** 2

    B   R   R   W   B
    0   1   2   3   4

    3 -> 1
    3 -> 2
    1 -> 4
    2 -> 0
                0   1   2   3   4
    indgree     1   1   1       1      
    outdegree       1   1   2

    indegree of root = 0
    outdegree of every node <= 2
    indegree = 1 for 
    
    TC - O(E)
'''

class Solution:
    def findColoredRoot(self, edges: list[list[int]], colors: str) -> int:
        N = len(colors)
        indegree = [0] * N
        outdegree = [0] * N

        nextColor = {
            'R': 'B',
            'B': 'W',
            'W': 'R',
        }

        for s, e in edges:
            if nextColor[colors[s]] == colors[e]:
                pass
            elif nextColor[colors[e]] == colors[s]:
                s, e = e, s
            else:
                return -1

            indegree[e] += 1
            outdegree[s] += 1
        # print(indegree, outdegree)

        root = 0
        for node, indeg in enumerate(indegree):
            if indeg == 1:
                continue
            elif indeg == 0:
                root = node
            else:
                return -1

        for outdeg in outdegree:
            if outdeg> 2:
                return -1

        return root
