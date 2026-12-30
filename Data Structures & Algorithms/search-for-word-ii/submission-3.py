class Trie:
    def __init__(self):
        self.endWord = False
        self.letPtr = {}
class Solution:
    def potentialWord(self, board, row, col, used, curr, word):
        res = []
        # print(row, col)
        char = board[row][col]
        if char not in curr.letPtr:
            return res
        curr = curr.letPtr[char]
        word += char
        if curr.endWord:
            res.append(word)
            curr.endWord = False

        options = [(row, col - 1), (row, col + 1), (row - 1, col), (row + 1, col)]
        for opt in options:
            rowN, colN = opt
            if opt in used or rowN >= len(board) or rowN < 0 or colN >= len(board[row]) or colN < 0:
                continue
            used.add(opt)
            res.extend(self.potentialWord(board, rowN, colN, used, curr, word))
            used.remove(opt)
            

        return res

    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        head = Trie()

        for word in words:
            curr = head
            for char in list(word):
                if char not in curr.letPtr:
                    curr.letPtr[char] = Trie()
                curr = curr.letPtr[char]
            curr.endWord = True
        # print(head.letPtr)
        res = []
        for row in range(len(board)):
            for col in range(len(board[row])):
                # print(row, col, board[row][col])
                curr = head
                words = self.potentialWord(board, row, col, set({(row, col)}), curr, "")
                res.extend(words)
                


        return res

                
        