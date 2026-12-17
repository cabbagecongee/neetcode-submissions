class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}

        for num in nums:
            if freq.get(num) is None:
                freq[num] = 0
            freq[num] += 1
            
        res = list(freq.items())
        res = sorted(res, key=lambda kv: kv[1], reverse=True)
        res = [r[0] for r in res]
        return res[:k]