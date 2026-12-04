class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        l, r = 0, 0 
        n = len(nums)
        curr_sum = 0
        largest = nums[0]
        while r < n:
            curr_sum = curr_sum + nums[r]
            if curr_sum > largest:
                largest = curr_sum

            if curr_sum < 0:
                curr_sum = 0
                l = r + 1

            r += 1
        
        return largest
            

        