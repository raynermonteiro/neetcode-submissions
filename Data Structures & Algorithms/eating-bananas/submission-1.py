class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        def helper(hr):
            total = 0
            for pile in piles:
                total += math.ceil(pile / hr)
                if total > h:
                    return False
            return True
            
        left, right = 1, max(piles)
        minHrs = float('inf')
        while left < right:
            mid = right + (left - right) // 2
            if helper(mid):
                minHrs = min(minHrs , mid)  
                right = mid
            else:
                left = mid + 1
        
        return left

        