class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        res = []
        digits = list(digits)
        getChars = {
            '2' : ['a', 'b', 'c'],
            '3' : ['d', 'e', 'f'],
            '4' : ['g', 'h', 'i'],
            '5' : ['j', 'k', 'l'],
            '6' : ['m', 'n', 'o'],
            '7' : ['p', 'q', 'r', 's'],
            '8' : ['t', 'u', 'v'],
            '9' : ['w', 'x', 'y', 'z']
        }

        subset = []
        def backtrack(i):
            if i >= len(digits):
                if len(subset) > 0:
                    res.append(''.join(subset))
                return

            chars = getChars[digits[i]]
            for char in chars:
                subset.append(char)
                backtrack(i + 1)
                subset.pop()


        backtrack(0)

        return res