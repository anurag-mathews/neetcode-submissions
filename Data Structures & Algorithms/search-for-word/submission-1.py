class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:

        def inBoard(row, col, seen, i):
            char = board[row][col]
            if char != word[i]:
                return False
            if i == len(word) - 1:
                return True
            
            opts = [(row+1, col), (row-1, col), (row, col+1), (row, col-1)]
            for opt in opts:
                rowN, colN = opt
                if opt in seen or rowN >= len(board) or rowN < 0 or colN >= len(board[rowN]) or colN < 0:
                    continue
                seen.add(opt)
                if inBoard(rowN, colN, seen, i + 1):
                    return True
                seen.remove(opt)

            return False

        for row in range(len(board)):
            for col in range(len(board[row])):
                if inBoard(row, col, set({(row, col)}), 0):
                    return True
        return False