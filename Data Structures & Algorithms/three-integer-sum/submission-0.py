from collections import defaultdict
class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)
        if nums[0]>0 or not nums:
            return []
        if len(nums)==3:
            if sum(nums) == 0:
                return [nums]
            return []
        triplets = set()
        i = 0
        for i in range(len(nums)-2):
            j = i+1
            k = len(nums)-1
            while j<k:
                if nums[j]+nums[k] == -nums[i]:
                    triplets.add(tuple(sorted([nums[i],nums[j],nums[k]])))
                    j+=1
                    k-=1
                elif nums[j]+nums[k] > -nums[i]:
                    k -=1
                else:
                    j +=1
        return [list(t) for t in triplets]