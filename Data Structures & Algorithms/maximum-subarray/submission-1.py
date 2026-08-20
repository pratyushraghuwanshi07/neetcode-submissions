import math 
class Solution:
    def maxSubArray(self, nums: List[int]) -> int:

        #Brute Force - O(n^2) 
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

        #Kadanes Algo - O(n)
        """max_sum = -math.inf
        curr_sum = 0
        for n in nums:
            print(n)
            curr_sum = max(curr_sum, 0)
            print("1", curr_sum)
            curr_sum += n
            print("updated", curr_sum)
            max_sum = max(curr_sum, max_sum)
            print(max_sum)
        return max_sum"""

        #Sliding Window - O(n) - to get the maxsum as well as subarray 

        max_sum = -math.inf
        curr_sum = 0
        maxL, maxR = 0, 0
        L = 0

        for R in range(len(nums)):
            if curr_sum < 0:
                curr_sum = 0
                L = R
            curr_sum += nums[R]
            if curr_sum > max_sum:
                max_sum = curr_sum
                maxL, maxR = L, R
        print(nums[maxL: maxR + 1])
        return max_sum

