import heapq
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        h = []
        for num in nums:
            if len(h) >= k and num > h[0]:
                heapq.heappop(h)
                heapq.heappush(h, num)
            elif len(h) < k:
                heapq.heappush(h, num)

        return h[0]
