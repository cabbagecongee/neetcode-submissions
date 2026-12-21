class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l, r = 0, 0
        maxL = 1
        currL = 0

        chars = {}

        if s == "":
            return 0

        while r < len(s):
            if chars.get(s[r]) is not None:
                idx = chars[s[r]]
                for i in range(l, idx):
                    del chars[s[i]]
                
                l = idx + 1
                chars[s[r]] = r
                currL = r - l + 1
            chars[s[r]] = r
            currL = r - l + 1
            maxL = max(currL, maxL)
            r+=1

        return maxL


