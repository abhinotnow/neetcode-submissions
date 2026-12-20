class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        if sum(nums)<target:
            return 0
        l = 0
        r = 0
        min_length = float("inf")
        while r!= len(nums):
            if sum(nums[l:r+1]) < target:
                r += 1
            else:
                min_length = min(min_length, r-l+1)
                l += 1
        return min_length