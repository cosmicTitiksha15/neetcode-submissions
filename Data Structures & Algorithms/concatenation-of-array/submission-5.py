class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:

        len_nums = len(nums)
        ans = []
        for i in range(len_nums * 2):
            ans.append(nums[i % len_nums])
        return ans