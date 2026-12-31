class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        len_nums = len(nums)
        nums.sort()
        for i in range(1, len_nums):
            if nums[i] == nums[i-1]:
                return True
        return False
