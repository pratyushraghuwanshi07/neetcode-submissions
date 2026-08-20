class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        i, total = 0, 0
        length = len(nums) + 1

        for r in range(len(nums)):
            total += nums[r]
            while total >= target:
                length = min(r - i + 1, length)
                total -= nums[i]
                i += 1
        
        return 0 if length == len(nums) + 1 else length