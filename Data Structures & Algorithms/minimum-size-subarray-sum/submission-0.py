class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        if sum(nums) < target:
            return 0
        l = 0
        r = 0
        min_len = float("inf")
        rolling_sum = sum(nums[l:r+1])
        while r < len(nums):
            if rolling_sum >= target:
                min_len = min(min_len, r-l+1)
                rolling_sum -= nums[l]
                l+= 1
            else:
                r += 1
                if r < len(nums):
                    rolling_sum += nums[r]
        return min_len if min_len != float("inf") else 0