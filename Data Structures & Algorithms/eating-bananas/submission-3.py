class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l = 1
        r = max(piles)
        kBest = r
        while l <= r:
            k = (l + r) // 2
            hoursTotal = 0
            for pile in piles:
                hoursTotal += (pile // k) + (1 if pile % k != 0 else 0)
                if hoursTotal > h:
                    break
            
            if hoursTotal <= h: #then decrease the value of k
                kBest = min(kBest, k)
                r = k - 1
            elif hoursTotal > h: #increase the value of k
                l = k + 1 
            # print(kBest, k, l, r)

        return kBest