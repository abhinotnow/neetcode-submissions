class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        if len(nums)<2:
            return False
        i = 0
        j = i+k
        seen = set()
        for num in nums[i:j+1]:
            if num in seen:
                return True
            else:
                seen.add(num)
        while j < len(nums)-1:
            seen.remove(nums[i])
            i+=1
            j+=1
            if nums[j] in seen:
                return True
            else:
                seen.add(nums[j])
        return False