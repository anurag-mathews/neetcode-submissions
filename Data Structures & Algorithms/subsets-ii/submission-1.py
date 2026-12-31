class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        res = set() #replace with a set

        subset = []
        def dfs(i, skip):
            if i >= len(nums):
                # print(i, skip, subset)
                res.add(tuple(subset))
                return
            if nums[i] not in skip:
                subset.append(nums[i])
                dfs(i + 1, skip)
                subset.pop()

            skip[nums[i]] = skip.get(nums[i], 0) + 1
            dfs(i + 1, skip)
            skip[nums[i]] = skip[nums[i]] - 1
            if skip[nums[i]] == 0:
                skip.pop(nums[i])

        dfs(0, {})

        return list(res)