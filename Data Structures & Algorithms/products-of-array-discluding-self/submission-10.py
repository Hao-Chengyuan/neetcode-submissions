class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        N = len(nums)
        results = [1] * N

        prefix = 1
        for i in range(N):
            results[i] = prefix
            prefix *= nums[i]

        suffix = 1
        for i in range(N - 1, -1, -1):
            results[i] *= suffix
            suffix *= nums[i]

        return results
        