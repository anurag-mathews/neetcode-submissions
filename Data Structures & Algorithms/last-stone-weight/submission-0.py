import heapq
import math
class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        h = stones
        heapq.heapify_max(h)
        while len(h) > 1:
            y = heapq.heappop_max(h)
            x = heapq.heappop_max(h)
            smashed = int(math.fabs(y - x))
            if smashed != 0:
                heapq.heappush_max(h, smashed)

        return heapq.heappop_max(h) if len(h) == 1 else 0