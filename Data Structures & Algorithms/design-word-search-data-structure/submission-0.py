class Trie:
    def __init__(self):
        self.endWord = False
        self.letPtr = {}
class WordDictionary:

    def __init__(self):
        self.head = Trie()
        

    def addWord(self, word: str) -> None:
        curr = self.head
        for char in list(word.lower()):
            if char not in curr.letPtr:
                curr.letPtr[char] = Trie()
            curr = curr.letPtr[char]
        curr.endWord = True
        

    def search(self, word: str) -> bool:
        curr = self.head
        chars = list(word.lower())

        def searchPotential(curr, chars):
            for i, char in enumerate(chars):
                if char == '.':
                    ptrs = curr.letPtr.values()
                    found = False
                    for ptr in ptrs:
                        if searchPotential(ptr, chars[i + 1:]):
                            found = True
                            break
                    return found
                        
                else:
                    if char not in curr.letPtr:
                        return False
                    curr = curr.letPtr[char]
            return curr.endWord
            
        return searchPotential(curr, chars)
        
