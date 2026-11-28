class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seenSet = set()
        maxW = 0
        left = right = 0
        while right < len(s):
            while s[right] in seenSet:
                seenSet.remove(s[left])
                left = left + 1
            seenSet.add(s[right])
            maxW = max(maxW, right - left + 1)
            right = right + 1
        
        return maxW

        