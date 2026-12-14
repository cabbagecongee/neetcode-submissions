class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        longest_lengths = {}

        def dp(x, y): # indices of 1 and 2 that match
            if x >= len(text1) or y >= len(text2):
                return 0
            if longest_lengths.get((x,y)) != None:
                return longest_lengths[(x, y)]
            if text1[x] == text2[y]:
                longest_lengths[(x,y)] = 1 + dp(x+1, y+1)
                return longest_lengths[(x,y)]
            else:
                longest_lengths[(x,y)] = max(dp(x, y+1), dp(x+1, y))
                return longest_lengths[(x,y)]
        
        return dp(0, 0)
            
                
                
            