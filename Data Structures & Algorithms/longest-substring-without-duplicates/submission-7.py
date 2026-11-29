class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seenMap = {}
        left = right = 0
        maxLen = 0
        while right < len(s):
            if s[right] in seenMap:
                left = max(left, seenMap[s[right]] + 1)
            seenMap[s[right]] = right
            maxLen = max(right - left + 1, maxLen) 
            right = right + 1
        
        return maxLen
        
            
