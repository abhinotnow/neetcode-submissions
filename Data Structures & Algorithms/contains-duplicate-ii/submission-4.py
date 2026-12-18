class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        if len(nums)<2:
            return False
        hash_set = set()
        i = 0
        j = i+k
        for num in nums[i:j+1]:
            if num in hash_set:
                return True
            else:
                hash_set.add(num)
        while j != len(nums)-1:
            hash_set.remove(nums[i])
            i+=1
            j += 1
            if nums[j] in hash_set:
                return True
            else:
                hash_set.add(nums[j])
        return False
            