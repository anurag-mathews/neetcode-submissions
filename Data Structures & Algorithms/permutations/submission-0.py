class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []

        subset = []
        def dfs(seen):
            for i in range(0, len(nums)):
                if nums[i] in seen:
                    continue   
                subset.append(nums[i])
                seen.add(nums[i])
                if len(subset) == len(nums):
                    res.append(subset.copy())
                else:
                    dfs(seen)
                seen.remove(nums[i])
                subset.pop()
                

        dfs(set())
        return res