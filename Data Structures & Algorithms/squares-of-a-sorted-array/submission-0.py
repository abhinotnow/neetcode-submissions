class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        l = 0
        r = len(nums) - 1
        res = [0] * len(nums)
        index = len(nums) - 1

        while l <= r:
            if nums[l]**2 > nums[r]**2:
                res[index] = nums[l]**2
                index -= 1
                l += 1
            else:
                res[index] = nums[r]**2
                index -= 1
                r -= 1

        return res