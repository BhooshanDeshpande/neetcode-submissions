class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # I didn't fully understand the intuition

        res = nums[0]
        curr_max, curr_min = 1,1
        
        for i in nums:
            tmp_product = curr_max * i
            curr_max = max(i*curr_max, i*curr_min, i)
            curr_min = min(tmp_product, i*curr_min, i)

            res = max(res, curr_max)

        return res
        