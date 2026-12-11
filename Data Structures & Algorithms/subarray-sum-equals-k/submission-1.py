from typing import List
class Solution:

    def subarraySum(self, nums: List[int], k: int) -> int:
        count = 0
        curr_sum = 0
        prefix_map = {0:1}

        for num in nums:
            curr_sum += num

            diff = curr_sum - k

            count  += prefix_map.get(diff,0)

            prefix_map[curr_sum] = prefix_map.get(curr_sum,0) + 1

        return count    
            