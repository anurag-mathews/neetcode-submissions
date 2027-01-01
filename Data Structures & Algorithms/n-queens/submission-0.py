class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        res = []
        cols = set()
        lDia = set()
        rDia = set()

        subset = []
        def validQueen(col, row):
            ldia = col + row
            rdia = col - row
            return not (col in cols or ldia in lDia or rdia in rDia)
        def backtrack(row):
            if row >= n:
                if subset != []:
                    res.append(subset.copy())
                return
            
            for col in range(n):
                if validQueen(col, row):
                    cols.add(col)
                    lDia.add(col + row)
                    rDia.add(col - row)

                    subset.append(("." * col) + "Q" + ("." * (n - 1 - col)))
                    backtrack(row + 1)
                    subset.pop()

                    cols.remove(col)
                    lDia.remove(col + row)
                    rDia.remove(col - row)                    



        backtrack(0)

        return res