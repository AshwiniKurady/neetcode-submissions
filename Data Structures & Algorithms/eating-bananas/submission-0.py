import math
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l,r = 1, max(piles)
        res = r
        while l<=r:
            koko_eats = 0
            k = (l+r)//2
            for i in piles:
                koko_eats += math.ceil(i/k)
            if koko_eats > h:
                l = k+1
            elif koko_eats <= h:
                res = k
                r = k-1
        return res