class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        for num in nums:
            if freq.get(num) is None:
                freq[num] = 0
            freq[num] += 1
        
        buckets = [[] for i in range(len(nums) + 1)]
        for num, f in freq.items():
            buckets[f].append(num)
        
        res = []
        for bucket in range(len(nums), -1, -1):
            for b in buckets[bucket]:
                if k == 0:
                    return res
                res.append(b)
                k-=1
        return res
        

