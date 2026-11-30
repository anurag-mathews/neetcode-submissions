import heapq

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        h = []
        l = r = 0
        deleted = {}
        
        for i in range(k):
            heapq.heappush_max(h, nums[i])
            r += 1
        r -= 1
        res = []
        # print(l, r, h, nums[l: r + 1])
        while r < len(nums):
            while deleted.get(h[0], 0) > 0:
                deleted[h[0]] -= 1
                heapq.heappop_max(h)
            res.append(h[0])

            deleted[nums[l]] = deleted.get(nums[l], 0) + 1


            l += 1
            r += 1
            if r < len(nums):
                heapq.heappush_max(h, nums[r])
            # print(l, r, h, nums[l: r + 1])

        return res