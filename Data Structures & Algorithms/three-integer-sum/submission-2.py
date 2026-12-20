class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)
        if nums[0]>0:
            return []
        triplets = set() 
        for i in range(len(nums)-2):
            l = i+1
            r = len(nums)-1
            while l<r:
                if nums[l]+nums[r] == -nums[i]:
                    triplets.add(tuple(sorted((nums[i],nums[l],nums[r]))))
                    l+=1
                    r-=1
                elif nums[l]+nums[r] > -nums[i]:
                    r -= 1
                else:
                    l += 1
        triplets = [list(triplet) for triplet in triplets]
        return triplets