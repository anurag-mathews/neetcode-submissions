import heapq
import math
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        h = []
        for point in points:
            heapq.heappush(h, (math.sqrt((point[0] ** 2) + (point[1] ** 2)), point))

        res = []
        for i in range(k):
            res.append(heapq.heappop(h)[1])

        return res