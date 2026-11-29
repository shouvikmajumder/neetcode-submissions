from collections import deque
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        
        queue = deque([])
        res = []

        for right in range(len(nums)):

            while queue and nums[queue[-1]] < nums[right]:
                queue.pop()
            queue.append(right)            
            
            #index is out of scope of the window
            if queue[0] < right - k + 1: 
                queue.popleft()

            #the first element should be the largest in the window
            if right >= k - 1:
                res.append(nums[queue[0]])
        
        return res