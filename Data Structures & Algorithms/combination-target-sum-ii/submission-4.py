class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort(reverse=True)
        # print(candidates)
        res = []
        subset = []
        def dfs(i, total, skip):
            if total >= target or i >= len(candidates):
                if total == target:
                    res.append(subset.copy())
                return                
            # print(candidates[i], total, skip)
            if candidates[i] not in skip:
                subset.append(candidates[i])
                dfs(i + 1, total + candidates[i], skip)
                subset.pop()
            skip.add(candidates[i])
            dfs(i + 1, total, skip)
            if candidates[i] in skip:
                skip.remove(candidates[i])

        dfs(0, 0, set())

        return res