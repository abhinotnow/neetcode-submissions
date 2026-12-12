class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        n = len(nums)
        hash_set = [0]*(n+1)
        for num in nums: 
            hash_set[num] = 1
        for i in range(n+1):
            if hash_set[i] == 0:
                return i