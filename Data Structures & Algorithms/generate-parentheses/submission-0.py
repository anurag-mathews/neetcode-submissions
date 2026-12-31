class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []

        subset = []
        def backtrack(oCount, eCount):
            if oCount >= n and eCount >= n:
                s = ''.join(subset)
                res.append(s)
                return

            if oCount < n:
                subset.append('(')
                backtrack(oCount + 1, eCount)
                subset.pop()
            
            if eCount < oCount:
                subset.append(')')
                backtrack(oCount, eCount + 1)
                subset.pop()
            
            


        backtrack(0, 0)
        return res