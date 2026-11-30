class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles)
        res = r

        while l <= r:
            rate = (r + l) // 2
            time = 0
            for pile in piles:
                time += math.ceil(pile / rate)
            
            if time <= h:
                res = rate
                r = rate - 1
            else:
                l = rate + 1
        
        return res