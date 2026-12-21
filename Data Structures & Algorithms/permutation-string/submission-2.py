class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        n = len(s1)
        check = "".join(sorted(s1))
        print(f"s1: ", s1)
        for i in range(0, len(s2) - n + 1):
            piece = "".join(sorted(s2[i:i+n]))
            print(f"Piece: ", piece)
            if piece == check:
                return True
        
        return False