class Solution:
    def search(self, nums: List[int], target: int) -> int:
        minimum = nums[0]
        if target == minimum:
            return 0
        minIndex = 0

        l, r = 0, len(nums) - 1

        while l <= r:
            mid = (l + r) // 2

            if minimum > nums[mid]:
                minimum = nums[mid]
                minIndex = mid
                r = mid - 1
            else:
                l = mid + 1
        # print(minimum, minIndex)

        if target > nums[0]:
            l, r = 1, minIndex - 1 
            if minIndex == 0:
                r = len(nums) - 1
            
        else:
            l, r = minIndex, len(nums) - 1

        # print(l, r)
        while l <= r:
            mid = (l + r) // 2
            # print(l, r, mid)
            if target < nums[mid]:
                r = mid - 1
            elif target > nums[mid]:
                l = mid + 1
            else:
                return mid
        
        return -1
