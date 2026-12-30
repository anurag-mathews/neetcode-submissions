class Trie:
    def __init__(self, char):
        self.char = char
        self.childPtrs = [None] * 26
class PrefixTree:
    def __init__(self):
        self.head = Trie(" ")
        self.words = set()

    def insert(self, word: str) -> None:
        self.words.add(word)
        curr = self.head
        for char in list(word.lower()):
            index = ord(char) - ord('a')
            if not curr.childPtrs[index]:
                curr.childPtrs[index] = Trie(char)
            curr = curr.childPtrs[index]
        return

    def search(self, word: str) -> bool:
        return word in self.words

    def startsWith(self, prefix: str) -> bool:
        curr = self.head
        chars = list(prefix.lower())
        for char in chars:
            index = ord(char) - ord('a')
            if not curr.childPtrs[index]:
                return False
            curr = curr.childPtrs[index]
        
        return True
        
        