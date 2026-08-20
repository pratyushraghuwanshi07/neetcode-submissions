from typing import Deque
import math
from collections import deque
class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        """q = deque(nums)
        max_sum = -math.inf
        curr_sum = 0
        for n in q:
            curr_sum = max(curr_sum, 0 )
            curr_sum += n
            max_sum = max(max_sum, curr_sum)
            if n == q[-1] and curr_sum > 0:
                q.append(q.popleft())

        return max_sum"""
        curr_max, curr_min = 0, 0
        global_max, global_min = -math.inf, math.inf
        total = 0

        for n in nums:
            curr_max = max(curr_max + n, n)
            curr_min = min(curr_min + n, n)
            total += n
            global_max = max(curr_max, global_max)
            global_min = min(curr_min, global_min)
        if global_max < 0:
            return global_max
        return max(global_max, total - global_min)


