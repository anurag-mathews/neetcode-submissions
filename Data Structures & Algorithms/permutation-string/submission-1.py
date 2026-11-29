class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        l = r = 0
        seen = {}
        first = True
        for letter in list(s1):
            seen[letter] = seen.get(letter, 0) + 1

        while r < len(s2):
            while r < len(s1):
                seen[s2[r]] = seen.get(s2[r], 0) - 1
                if seen[s2[r]] == 0:
                    seen.pop(s2[r])
                print(l, r, seen)
                r += 1
            

            if r >= len(s2):
                if seen == {}:
                    return True
                break

            if first:
                if seen == {}:
                    return True
                first = False
                seen[s2[l]] = seen.get(s2[l], 0) + 1
                if seen[s2[l]] == 0:
                    seen.pop(s2[l])

                l += 1
                
            seen[s2[r]] = seen.get(s2[r], 0) - 1
            if seen[s2[r]] == 0:
                seen.pop(s2[r])
            
            print(l, r, seen)
            if seen == {}:
                return True

            seen[s2[l]] = seen.get(s2[l], 0) + 1
            if seen[s2[l]] == 0:
                seen.pop(s2[l])
            

            l += 1
            r += 1
        
        return False
            

            

