class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        low = 0
        maxLen = 0
        mp = {}

        for high in range(len(s)):
            ch = s[high]

            if ch in mp:
                low =  max(low,mp[ch] + 1)

            mp[ch] = high

            maxLen = max(maxLen, high - low + 1)

        return maxLen