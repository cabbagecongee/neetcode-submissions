class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        maxL = 0
        freq = {}

        i, j = 0, 0
        while j < len(s):
            freq[s[j]] = freq.get(s[j], 0) + 1
            replacements = (j - i + 1) - max(freq.values())
            if replacements - k > 0:
                freq[s[i]] -= 1
                i += 1
            maxL = max(maxL, j - i + 1)
            j += 1
        return maxL