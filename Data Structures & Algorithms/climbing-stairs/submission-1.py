class Solution:
    def climbStairs(self, n: int) -> int:
        # dp
        if n <= 2:
            return n
        
        prev, curr = 1, 2
        for i in range(3,n+1):
            
            temp = curr
            curr = prev + curr
            prev = temp
        

        return curr