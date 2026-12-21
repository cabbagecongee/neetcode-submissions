class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l, r = 0, 0
        maxL = 0
        currL = 0

        chars = {}

        while r < len(s):
            if s[r] in chars and chars[s[r]] >= l:
                l = chars[s[r]] + 1
            chars[s[r]] = r
            maxL = max(maxL, r - l + 1)
            r+=1

        return maxL


