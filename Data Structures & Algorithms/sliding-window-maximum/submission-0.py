class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:

        res = []    
        
        left = 0

        for right in range(k - 1 , len(nums)):
            subarr = nums[left:right + 1]

            max_elem = max(subarr)
            res.append(max_elem)
            
            left +=1        
        
        return res
