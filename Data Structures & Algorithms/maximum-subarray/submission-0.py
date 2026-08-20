import math 
class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        """res = -math.inf
        for i in range(len(nums)):
            print(i, nums[i])
            curr_sum = 0
            for j in range(i, len(nums)):
                print(j, nums[j])
                curr_sum += nums[j]
                print(curr_sum)
                res = max(res, curr_sum)
                print(res)

        return res """
        max_sum = -math.inf
        curr_sum = 0
        for n in nums:
            print(n)
            curr_sum = max(curr_sum, 0)
            print("1", curr_sum)
            curr_sum += n
            print("updated", curr_sum)
            max_sum = max(curr_sum, max_sum)
            print(max_sum)
        return max_sum
[2,-3,4,-2,2,1,-1,4]