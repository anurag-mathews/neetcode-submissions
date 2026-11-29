class Solution:
    def validFreq(self, freq: dict) -> bool:
        for val in freq.values():
            if val > 0:
                return False
        return True

    def minWindow(self, s: str, t: str) -> str:
        l = r = 0
        freq = {}
        res = ""
        first = True

        for let in list(t):
            freq[let] = freq.get(let, 0) + 1
        # print(l, r, freq)
        while r < len(s):
            if s[r] in freq:
                freq[s[r]] = freq[s[r]] - 1
                while self.validFreq(freq):
                    if (r - l + 1) < len(res) or first:
                        if first:
                            first = False
                        res = s[l:r + 1]
                    if s[l] in freq:
                        freq[s[l]] = freq[s[l]] + 1
                    l += 1
            r += 1
            # print(l, r, freq)
        return res