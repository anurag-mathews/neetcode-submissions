class Solution:
    def isPalindrome(self, s: List[str], new: int, i: int) -> bool:
        if new == i:
            return False
        l, r = new, i - 1
        while l < r:
            if s[l] != s[r]:
                return False
            l, r = l + 1, r - 1
        return True

    def partition(self, s: str) -> List[List[str]]:
        res = []
        s = list(s)
        subset = []
        def backtrack(new, i):
            if new >= len(s) or i > len(s):
                if new == len(s):
                    # print(new, i, subset, len(s))
                    res.append(subset.copy())
                return

            if self.isPalindrome(s, new, i):
                subset.append(''.join(s[new:i]))
                # print(subset)
                backtrack(i, i + 1)
                subset.pop()

            backtrack(new, i + 1)
            

        backtrack(0, 0)

        return res