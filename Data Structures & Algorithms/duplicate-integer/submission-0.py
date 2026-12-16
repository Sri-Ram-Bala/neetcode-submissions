class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        nums = sorted(nums)
        for i in range (len(nums)):
            for j in range(1, len(nums)):
                if nums[i] == nums[j] and i != j:
                    return True
                else:
                    continue
        return False