class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        l = 0
        r = len(nums)-1
        res = [0]*len(nums)
        index = len(nums)-1
        while l<=r:
            left = nums[l]**2
            right = nums[r]**2
            if left < right:
                res[index] = right
                r -= 1
            else:
                res[index] = left
                l +=1
            index -=1
        return res