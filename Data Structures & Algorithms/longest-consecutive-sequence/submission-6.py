class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums_set = set(nums)
        longest = 0

        for num in nums_set:
            
            # Find the smallest number to start a consecutive
            if (num - 1) not in nums_set:
                length = 1
                
                # Find the streak from the smallest number
                while (num + length) in nums_set:
                    length += 1
                longest = max(length, longest)
        
        return longest