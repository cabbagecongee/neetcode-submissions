class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = ''.join(c for c in s if c.isalnum())
        s = s.lower()
        print(f"s: ", s)
        n = len(s)
        print(f"N:", n)
        l, r = 0, n-1 # assume odd
        while l < r:
            if s[l]!=s[r]:
                print(f"s[l], s[r]", s[l], s[r])
                return False
            l += 1
            r -= 1
        return True
