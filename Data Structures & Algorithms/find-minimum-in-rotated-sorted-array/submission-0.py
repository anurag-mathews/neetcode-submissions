class Solution:
    def findMin(self, nums: List[int]) -> int:
        l = 1
        r = len(nums) - 1
        minimum = nums[0]

        while l <= r:
            mid = (l + r) // 2
            if minimum < nums[mid]:
                l = mid + 1
            else: # minimum >= nums[mid]:
                minimum = nums[mid]
                r = mid - 1
            # print(minimum, l, mid, r)
        
        return minimum