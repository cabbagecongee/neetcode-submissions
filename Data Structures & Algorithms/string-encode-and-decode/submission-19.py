class Solution:

    def encode(self, strs: List[str]) -> str:
        output = ""
        for s in strs:
            n = len(s)
            output += str(n) + '#' + s
        return output

    def decode(self, s: str) -> List[str]:
        n = len(s)
        output = []
        i = 0
        while i < n:
            j = i
            while j < n and s[j] != '#':
                j += 1
            length = int(s[i:j])
            j += 1
            output.append(s[j: j + length])
            i = j + length
        return output

