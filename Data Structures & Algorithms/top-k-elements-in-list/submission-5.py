class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = defaultdict(int)
        
        for num in nums:
            count[num] += 1
        
        sorted_count = sorted(count.items(), key=lambda c: c[1], reverse=True)

        return [int(k[0]) for k in sorted_count][:k]
