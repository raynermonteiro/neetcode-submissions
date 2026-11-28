import math
from typing import List

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # Helper function to check if Koko can finish all piles at a given eating speed
        def canFinish(speed: int) -> bool:
            totalTime = 0
            for pile in piles:
                # Round up because partial hours still count as a full hour
                totalTime += math.ceil(pile / speed)
            return totalTime <= h

        # Search space for eating speed (bananas per hour)
        low = 1           # Minimum possible speed (1 banana/hr)
        high = max(piles) # Maximum needed speed (finishes largest pile in 1 hr)

        # Narrow the search space until low and high converge on the minimum valid speed
        while low < high:
            # Find the midpoint safely without potential integer overflow
            mid = low + (high - low) // 2

            if canFinish(mid):
                # 'mid' is fast enough, so it could be our answer.
                # Keep 'mid' in the search space and look for an even slower speed to the left.
                high = mid
            else:
                # 'mid' is too slow, so discard it and search faster speeds to the right.
                low = mid + 1

        # When the loop ends, low == high, pointing to the exact minimum valid speed
        return low