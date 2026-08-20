class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        ans = [None] * 2 * len(nums)
        ans = nums + nums
        return ans