class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:

        len_nums = len(nums)
        ans = nums
        for i in range(len_nums):
            ans.append(nums[i])
        return ans