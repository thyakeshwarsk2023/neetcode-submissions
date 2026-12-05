class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        if not nums:
            return 0

        global_max = nums[0]
        curr_max = nums[0]
        curr_min = nums[0]

        for i in nums[1:]:
            if i < 0:
                curr_max,curr_min = curr_min,curr_max

            curr_min = min(i, i * curr_min)
            curr_max = max(i, i * curr_max)

            global_max = max(curr_max,global_max)

        return global_max        



        