'''
    0   
    1   3   5
    2           6

    # sort queries
    # sort logs

    # have requests in a queue
    
    server -> num requests per window
    1 -> 1
    2 -> 1

    5, 10

    TC - O(NlogN + MlogM)
    SC - O(N + M)
'''

class Solution:
    def countServers(self, n: int, logs: List[List[int]], x: int, queries: List[int]) -> List[int]:
        logs.sort(key=lambda x: x[1])       # severId, time
        queries = sorted([(q, i) for i, q in enumerate(queries)], key=lambda x:x[0])
        res = [0] * len(queries)

        # window = deque()
        serverMap = dict()      # serverId -> num requests
        l, r = 0, 0
        for q, i in queries:
            start, end = q - x, q

            # add requests to the window
            while r < len(logs) and logs[r][1] <= end:
                serverId, _ = logs[r]
                serverMap[serverId] = serverMap.get(serverId, 0) + 1
                r += 1

            # remove older requests
            # add first so that we can remove cuz it will always exist
            while l < len(logs) and logs[l][1] < start:
                serverId, _ = logs[l]
                serverMap[serverId] -= 1
                if serverMap[serverId] == 0:
                    serverMap.pop(serverId)
                l += 1

            res[i] = n - len(serverMap)

        return res 