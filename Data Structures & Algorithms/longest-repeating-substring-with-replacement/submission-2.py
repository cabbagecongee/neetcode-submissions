class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        freq = {}
        maxL = 0
        l = 0

        for i in range(len(s)):
            freq[s[i]] = freq.get(s[i], 0) + 1
            maxF = max(freq.values())
            
            allKs = (i-l + 1) - maxF
            if allKs > k:
                freq[s[l]] -= 1
                l += 1
            maxL = max(maxL, i-l+1)
        
        return maxL
