class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # O(n) without division operation
        N = len(nums)
        forward = [1] + [0] * N
        backward = [0] * N + [1]
        results = [0] * N

        for i in range(N):
            forward[i+1] = forward[i] * nums[i]
            backward[-i-2] = backward[-i-1] * nums[-i-1]
        
        for i in range(N):
            results[i] = forward[i] * backward[i+1]

        return results
