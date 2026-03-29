class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles)
        minMid = r
        while l <= r:
            mid = (l + r) // 2
            nh = 0
            for n in piles:
                nh += math.ceil(n/mid)
            if nh <= h:
                minMid = mid
                r = mid - 1
            else:
                l = mid + 1
        return minMid