class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        from collections import deque


from typing import List


class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        # Deque stores indices of elements in descending order of their values.
        # The front of the deque (queue[0]) will always hold the index of the max element for the current window.
        queue = deque()
        maxList = []

        for i, num in enumerate(nums):
            # Maintain monotonic decreasing order:
            # Remove indices from the back whose corresponding values are smaller than or equal to the current number.
            # They can never be the maximum again since 'num' is larger and will stay in the window longer.
            while queue and nums[queue[-1]] <= num:
                queue.pop()

            # Add the current element's index to the back of the deque
            queue.append(i)

            # Remove the front index if it has slid out of the left boundary of the current window.
            # A window of size 'k' ending at 'i' covers indices [i - k + 1, i].
            if queue[0] <= i - k:
                queue.popleft()

            # Once we have processed at least 'k' elements (reaching index k - 1),
            # start recording the maximum value (at the front of the deque) for each valid window.
            if i >= k - 1:
                maxList.append(nums[queue[0]])

        return maxList
