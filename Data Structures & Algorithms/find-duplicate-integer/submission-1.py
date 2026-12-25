class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        # 2 4 1 1 3
        # 1) slow, fast pointers. Find intersection.
        slow = 0
        fast = 0
        while True:
            # print(slow, fast)
            slow = nums[slow]
            fast = nums[nums[fast]]
            if slow == fast:
                break
        # print(slow, fast)
        # print("=====")
        # 2) new slow pointer. Find intersection of slow pointers.
        slow2 = 0
        while True:
            # print(slow, slow2)
            slow = nums[slow]
            slow2 = nums[slow2]
            if slow == slow2:
                break
        # print(slow, slow2)
        # 3) return index of pointers

        return slow