class Trie:
    def __init__(self, char):
        self.char = char
        self.childPtrs = {}
class PrefixTree:
    def __init__(self):
        self.head = Trie(" ")
        self.words = set()

    def insert(self, word: str) -> None:
        self.words.add(word)
        curr = self.head
        for char in list(word.lower()):
            if char not in curr.childPtrs:
                curr.childPtrs[char] = Trie(char)
            curr = curr.childPtrs[char]
        return

    def search(self, word: str) -> bool:
        return word in self.words

    def startsWith(self, prefix: str) -> bool:
        curr = self.head
        chars = list(prefix.lower())
        for char in chars:
            if char not in curr.childPtrs:
                return False
            curr = curr.childPtrs[char]
        
        return True
        
        