import heapq
from collections import deque
class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        count = {}
        for task in tasks:
            count[task] = count.get(task, 0) + 1
        h = []
        for task in count:
            h.append((count[task], task))
        heapq.heapify_max(h)
        q = deque()
        time = 0
        while h or q:
            if not h: #if not h, skip to next h
                time = q[0][0]
            else:
                time += 1
                count, task = heapq.heappop_max(h)
                count -= 1
                if count > 0:
                    q.append((time + n, count, task))
            if q and q[0][0] <= time:
                _, count, task = q.popleft()
                heapq.heappush_max(h, (count, task))
            # print(time, h, q)


        return time